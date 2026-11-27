"""Capture the 21 GUI/compatibility screenshots: 7 pages x 3 viewports.
App must be running at BASE_URL.  Usage: python capture_screenshots.py"""
import os
import sys
import uuid
from datetime import date, timedelta

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
import qa_config as C  # noqa: E402
from selenium import webdriver  # noqa: E402
from selenium.webdriver.common.by import By  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "screenshots")
SIZES = {"desktop": (1366, 768), "tablet": (768, 1024), "phone": (375, 812)}
os.makedirs(OUT, exist_ok=True)

opts = webdriver.ChromeOptions()
opts.add_argument("--headless=new")
d = webdriver.Chrome(options=opts)
user = "shot_" + uuid.uuid4().hex[:8]
for name, (w, h) in SIZES.items():
    d.set_window_size(w, h)
    d.delete_all_cookies()
    for page in ("login", "register"):
        d.get(C.BASE_URL + C.ROUTES[page])
        d.save_screenshot(os.path.join(OUT, f"{page}_{name}.png"))
    d.get(C.BASE_URL + C.ROUTES["register"])
    d.find_element(By.NAME, C.F_USERNAME).send_keys(user + name[0])
    d.find_element(By.NAME, C.F_PASSWORD).send_keys(C.PASSWORD)
    d.find_element(By.CSS_SELECTOR, "form [type=submit]").click()
    d.get(C.BASE_URL + C.ROUTES["index"])
    d.save_screenshot(os.path.join(OUT, f"my_tasks_empty_{name}.png"))
    for off in (-1, 0, 2, 5):
        d.get(C.BASE_URL + C.ROUTES["new_task"])
        d.find_element(By.NAME, C.F_TITLE).send_keys(f"Sample task {off}")
        d.execute_script("arguments[0].value=arguments[1]", d.find_element(By.NAME, C.F_DUE),
                         (date.today() + timedelta(days=off)).isoformat())
        d.find_element(By.CSS_SELECTOR, "form [type=submit]").click()
    d.get(C.BASE_URL + C.ROUTES["index"])
    d.save_screenshot(os.path.join(OUT, f"my_tasks_{name}.png"))
    d.get(C.BASE_URL + C.ROUTES["new_task"])
    d.save_screenshot(os.path.join(OUT, f"new_task_{name}.png"))
    d.get(C.BASE_URL + C.ROUTES["edit_task"].format(id=1))
    d.save_screenshot(os.path.join(OUT, f"edit_task_{name}.png"))
    d.get(C.BASE_URL + C.ROUTES["dashboard"])
    d.save_screenshot(os.path.join(OUT, f"dashboard_{name}.png"))
d.quit()
print("21 screenshots saved to", os.path.abspath(OUT))
