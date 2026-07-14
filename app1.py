from flask import Flask, render_template_string

app = Flask(__name__)

TODO_HTML = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>To-Do Page</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 600px; margin: 2rem auto; }
    label { display: block; margin: 0.75rem 0 0.25rem; }
    input, textarea, button, select { width: 100%; padding: 0.6rem; font-size: 1rem; }
    textarea { resize: vertical; min-height: 100px; }
    ul { list-style: none; padding: 0; margin-top: 1rem; }
    li { margin: 0.5rem 0; border: 1px solid #ddd; padding: 0.75rem; border-radius: 4px; }
    .todo-field { margin-bottom: 0.5rem; }
  </style>
</head>
<body>
  <h1>To-Do Page</h1>

  <div class="todo-field">
    <label for="itemId">Item ID</label>
    <input id="itemId" type="text" placeholder="Enter item id" />
  </div>

  <div class="todo-field">
    <label for="taskName">Task Name</label>
    <input id="taskName" type="text" placeholder="Enter task name" />
  </div>

  <div class="todo-field">
    <label for="priority">Priority</label>
    <select id="priority">
      <option value="Low">Low</option>
      <option value="Medium">Medium</option>
      <option value="High">High</option>
    </select>
  </div>

  <div class="todo-field">
    <label for="dueDate">Due Date</label>
    <input id="dueDate" type="date" />
  </div>

  <div class="todo-field">
    <label for="description">Description</label>
    <textarea id="description" placeholder="Enter description"></textarea>
  </div>

  <button id="addBtn">Add To-Do Item</button>

  <ul id="todoList"></ul>

  <script>
    const todoList = document.getElementById('todoList');
    const itemId = document.getElementById('itemId');
    const taskName = document.getElementById('taskName');
    const priority = document.getElementById('priority');
    const dueDate = document.getElementById('dueDate');
    const description = document.getElementById('description');
    const addBtn = document.getElementById('addBtn');

    addBtn.addEventListener('click', () => {
      const id = itemId.value.trim();
      const task = taskName.value.trim();
      const due = dueDate.value;
      const desc = description.value.trim();

      if (!id || !task) {
        alert('Please enter both Item ID and Task Name.');
        return;
      }

      const li = document.createElement('li');
      li.innerHTML = `
        <strong>${id} - ${task}</strong><br/>
        Priority: ${priority.value}<br/>
        Due: ${due || 'Not set'}<br/>
        Description: ${desc || 'No description'}
      `;
      todoList.appendChild(li);

      itemId.value = '';
      taskName.value = '';
      priority.value = 'Low';
      dueDate.value = '';
      description.value = '';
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