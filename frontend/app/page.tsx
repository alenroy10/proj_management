"use client";

import { FormEvent, useEffect, useMemo, useState } from "react";

type User = { id: number; name: string; email: string; role: "admin" | "developer" };
type Project = { id: number; name: string; description?: string | null; created_by: number };
type Task = {
  id: number;
  title: string;
  description?: string | null;
  status: "todo" | "in_progress" | "done";
  project_id: number;
  assigned_to?: number | null;
  due_date?: string | null;
};

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api/v1";

export default function HomePage() {
  const [token, setToken] = useState<string>("");
  const [loginEmail, setLoginEmail] = useState("admin@example.com");
  const [loginPassword, setLoginPassword] = useState("admin123");
  const [error, setError] = useState("");

  const [users, setUsers] = useState<User[]>([]);
  const [projects, setProjects] = useState<Project[]>([]);
  const [tasks, setTasks] = useState<Task[]>([]);

  const [selectedProject, setSelectedProject] = useState<string>("");
  const [selectedStatus, setSelectedStatus] = useState<string>("");
  const [selectedAssignee, setSelectedAssignee] = useState<string>("");

  const [showModal, setShowModal] = useState(false);
  const [newTaskTitle, setNewTaskTitle] = useState("");
  const [newTaskProjectId, setNewTaskProjectId] = useState("");
  const [newTaskAssignee, setNewTaskAssignee] = useState("");
  const [newTaskDueDate, setNewTaskDueDate] = useState("");

  const authHeaders = useMemo(
    () => ({
      Authorization: `Bearer ${token}`,
      "Content-Type": "application/json"
    }),
    [token]
  );

  async function login(e: FormEvent) {
    e.preventDefault();
    setError("");
    const res = await fetch(`${API_BASE}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email: loginEmail, password: loginPassword })
    });
    const data = await res.json();
    if (!res.ok) {
      setError(data.detail || "Login failed");
      return;
    }
    setToken(data.access_token);
  }

  async function loadProjects() {
    const res = await fetch(`${API_BASE}/projects?page=1&size=50`, { headers: authHeaders });
    const data = await res.json();
    if (res.ok) setProjects(data.items || []);
  }

  async function loadUsers() {
    const res = await fetch(`${API_BASE}/users?page=1&size=50`, { headers: authHeaders });
    const data = await res.json();
    if (res.ok) setUsers(data.items || []);
  }

  async function loadTasks() {
    const params = new URLSearchParams({ page: "1", size: "100" });
    if (selectedProject) params.set("project_id", selectedProject);
    if (selectedStatus) params.set("status", selectedStatus);
    if (selectedAssignee) params.set("assigned_to", selectedAssignee);
    const res = await fetch(`${API_BASE}/tasks?${params.toString()}`, { headers: authHeaders });
    const data = await res.json();
    if (res.ok) setTasks(data.items || []);
  }

  async function createTask(e: FormEvent) {
    e.preventDefault();
    setError("");
    const res = await fetch(`${API_BASE}/tasks`, {
      method: "POST",
      headers: authHeaders,
      body: JSON.stringify({
        title: newTaskTitle,
        project_id: Number(newTaskProjectId),
        assigned_to: newTaskAssignee ? Number(newTaskAssignee) : null,
        due_date: newTaskDueDate || null
      })
    });
    const data = await res.json();
    if (!res.ok) {
      setError(data.detail || "Failed to create task");
      return;
    }
    setShowModal(false);
    setNewTaskTitle("");
    setNewTaskProjectId("");
    setNewTaskAssignee("");
    setNewTaskDueDate("");
    loadTasks();
  }

  useEffect(() => {
    if (!token) return;
    loadProjects();
    loadUsers();
  }, [token]);

  useEffect(() => {
    if (!token) return;
    loadTasks();
  }, [token, selectedProject, selectedStatus, selectedAssignee]);

  if (!token) {
    return (
      <main className="container">
        <div className="card" style={{ maxWidth: 420, margin: "100px auto" }}>
          <h2>Login</h2>
          <form className="grid" onSubmit={login}>
            <input
              placeholder="Email"
              value={loginEmail}
              onChange={(e) => setLoginEmail(e.target.value)}
            />
            <input
              type="password"
              placeholder="Password"
              value={loginPassword}
              onChange={(e) => setLoginPassword(e.target.value)}
            />
            <button type="submit">Sign in</button>
          </form>
          {error ? <p className="error">{error}</p> : null}
        </div>
      </main>
    );
  }

  return (
    <main className="container grid">
      <div className="row" style={{ justifyContent: "space-between", alignItems: "center" }}>
        <h2>Project Dashboard</h2>
        <button style={{ maxWidth: 170 }} onClick={() => setShowModal(true)}>
          Create Task
        </button>
      </div>

      <section className="card">
        <h3>Projects</h3>
        <div className="grid grid-2">
          {projects.map((project) => (
            <div key={project.id} className="card">
              <strong>{project.name}</strong>
              <p>{project.description || "No description"}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="card">
        <h3>Tasks</h3>
        <div className="row">
          <select value={selectedProject} onChange={(e) => setSelectedProject(e.target.value)}>
            <option value="">Filter by project</option>
            {projects.map((p) => (
              <option key={p.id} value={p.id}>
                {p.name}
              </option>
            ))}
          </select>
          <select value={selectedStatus} onChange={(e) => setSelectedStatus(e.target.value)}>
            <option value="">Filter by status</option>
            <option value="todo">todo</option>
            <option value="in_progress">in_progress</option>
            <option value="done">done</option>
          </select>
          <select value={selectedAssignee} onChange={(e) => setSelectedAssignee(e.target.value)}>
            <option value="">Filter by assignee</option>
            {users.map((u) => (
              <option key={u.id} value={u.id}>
                {u.name}
              </option>
            ))}
          </select>
        </div>
        <table>
          <thead>
            <tr>
              <th>Title</th>
              <th>Status</th>
              <th>Project ID</th>
              <th>Assignee</th>
              <th>Due Date</th>
            </tr>
          </thead>
          <tbody>
            {tasks.map((task) => (
              <tr key={task.id}>
                <td>{task.title}</td>
                <td>{task.status}</td>
                <td>{task.project_id}</td>
                <td>{task.assigned_to || "-"}</td>
                <td>{task.due_date || "-"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      {showModal ? (
        <div className="modal-backdrop">
          <div className="modal">
            <h3>Create Task</h3>
            <form className="grid" onSubmit={createTask}>
              <input
                placeholder="Task title"
                value={newTaskTitle}
                onChange={(e) => setNewTaskTitle(e.target.value)}
                required
              />
              <select
                value={newTaskProjectId}
                onChange={(e) => setNewTaskProjectId(e.target.value)}
                required
              >
                <option value="">Select project</option>
                {projects.map((p) => (
                  <option key={p.id} value={p.id}>
                    {p.name}
                  </option>
                ))}
              </select>
              <select value={newTaskAssignee} onChange={(e) => setNewTaskAssignee(e.target.value)}>
                <option value="">Select assignee (optional)</option>
                {users.map((u) => (
                  <option key={u.id} value={u.id}>
                    {u.name}
                  </option>
                ))}
              </select>
              <input
                type="date"
                value={newTaskDueDate}
                onChange={(e) => setNewTaskDueDate(e.target.value)}
              />
              <div className="row">
                <button type="submit">Create</button>
                <button
                  type="button"
                  className="secondary"
                  onClick={() => setShowModal(false)}
                >
                  Cancel
                </button>
              </div>
            </form>
          </div>
        </div>
      ) : null}

      {error ? <p className="error">{error}</p> : null}
    </main>
  );
}

