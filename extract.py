import os
import re
import json

app_dir = r"C:\Users\thumm\.gemini\antigravity\brain\17e19c2a-5bf9-44ac-8d4c-57bb4ca55614\.system_generated\logs\transcript_full.jsonl"
task_html = ""
with open(app_dir, "r", encoding="utf-8") as f:
    for line in f:
        try:
            data = json.loads(line)
            if data.get("source") == "USER_EXPLICIT" and "task cancellation is not working" in data.get("content", ""):
                task_html = data["content"]
        except Exception:
            pass

if task_html:
    # Extract just the HTML part
    start_idx = task_html.find("<!DOCTYPE html>")
    if start_idx != -1:
        task_html = task_html[start_idx:]
        end_idx = task_html.rfind("</html>")
        if end_idx != -1:
            task_html = task_html[:end_idx+7]
            
    with open(r"d:\ProjectMate\task-constellation.html", "w", encoding="utf-8") as f:
        f.write(task_html)
    print("Wrote task-constellation.html")
else:
    print("Could not find task-constellation.html in transcript!")

