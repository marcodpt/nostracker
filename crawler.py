#!/usr/bin/env python3

import re
import json
from urllib.request import urlopen

with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

GH = [repo["gh"] for repo in data]
Missing = []

with urlopen(
    'https://raw.githubusercontent.com/' +
    'aljazceru/awesome-nostr/refs/heads/main/README.md'
) as response:
    text = response.read().decode("utf-8")

for m in re.finditer(
    r"\(https:\/\/img.shields.io\/github\/stars\/([^\/]+)\/([^\/\?\)]+)"
, text):
    user, repo = m.groups()
    if repo.endswith(".svg"):
        repo = repo[:-4]
    path = user+"/"+repo
    if path not in GH and path not in Missing:
        Missing.append(path)

for m in re.finditer(
    r"\(https:\/\/github.com\/([^\/]+)\/([^\/\?\)\#]+)"
, text):
    user, repo = m.groups()
    if repo.endswith(".git"):
        repo = repo[:-4]
    path = user+"/"+repo
    if path not in GH and path not in Missing:
        Missing.append(path)

for repo in Missing:
    print("https://github.com/"+repo)

Links = []
for m in re.findall(r"https?:\/\/[^\?\)\]\s\#]+", text):
    if m not in Links and "github" not in m:
        Links.append(m)
Links.sort()

for link in Links:
    print(link)
