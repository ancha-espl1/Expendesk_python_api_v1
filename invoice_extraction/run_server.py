import os
import sys
import django
import uvicorn
import traceback

from config_loader import load_config

if __name__ == "__main__":
    try:
        print("=" * 50)
        print("🚀 Starting EXE Server...")
        print("=" * 50)

        print(f"Executable Path: {sys.executable}")

        # Django setup
        os.environ.setdefault("DJANGO_SETTINGS_MODULE", "invoice_extraction.settings_exe")
        django.setup()

        print("✅ Django initialized")

        # Load config
        config = load_config()

        HOST = config.get("host", "127.0.0.1")
        PORT = int(config.get("port", 8000))
        RELOAD = config.get("reload", False)
        LOG_LEVEL = config.get("log_level", "info")

        print("=" * 50)
        print("🚀 ASGI Server Starting (Uvicorn)")
        print("=" * 50)
        print(f"Host: {HOST}")
        print(f"Port: {PORT}")
        print(f"Reload: {RELOAD}")
        print(f"URL: http://{HOST}:{PORT}")
        print("=" * 50)

        # Run server
        uvicorn.run(
            "invoice_extraction.asgi:application",
            host=HOST,
            port=PORT,
            reload=RELOAD,
            log_level=LOG_LEVEL,
        )

    except Exception:
        print("\n❌ ERROR OCCURRED:\n")
        traceback.print_exc()
        input("\nPress Enter to exit...")