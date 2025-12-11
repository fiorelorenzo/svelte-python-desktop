# Svelte Python Desktop

A modern desktop application template combining **pywebview** (Python) with **SvelteKit** (TypeScript). Build native desktop apps with a Python backend and a reactive Svelte frontend.

## Features

- **Python Backend**: Full access to Python ecosystem, system APIs, and native capabilities
- **SvelteKit Frontend**: Modern, reactive UI with TypeScript support and Svelte 5 runes
- **Type-Safe Communication**: Fully typed API layer between Python and JavaScript
- **Hot Reload**: Both Python (via Jurigged) and frontend (via Vite HMR) hot reload during development
- **Cross-Platform**: Works on macOS, Windows, and Linux

## Tech Stack

| Layer    | Technology                     |
| -------- | ------------------------------ |
| Backend  | Python 3.12+, pywebview 5.0+   |
| Frontend | SvelteKit 2, Svelte 5, TypeScript |
| Tooling  | uv, Vite, ESLint, Prettier, Ruff, mypy |

## Quick Start

### Prerequisites

- [Python 3.12+](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/) (Python package manager)
- [Node.js 18+](https://nodejs.org/)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/svelte-python-desktop.git
cd svelte-python-desktop

# Install Python dependencies
uv sync

# Install frontend dependencies
cd frontend && npm install && cd ..
```

### Development

Start the app with hot reload enabled for both Python and frontend:

```bash
uv run python -m jurigged -v scripts/dev.py
```

This command:
1. Starts the Vite dev server (frontend hot reload)
2. Launches pywebview pointing to `localhost:5173`
3. Watches Python files for changes (via Jurigged)

### Production Build

```bash
# Build the frontend
cd frontend && npm run build && cd ..

# Run the production app
uv run python -m backend.main
```

## Project Structure

```
svelte-python-desktop/
├── backend/                 # Python backend
│   ├── __init__.py
│   ├── main.py              # App entry point, window configuration
│   └── api.py               # API methods exposed to JavaScript
├── frontend/                # SvelteKit frontend
│   ├── src/
│   │   ├── lib/
│   │   │   ├── api.ts       # Type-safe wrapper for Python API
│   │   │   └── types.ts     # TypeScript interfaces for API responses
│   │   └── routes/
│   │       └── +page.svelte # Main page component
│   ├── static/              # Static assets (favicon, images)
│   └── package.json
├── scripts/
│   └── dev.py               # Development server script
└── pyproject.toml           # Python project configuration
```

## How It Works

### Python to JavaScript Communication

The Python `Api` class in `backend/api.py` exposes methods to JavaScript:

```python
# backend/api.py
class Api:
    def greet(self, name: str) -> dict[str, Any]:
        return {"message": f"Hello, {name}!"}

    def get_app_info(self) -> dict[str, Any]:
        return {"name": "My App", "version": "1.0.0"}
```

### JavaScript to Python Calls

Call Python methods from Svelte using the typed wrapper in `frontend/src/lib/api.ts`:

```typescript
// frontend/src/lib/api.ts
import { greet, getAppInfo } from '$lib/api';

// Call Python backend
const result = await greet('World');
console.log(result.message); // "Hello, World!"

const info = await getAppInfo();
console.log(info.version); // "1.0.0"
```

### Type Safety

Define TypeScript interfaces that match your Python return types:

```typescript
// frontend/src/lib/types.ts
export interface GreetResponse {
  message: string;
}

export interface AppInfoResponse {
  name: string;
  version: string;
}
```

## Adding New API Methods

1. **Add the Python method** in `backend/api.py`:

```python
def calculate(self, a: int, b: int) -> dict[str, Any]:
    return {"result": a + b}
```

2. **Add the TypeScript interface** in `frontend/src/lib/types.ts`:

```typescript
export interface CalculateResponse {
  result: number;
}
```

3. **Add the typed wrapper** in `frontend/src/lib/api.ts`:

```typescript
export async function calculate(a: number, b: number): Promise<CalculateResponse> {
  return getApi().calculate(a, b);
}
```

4. **Use it in your Svelte component**:

```svelte
<script lang="ts">
  import { calculate } from '$lib/api';

  async function handleCalculate() {
    const result = await calculate(5, 3);
    console.log(result.result); // 8
  }
</script>
```

## Configuration

### Window Settings

Configure the desktop window in `backend/main.py`:

```python
webview.create_window(
    title="My App",           # Window title
    url=url,                  # Frontend URL
    js_api=api,               # Python API instance
    width=1280,               # Initial width
    height=720,               # Initial height
    min_size=(800, 600),      # Minimum window size
    resizable=True,           # Allow resizing
    frameless=False,          # Show window frame
    easy_drag=False,          # Easy window dragging
    fullscreen=False,         # Start in fullscreen
    on_top=False,             # Always on top
)
```

### SvelteKit Configuration

The frontend uses `@sveltejs/adapter-static` for static site generation, configured in `frontend/svelte.config.js`. This generates static HTML/JS/CSS files that pywebview serves directly.

## Code Quality

### Linting and Formatting

```bash
# Python
uv run ruff check backend/           # Lint
uv run ruff format backend/          # Format
uv run mypy backend/                 # Type check

# Frontend
cd frontend
npm run lint                         # ESLint
npm run format                       # Prettier
npm run check                        # Svelte + TypeScript check
```

### Pre-commit (Optional)

Add pre-commit hooks for automatic code quality checks:

```bash
uv add --dev pre-commit
uv run pre-commit install
```

## Packaging for Distribution

To distribute your app as a standalone executable, use [PyInstaller](https://pyinstaller.org/) or [py2app](https://py2app.readthedocs.io/):

### PyInstaller (Cross-platform)

```bash
uv add --dev pyinstaller

# Build the frontend first
cd frontend && npm run build && cd ..

# Create executable
uv run pyinstaller --name "MyApp" \
    --windowed \
    --add-data "frontend/build:frontend/build" \
    backend/main.py
```

### py2app (macOS)

```bash
uv add --dev py2app

# Create setup.py for py2app, then:
uv run python setup.py py2app
```

## Troubleshooting

### pywebview not detected in browser

This is expected when opening `localhost:5173` directly in a browser. The Python backend is only available when running through pywebview. Use the development command to start the full app.

### Hot reload not working (Python)

Make sure you're using Jurigged:
```bash
uv run python -m jurigged -v scripts/dev.py
```

### Window not appearing (macOS)

On macOS, you may need to grant accessibility permissions. Also ensure you have a compatible WebKit version installed.

### Frontend build errors

Clear the build cache and reinstall:
```bash
cd frontend
rm -rf node_modules .svelte-kit build
npm install
npm run build
```

## Resources

- [pywebview Documentation](https://pywebview.flowrl.com/)
- [SvelteKit Documentation](https://kit.svelte.dev/)
- [Svelte 5 Runes](https://svelte.dev/docs/svelte/what-are-runes)
- [uv Documentation](https://docs.astral.sh/uv/)

## License

MIT License - feel free to use this template for your own projects.
