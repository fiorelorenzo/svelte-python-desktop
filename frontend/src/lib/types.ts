/**
 * Response types from Python API.
 * These match the return types from src/app/api.py
 */

export interface GreetResponse {
  message: string;
}

export interface AppInfoResponse {
  name: string;
  version: string;
  python_backend: boolean;
}

export interface EchoResponse {
  received: unknown;
  type: string;
}
