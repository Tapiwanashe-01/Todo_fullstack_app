import client from "./client";
import type { Todo } from "../types";

export const fetchTodos = async (): Promise<Todo[]> => {
  const { data } = await client.get<Todo[]>("/todos");
  return data;
};

export const createTodo = async (title: string): Promise<Todo> => {
  const { data } = await client.post<Todo>("/todos", { title });
  return data;
};

export const updateTodo = async (
  id: number,
  updates: Partial<Pick<Todo, "title" | "completed">>
): Promise<Todo> => {
  const { data } = await client.put<Todo>(`/todos/${id}`, updates);
  return data;
};

export const deleteTodo = async (id: number): Promise<void> => {
  await client.delete(`/todos/${id}`);
};
