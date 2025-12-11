<script lang="ts">
  import { onMount } from "svelte";
  import {
    waitForPyWebView,
    isPyWebViewReady,
    greet,
    getAppInfo,
    echo,
    type AppInfoResponse,
    type EchoResponse,
  } from "$lib/api";

  let ready = $state(false);
  let name = $state("World");
  let greetingResult = $state<string | null>(null);
  let appInfo = $state<AppInfoResponse | null>(null);
  let echoInput = $state('{"test": true, "count": 42}');
  let echoResult = $state<EchoResponse | null>(null);
  let error = $state<string | null>(null);
  let loading = $state<string | null>(null);

  onMount(async () => {
    if (isPyWebViewReady()) {
      ready = true;
    } else {
      try {
        await Promise.race([
          waitForPyWebView(),
          new Promise((_, reject) =>
            setTimeout(
              () => reject(new Error("pywebview not available")),
              1000,
            ),
          ),
        ]);
        ready = true;
      } catch {
        ready = false;
      }
    }
  });

  async function handleGreet() {
    error = null;
    loading = "greet";
    try {
      const result = await greet(name);
      greetingResult = result.message;
    } catch (e) {
      error = e instanceof Error ? e.message : "Unknown error";
    } finally {
      loading = null;
    }
  }

  async function handleGetAppInfo() {
    error = null;
    loading = "appinfo";
    try {
      appInfo = await getAppInfo();
    } catch (e) {
      error = e instanceof Error ? e.message : "Unknown error";
    } finally {
      loading = null;
    }
  }

  async function handleEcho() {
    error = null;
    loading = "echo";
    try {
      const data = JSON.parse(echoInput);
      echoResult = await echo(data);
    } catch (e) {
      error = e instanceof Error ? e.message : "Unknown error";
    } finally {
      loading = null;
    }
  }
</script>

