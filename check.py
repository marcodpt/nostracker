#!/usr/bin/env python3
import json

categories = [
    "clients",
    "relays",
    "libraries",
    "tools",
    "informations"
]

with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

with open("spec.json", "r", encoding="utf-8") as file:
    spec = json.load(file)

for repo in data:
    errors = []

    if "gh" not in repo: 
        errors.append("No repository!")

    if "gh" in repo and repo["gh"].count("/") != 1:
        errors.append(f"Bad repository: {repo['gh']}")

    if repo["category"] not in categories:
        errors.append(f"Unknown category: {repo['category']}")

    for item in repo["spec"]:
        if item not in spec:
            errors.append(f"Unknown spec: {item}")

    if errors:
        print("***** ERROR *****")
        print(json.dumps(repo, indent=2, ensure_ascii=False))
        for error in errors:
            print(error)
