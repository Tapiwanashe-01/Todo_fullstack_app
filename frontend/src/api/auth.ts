import client from "./client";
import type { LoginResponse } from "../types";

export const register = async (username: string, password: string) => {
  const { data } = await client.post("/register", { username, password });
  return data;
};

export const login = async (
  username: string,
  password: string
): Promise<LoginResponse> => {
  const { data } = await client.post<LoginResponse>("/login", {
    username,
    password,
  });
  return data;
};