<main>
  <header>
    <h1>Svelte Python Desktop</h1>
    <p class="subtitle">pywebview + SvelteKit Demo</p>
  </header>

  {#if !ready}
    <div class="warning">
      <div class="warning-icon">!</div>
      <div class="warning-content">
        <strong>pywebview not detected</strong>
        <p>The app is running in browser-only mode. To test Python communication, start with:</p>
        <code>uv run python -m jurigged -v scripts/dev.py</code>
      </div>
    </div>
  {:else}
    <div class="status">
      <span class="status-dot"></span>
      Connected to Python backend
    </div>

    <div class="cards">
      <section class="card">
        <div class="card-header">
          <span class="card-icon">👋</span>
          <h2>Greet</h2>
        </div>
        <p class="card-description">
          Send a name to the Python backend which returns a personalized greeting message.
          Demonstrates passing string parameters from JavaScript to Python.
        </p>
        <div class="form-row">
          <input type="text" bind:value={name} placeholder="Enter a name" />
          <button onclick={handleGreet} disabled={loading === "greet"}>
            {loading === "greet" ? "..." : "Greet"}
          </button>
        </div>
        {#if greetingResult}
          <div class="result success">
            <span class="result-label">Response:</span>
            {greetingResult}
          </div>
        {/if}
      </section>

      <section class="card">
        <div class="card-header">
          <span class="card-icon">ℹ️</span>
          <h2>App Info</h2>
        </div>
        <p class="card-description">
          Retrieve runtime environment information from the backend: Python version,
          operating system, and application name. Useful for diagnostics.
        </p>
        <button onclick={handleGetAppInfo} disabled={loading === "appinfo"}>
          {loading === "appinfo" ? "Loading..." : "Get Info"}
        </button>
        {#if appInfo}
          <div class="result">
            <span class="result-label">Response:</span>
            <pre>{JSON.stringify(appInfo, null, 2)}</pre>
          </div>
        {/if}
      </section>

      <section class="card">
        <div class="card-header">
          <span class="card-icon">🔄</span>
          <h2>Echo</h2>
        </div>
        <p class="card-description">
          Send arbitrary JSON data to the backend which returns it with a timestamp.
          Demonstrates serialization/deserialization of complex objects between JS and Python.
        </p>
        <div class="form-row">
          <input type="text" bind:value={echoInput} placeholder="JSON data" />
          <button onclick={handleEcho} disabled={loading === "echo"}>
            {loading === "echo" ? "..." : "Send"}
          </button>
        </div>
        {#if echoResult}
          <div class="result">
            <span class="result-label">Response:</span>
            <pre>{JSON.stringify(echoResult, null, 2)}</pre>
          </div>
        {/if}
      </section>
    </div>

    {#if error}
      <div class="error">
        <strong>Error:</strong> {error}
      </div>
    {/if}

    <footer>
      <p>This demo showcases bidirectional communication between a Svelte frontend and Python backend via pywebview.</p>
    </footer>
  {/if}
</main>

<style>
  :global(body) {
    margin: 0;
    font-family:
      -apple-system,
      BlinkMacSystemFont,
      "Segoe UI",
      Roboto,
      Oxygen,
      Ubuntu,
      sans-serif;
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    color: #eee;
    min-height: 100vh;
  }

  main {
    max-width: 700px;
    margin: 0 auto;
    padding: 2rem;
  }

  header {
    text-align: center;
    margin-bottom: 2rem;
  }

  h1 {
    margin: 0;
    color: #fff;
    font-size: 2.5rem;
    font-weight: 700;
  }

  .subtitle {
    color: #888;
    margin-top: 0.5rem;
    font-size: 1.1rem;
  }

  h2 {
    font-size: 1.25rem;
    margin: 0;
    color: #fff;
    font-weight: 600;
  }

  .cards {
    display: flex;
    flex-direction: column;
    gap: 1rem;
  }

  .card {
    background: rgba(22, 33, 62, 0.8);
    padding: 1.5rem;
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    backdrop-filter: blur(10px);
    transition: transform 0.2s, box-shadow 0.2s;
  }

  .card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.3);
  }

  .card-header {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.75rem;
  }

  .card-icon {
    font-size: 1.5rem;
  }

  .card-description {
    color: #9ca3af;
    font-size: 0.9rem;
    line-height: 1.5;
    margin: 0 0 1rem 0;
  }

  .form-row {
    display: flex;
    gap: 0.75rem;
  }

  input {
    flex: 1;
    padding: 0.75rem 1rem;
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 8px;
    background: rgba(15, 15, 35, 0.8);
    color: #fff;
    font-size: 1rem;
    transition: border-color 0.2s, box-shadow 0.2s;
  }

  input:focus {
    outline: none;
    border-color: #4a9eff;
    box-shadow: 0 0 0 3px rgba(74, 158, 255, 0.2);
  }

  input::placeholder {
    color: #6b7280;
  }

  button {
    padding: 0.75rem 1.5rem;
    background: linear-gradient(135deg, #4a9eff 0%, #6366f1 100%);
    color: #fff;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    font-size: 1rem;
    font-weight: 500;
    transition: transform 0.2s, box-shadow 0.2s, opacity 0.2s;
    white-space: nowrap;
  }

  button:hover:not(:disabled) {
    transform: translateY(-1px);
    box-shadow: 0 4px 15px rgba(74, 158, 255, 0.4);
  }

  button:active:not(:disabled) {
    transform: translateY(0);
  }

  button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }

  .result {
    margin-top: 1rem;
    padding: 1rem;
    background: rgba(15, 15, 35, 0.8);
    border-radius: 8px;
    border: 1px solid rgba(255, 255, 255, 0.05);
    font-family: "SF Mono", Monaco, "Cascadia Code", monospace;
    font-size: 0.9rem;
    line-height: 1.5;
  }

  .result-label {
    display: block;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #6b7280;
    margin-bottom: 0.5rem;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }

  .result.success {
    border-left: 3px solid #4ade80;
  }

  .result pre {
    margin: 0;
    white-space: pre-wrap;
    word-break: break-all;
    color: #e5e7eb;
  }

  .status {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.5rem;
    background: rgba(13, 77, 13, 0.3);
    color: #4ade80;
    padding: 0.75rem 1rem;
    border-radius: 8px;
    margin-bottom: 1.5rem;
    border: 1px solid rgba(74, 222, 128, 0.2);
    font-weight: 500;
  }

  .status-dot {
    width: 8px;
    height: 8px;
    background: #4ade80;
    border-radius: 50%;
    animation: pulse 2s infinite;
  }

  @keyframes pulse {
    0%, 100% {
      opacity: 1;
      box-shadow: 0 0 0 0 rgba(74, 222, 128, 0.4);
    }
    50% {
      opacity: 0.8;
      box-shadow: 0 0 0 8px rgba(74, 222, 128, 0);
    }
  }

  .warning {
    display: flex;
    gap: 1rem;
    background: rgba(77, 61, 13, 0.3);
    color: #fbbf24;
    padding: 1.25rem;
    border-radius: 12px;
    border: 1px solid rgba(251, 191, 36, 0.2);
  }

  .warning-icon {
    width: 32px;
    height: 32px;
    background: rgba(251, 191, 36, 0.2);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: bold;
    flex-shrink: 0;
  }

  .warning-content {
    flex: 1;
  }

  .warning-content strong {
    display: block;
    margin-bottom: 0.5rem;
  }

  .warning-content p {
    margin: 0 0 0.75rem 0;
    color: #d4a72c;
    font-size: 0.9rem;
  }

  .warning-content code {
    display: block;
    background: rgba(15, 15, 35, 0.8);
    padding: 0.75rem 1rem;
    border-radius: 6px;
    font-size: 0.85rem;
    color: #fbbf24;
  }

  .error {
    background: rgba(77, 13, 13, 0.3);
    color: #f87171;
    padding: 1rem;
    border-radius: 8px;
    margin-top: 1rem;
    border: 1px solid rgba(248, 113, 113, 0.2);
  }

  footer {
    margin-top: 2rem;
    text-align: center;
    padding-top: 1.5rem;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
  }

  footer p {
    color: #6b7280;
    font-size: 0.85rem;
    margin: 0;
  }
</style>
