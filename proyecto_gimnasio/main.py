import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.main import app


def main() -> None:
    reload_mode = os.getenv("UVICORN_RELOAD", "1").lower() in {"1", "true", "yes", "on"}
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=reload_mode)


if __name__ == "__main__":
    main()
