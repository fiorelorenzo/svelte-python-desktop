"""API class exposed to JavaScript via pywebview."""

from typing import Any


class Api:
    """Python API exposed to JavaScript.

    All public methods are accessible from JavaScript as:
    `pywebview.api.method_name()`
    """

    def greet(self, name: str) -> dict[str, Any]:
        """Greet a user by name.

        Args:
            name: The name to greet.

        Returns:
            A dictionary with the greeting message.
        """
        return {"message": f"Hello, {name}! Greetings from Python."}

    def get_app_info(self) -> dict[str, Any]:
        """Get application information.

        Returns:
            A dictionary with app info.
        """
        return {
            "name": "svelte-python-desktop",
            "version": "0.1.0",
            "python_backend": True,
        }

    def echo(self, data: Any) -> dict[str, Any]:
        """Echo back the received data.

        Args:
            data: Any data to echo back.

        Returns:
            A dictionary with the echoed data and its type.
        """
        return {
            "received": data,
            "type": type(data).__name__,
        }
