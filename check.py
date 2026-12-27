#!/usr/bin/env python3
import json

with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

with open("data.json", "w", encoding="utf-8") as file:
    file.write(json.dumps(data, indent=2, ensure_ascii=False))
