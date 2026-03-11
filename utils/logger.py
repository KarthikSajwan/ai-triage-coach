import json

def log_block(title, data):
    print("\n" + "="*60)
    print(f"🔹 {title}")
    print("="*60)
    print(json.dumps(data, indent=2))
    print("="*60 + "\n")