import { apiClient } from './client';

export interface AuthCredentials {
  email: string;
  password: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
}

export async function register(credentials: AuthCredentials): Promise<TokenResponse> {
  const { data } = await apiClient.post<TokenResponse>('/auth/register', credentials);
  return data;
}

export async function login(credentials: AuthCredentials): Promise<TokenResponse> {
  const { data } = await apiClient.post<TokenResponse>('/auth/login', credentials);
  return data;
}
