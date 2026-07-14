# from flask import Flask, jsonify

# app = Flask(__name__)

# @app.route("/api")
# def api():
#     return jsonify({
#         "message": "Hello from Flask API",
#         "status": "success",
#         "branch": "Tutedude_new"
#     })

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template_string

app = Flask(__name__)

TODO_HTML = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>To-Do Page</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 500px; margin: 2rem auto; }
    input, button { padding: 0.5rem; font-size: 1rem; }
    ul { list-style: none; padding: 0; }
    li { margin: 0.5rem 0; border: 1px solid #ddd; padding: 0.5rem; }
  </style>
</head>
<body>
  <h1>To-Do Page</h1>
  <input id="todoText" type="text" placeholder="Enter a task" />
  <button id="addBtn">Add</button>
  <ul id="todoList"></ul>

  <script>
    const todoList = document.getElementById('todoList');
    const todoText = document.getElementById('todoText');
    const addBtn = document.getElementById('addBtn');

    addBtn.addEventListener('click', () => {
      const text = todoText.value.trim();
      if (!text) return;
      const li = document.createElement('li');
      li.textContent = text;
      todoList.appendChild(li);
      todoText.value = '';
    });
  </script>
</body>
</html>
"""

@app.route("/todo")
def todo():
    return render_template_string(TODO_HTML)

if __name__ == "__main__":
    app.run(debug=True)