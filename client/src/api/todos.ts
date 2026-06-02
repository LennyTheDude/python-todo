import { apiClient } from './client';

export interface Todo {
  id: string;
  title: string;
  completed: boolean;
  created_at: string;
}

export async function fetchTodos(): Promise<Todo[]> {
  const { data } = await apiClient.get<Todo[]>('/todos');
  return data;
}

export async function createTodo(title: string): Promise<Todo> {
  const { data } = await apiClient.post<Todo>('/todos', { title });
  return data;
}

export async function updateTodo(id: string, completed: boolean): Promise<Todo> {
  const { data } = await apiClient.patch<Todo>(`/todos/${id}`, { completed });
  return data;
}

export async function deleteTodo(id: string): Promise<void> {
  await apiClient.delete(`/todos/${id}`);
}
