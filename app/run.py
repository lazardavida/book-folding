from __future__ import annotations

from pathlib import Path

if __package__ is None or __package__ == "":
    import sys

    sys.path.append(str(Path(__file__).resolve().parents[1]))
    from app import create_app  # type: ignore # pylint: disable=import-error
else:
    from app import create_app


app = create_app()
runtime_config = app.config.get("APP_CONFIG", {}).get("flask", {}).get("runtime", {})


if __name__ == "__main__":
    app.run(
        host=runtime_config.get("host", "127.0.0.1"),
        port=runtime_config.get("port", 5000),
    )
