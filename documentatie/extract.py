import json

log_path = "/home/claudiu/.gemini/antigravity/brain/b0e050f7-29ca-4a92-b225-8f24df157bc7/.system_generated/logs/overview.txt"

with open(log_path, 'r') as f:
    lines = f.readlines()

for line in lines:
    try:
        idx = line.find("{")
        if idx != -1:
            json_str = line[idx:]
            data = json.loads(json_str)
            if data.get("step_index") in [78, 96]:
                print(f"--- STEP {data['step_index']} ---")
                print(data.get("content"))
    except Exception as e:
        pass
