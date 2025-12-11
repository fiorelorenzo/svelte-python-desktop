/**
 * Type-safe wrapper for pywebview Python API.
 *
 * This module provides a convenient way to call Python functions
 * from Svelte components with full TypeScript support.
 */

import type {
  GreetResponse,
  AppInfoResponse,
  EchoResponse,
} from "$lib/types";

// Re-export types for convenience
export type { GreetResponse, AppInfoResponse, EchoResponse };

/**
 * Check if pywebview is available.
 */
export function isPyWebViewReady(): boolean {
  return typeof window !== "undefined" && window.pywebview !== undefined;
}

/**
 * Wait for pywebview to be ready.
 * Returns immediately if already ready, otherwise waits for the event.
 */
export function waitForPyWebView(): Promise<void> {
  return new Promise((resolve) => {
    if (isPyWebViewReady()) {
      resolve();
      return;
    }

    window.addEventListener("pywebviewready", () => resolve(), { once: true });
  });
}

/**
 * Get the pywebview API object.
 * Throws if pywebview is not ready.
 */
function getApi(): PyWebViewApi {
  if (!window.pywebview) {
    throw new Error(
      "pywebview is not ready. Call waitForPyWebView() first or check isPyWebViewReady().",
    );
  }
  return window.pywebview.api;
}

// Typed API functions

/**
 * Greet a user by name.
 */
export async function greet(name: string): Promise<GreetResponse> {
  return getApi().greet(name);
}

/**
 * Get application information.
 */
export async function getAppInfo(): Promise<AppInfoResponse> {
  return getApi().get_app_info();
}

/**
 * Echo back data (useful for testing communication).
 */
export async function echo(data: unknown): Promise<EchoResponse> {
  return getApi().echo(data);
}
