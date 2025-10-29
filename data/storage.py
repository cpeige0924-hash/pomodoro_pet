# data/storage.py
import json
import os

SAVE_FILE = "data/save_state.json"

DEFAULT_STATE = {
    "mode": None,
    "remaining": None,
    "completed_sessions": 0,
    "abandoned_sessions": 0
}

def save_state(data: dict):
    """保存当前状态到 JSON"""
    try:
        clean = {**DEFAULT_STATE, **(data or {})}
        os.makedirs(os.path.dirname(SAVE_FILE), exist_ok=True)
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(clean, f, indent=4)
        print("✅ State saved.")
    except Exception as e:
        print("❌ Error saving state:", e)

def load_state() -> dict:
    """加载上次保存的状态"""
    if not os.path.exists(SAVE_FILE):
        return DEFAULT_STATE.copy()
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return {**DEFAULT_STATE, **data}
    except Exception as e:
        print("❌ Error loading state:", e)
        return DEFAULT_STATE.copy()
