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

GH = []
for repo in data:
    errors = []

    if "gh" not in repo or not repo["gh"]: 
        errors.append("No repository!")
    else:
        if repo["gh"].count("/") != 1:
            errors.append(f"Bad repository: {repo['gh']}")
        if repo["gh"] in GH:
            errors.append(f"Duplicate repository: {repo['gh']}")
        GH.append(repo["gh"])

    if "category" not in repo or not repo["category"]: 
        errors.append("No category!")
    else:
        if repo["category"] not in categories:
            errors.append(f"Unknown category: {repo['category']}")

    if "spec" not in repo:
        errors.append("No spec!")
    else:
        if isinstance(repo["spec"], list):
            for item in repo["spec"]:
                if item not in spec:
                    errors.append(f"Unknown spec: {item}")
            if len(repo["spec"]) != len(set(repo["spec"])):
                errors.append("The spec contains duplicate items.")
        else:
            errors.append("spec must be an array!")

    for prop in set(repo.keys()) - {"gh", "category", "spec"}:
        errors.append("Unknown property: "+prop)

    if errors:
        print("***** ERROR *****")
        print(json.dumps(repo, indent=2, ensure_ascii=False))
        for error in errors:
            print(error)
