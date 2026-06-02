import { useCallback, useEffect, useState } from 'react';
import type { Todo } from '../api/todos';
import { createTodo, deleteTodo, fetchTodos, updateTodo } from '../api/todos';
import { TodoForm } from '../components/TodoForm';
import { TodoItem } from '../components/TodoItem';
import { useAuth } from '../hooks/useAuth';

export function Dashboard() {
  const { logout } = useAuth();
  const [todos, setTodos] = useState<Todo[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const loadTodos = useCallback(async () => {
    setError(null);
    try {
      const data = await fetchTodos();
      setTodos(data);
    } catch {
      setError('Failed to load todos');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadTodos();
  }, [loadTodos]);

  async function handleAdd(title: string) {
    const todo = await createTodo(title);
    setTodos((prev) => [todo, ...prev]);
  }

  async function handleToggle(id: string, completed: boolean) {
    const updated = await updateTodo(id, completed);
    setTodos((prev) => prev.map((t) => (t.id === id ? updated : t)));
  }

  async function handleDelete(id: string) {
    await deleteTodo(id);
    setTodos((prev) => prev.filter((t) => t.id !== id));
  }

  return (
    <div className="dashboard">
      <header className="dashboard__header">
        <h1>My Todos</h1>
        <div className="dashboard__actions">
          <button type="button" className="btn btn--ghost" onClick={logout}>
            Logout
          </button>
        </div>
      </header>

      <TodoForm onAdd={handleAdd} />

      {loading && <p className="muted">Loading…</p>}
      {error && <p className="error">{error}</p>}

      {!loading && todos.length === 0 && (
        <p className="muted empty-state">No todos yet. Add one above!</p>
      )}

      <ul className="todo-list">
        {todos.map((todo) => (
          <TodoItem key={todo.id} todo={todo} onToggle={handleToggle} onDelete={handleDelete} />
        ))}
      </ul>

    </div>
  );
}
