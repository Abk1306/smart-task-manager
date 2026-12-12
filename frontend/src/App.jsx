import { useEffect, useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [tasks, setTasks] = useState([]);
  const [name, setName] = useState("");
  const [priority, setPriority] = useState("Medium");
  const [filter, setFilter] = useState("All");
  const [priorityFilter, setPriorityFilter] = useState("All");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Fetch tasks from FastAPI
  async function fetchTasks() {
    try {
      setLoading(true);
      setError("");

      const response = await fetch(`${API_URL}/tasks`);

      if (!response.ok) {
        throw new Error("Unable to fetch tasks");
      }

      const data = await response.json();
      setTasks(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  // Load tasks when the application starts
  useEffect(() => {
    fetchTasks();
    // eslint-disable-next-line react-hooks/set-state-in-effect
  }, []);

  // Create a task
  async function addTask(e) {
    e.preventDefault();

    if (name.trim().length < 3) {
      setError("Task name must contain at least 3 characters");
      return;
    }

    try {
      setError("");

      const response = await fetch(`${API_URL}/tasks`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          name: name.trim(),
          priority: priority,
        }),
      });

      if (!response.ok) {
        throw new Error("Failed to create task");
      }

      setName("");
      setPriority("Medium");

      await fetchTasks();
    } catch (err) {
      setError(err.message);
    }
  }

  // Toggle task status
  async function toggleTask(task) {
    const newStatus =
      task.status === "Completed" ? "Pending" : "Completed";

    try {
      setError("");

      const response = await fetch(`${API_URL}/tasks/${task.id}`, {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          name: task.name,
          status: newStatus,
          priority: task.priority,
        }),
      });

      if (!response.ok) {
        throw new Error("Failed to update task");
      }

      await fetchTasks();
    } catch (err) {
      setError(err.message);
    }
  }

  // Edit task name
  async function editTask(task) {
    const updatedName = window.prompt(
      "Enter updated task name:",
      task.name
    );

    if (updatedName === null || updatedName.trim().length < 3) {
      return;
    }

    try {
      setError("");

      const response = await fetch(`${API_URL}/tasks/${task.id}`, {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          name: updatedName.trim(),
          status: task.status,
          priority: task.priority,
        }),
      });

      if (!response.ok) {
        throw new Error("Failed to edit task");
      }

      await fetchTasks();
    } catch (err) {
      setError(err.message);
    }
  }

  // Delete task
  async function deleteTask(id) {
    const confirmed = window.confirm(
      "Are you sure you want to delete this task?"
    );

    if (!confirmed) {
      return;
    }

    try {
      setError("");

      const response = await fetch(`${API_URL}/tasks/${id}`, {
        method: "DELETE",
      });

      if (!response.ok) {
        throw new Error("Failed to delete task");
      }

      await fetchTasks();
    } catch (err) {
      setError(err.message);
    }
  }

  // Filter tasks
  const filteredTasks = tasks.filter((task) => {
    const matchesStatus =
      filter === "All" || task.status === filter;

    const matchesPriority =
      priorityFilter === "All" ||
      task.priority === priorityFilter;

    return matchesStatus && matchesPriority;
  });

  // Dashboard statistics
  const completedCount = tasks.filter(
    (task) => task.status === "Completed"
  ).length;

  const pendingCount = tasks.filter(
    (task) => task.status === "Pending"
  ).length;

  const completionRate =
    tasks.length > 0
      ? Math.round((completedCount / tasks.length) * 100)
      : 0;

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="brand">
          <span className="brand-icon">✓</span>
          <h2>TaskFlow</h2>
        </div>

        <p className="sidebar-label">WORKSPACE</p>

        <div className="nav-item active">
          ▦ Dashboard
        </div>

        <div className="nav-item">
          ☑ My Tasks
        </div>

        <div className="sidebar-bottom">
          <p>Smart Task Manager</p>
          <small>Powered by FastAPI + PostgreSQL</small>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <h1>My Dashboard</h1>
            <p>Manage your tasks and stay productive.</p>
          </div>

          <div className="profile">U</div>
        </header>

        <section className="stats">
          <div className="stat-card">
            <span>Total Tasks</span>
            <h2>{tasks.length}</h2>
          </div>

          <div className="stat-card">
            <span>Pending Tasks</span>
            <h2>{pendingCount}</h2>
          </div>

          <div className="stat-card">
            <span>Completed Tasks</span>
            <h2>{completedCount}</h2>
          </div>

          <div className="stat-card">
            <span>Completion Rate</span>
            <h2>{completionRate}%</h2>
          </div>
        </section>

        <section className="task-section">
          <div className="section-heading">
            <div>
              <h2>My Tasks</h2>
              <p>Keep track of everything you need to do.</p>
            </div>
          </div>

          <form className="add-form" onSubmit={addTask}>
            <input
              type="text"
              placeholder="What needs to be done?"
              value={name}
              onChange={(e) => setName(e.target.value)}
              minLength={3}
              required
            />

            <select
              value={priority}
              onChange={(e) => setPriority(e.target.value)}
            >
              <option value="High">High Priority</option>
              <option value="Medium">Medium Priority</option>
              <option value="Low">Low Priority</option>
            </select>

            <button type="submit">+ Add Task</button>
          </form>

          {error && (
            <p className="error">{error}</p>
          )}

          <div className="filters">
            <select
              value={filter}
              onChange={(e) => setFilter(e.target.value)}
            >
              <option value="All">All Statuses</option>
              <option value="Pending">Pending</option>
              <option value="Completed">Completed</option>
            </select>

            <select
              value={priorityFilter}
              onChange={(e) => setPriorityFilter(e.target.value)}
            >
              <option value="All">All Priorities</option>
              <option value="High">High</option>
              <option value="Medium">Medium</option>
              <option value="Low">Low</option>
            </select>

            <button
              type="button"
              className="refresh"
              onClick={fetchTasks}
            >
              ↻ Refresh
            </button>
          </div>

          {loading ? (
            <p className="empty">Loading tasks...</p>
          ) : filteredTasks.length === 0 ? (
            <p className="empty">
              No tasks found. Add a new task!
            </p>
          ) : (
            <div className="task-list">
              {filteredTasks.map((task) => (
                <div className="task-card" key={task.id}>
                  <div className="task-info">
                    <button
                      type="button"
                      className={`check ${
                        task.status === "Completed" ? "checked" : ""
                      }`}
                      onClick={() => toggleTask(task)}
                      title="Toggle completion"
                    >
                      {task.status === "Completed" ? "✓" : ""}
                    </button>

                    <div>
                      <h3
                        className={
                          task.status === "Completed"
                            ? "finished"
                            : ""
                        }
                      >
                        {task.name}
                      </h3>

                      <div className="task-meta">
                        <span
                          className={`priority ${task.priority.toLowerCase()}`}
                        >
                          {task.priority}
                        </span>

                        <span
                          className={`status ${task.status.toLowerCase()}`}
                        >
                          {task.status}
                        </span>
                      </div>
                    </div>
                  </div>

                  <div className="task-actions">
                    <button
                      type="button"
                      onClick={() => editTask(task)}
                    >
                      Edit
                    </button>

                    <button
                      type="button"
                      className="delete"
                      onClick={() => deleteTask(task.id)}
                    >
                      Delete
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </section>
      </main>
    </div>
  );
}

export default App;