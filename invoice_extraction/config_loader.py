import json
import os
import sys

def load_config():
    # 1. Check EXE directory (MOST IMPORTANT)
    exe_dir = os.path.dirname(sys.executable)
    config_path = os.path.join(exe_dir, "config.json")

    if os.path.exists(config_path):
        print(f"✅ Loaded config from EXE directory: {config_path}")
        with open(config_path, "r") as f:
            return json.load(f)

    # 2. Check PyInstaller temp folder
    if hasattr(sys, '_MEIPASS'):
        config_path = os.path.join(sys._MEIPASS, "config.json")
        if os.path.exists(config_path):
            print(f"✅ Loaded config from bundle: {config_path}")
            with open(config_path, "r") as f:
                return json.load(f)

    # 3. Fallback (normal Python run)
    config_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")
    if os.path.exists(config_path):
        print(f"✅ Loaded config from project: {config_path}")
        with open(config_path, "r") as f:
            return json.load(f)

    raise FileNotFoundError("❌ config.json not found anywhere")