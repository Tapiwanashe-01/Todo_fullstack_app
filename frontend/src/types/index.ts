export interface LoginResponse {
  access_token: string;
  token_type: string;
}

export interface Todo {
  id: number;
  title: string;
  completed: boolean;
  user_id: number;
}

export interface ApiError {
  detail: string;
}

// Also export as a namespace for compatibility
export type { LoginResponse as LoginResponseType, Todo as TodoType };
