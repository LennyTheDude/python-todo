import type { Todo } from '../api/todos';

interface TodoItemProps {
  todo: Todo;
  onToggle: (id: string, completed: boolean) => void;
  onDelete: (id: string) => void;
}

export function TodoItem({ todo, onToggle, onDelete }: TodoItemProps) {
  return (
    <li className={`todo-item${todo.completed ? ' todo-item--completed' : ''}`}>
      <label className="todo-item__label">
        <input
          type="checkbox"
          checked={todo.completed}
          onChange={(e) => onToggle(todo.id, e.target.checked)}
        />
        <span className="todo-item__title">{todo.title}</span>
      </label>
      <button type="button" className="btn btn--danger btn--small" onClick={() => onDelete(todo.id)}>
        Delete
      </button>
    </li>
  );
}
