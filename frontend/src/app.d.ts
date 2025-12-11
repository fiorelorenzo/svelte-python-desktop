/// <reference types="@sveltejs/kit" />

import type { GreetResponse, AppInfoResponse, EchoResponse } from "$lib/types";

// Types for pywebview JavaScript API

declare global {
  interface Window {
    pywebview?: PyWebView;
  }

  interface PyWebView {
    api: PyWebViewApi;
    state: Record<string, unknown>;
    platform: string;
  }

  /**
   * Python API methods exposed via pywebview.
   * These correspond to the methods in src/app/api.py
   */
  interface PyWebViewApi {
    /**
     * Greet a user by name.
     * @param name - The name to greet
     * @returns Promise with greeting message
     */
    greet(name: string): Promise<GreetResponse>;

    /**
     * Get application information.
     * @returns Promise with app info
     */
    get_app_info(): Promise<AppInfoResponse>;

    /**
     * Echo back the received data.
     * @param data - Any data to echo back
     * @returns Promise with echoed data and its type
     */
    echo(data: unknown): Promise<EchoResponse>;
  }
}

export {};
