# Application under test – PyTodo Pro (unmodified)

`app.py` (482 lines), `helpers.py` (75 lines), `templates/` (6 Jinja2 templates), `static/style.css` and `requirements.txt` are the lecturer's PyTodo Pro, exactly as supplied. **We did not edit these files.** We are an independent QA team. The SHA-256 of each file is recorded in `07_Test_Management/Execution_Evidence/environment.txt`, so anyone can confirm the copy is unchanged.

Run it: `cd app && pip install -r requirements.txt && python app.py`, then open http://127.0.0.1:5000/

Tests never touch `pytodo_pro.db`. Each test points the app at a fresh temporary database (`qa_support.load_app`).
