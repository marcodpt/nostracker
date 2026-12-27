import json
import urllib.request
from datetime import date
from pathlib import Path
import re

try:
    with open("token.json", "r", encoding="utf-8") as file:
        token = json.load(file)
except:
    token = {}

def github(repo: str):
    url = f"https://api.github.com/repos/{repo['gh']}"

    headers = {}
    if "gh" in token:
        headers["Authorization"] = f"Bearer {token['gh']}"
        headers["X-GitHub-Api-Version"] = "2022-11-28"
        headers["Accept"] = "application/vnd.github+json"
        headers["User-Agent"] = "nostracker"

    req = urllib.request.Request(url, headers = headers)

    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode("utf-8"))
            info = {}
            info["nips"] = [f"NIP-{nip:02}" for nip in repo.get("nips", [])]
            info["category"] = repo.get("category", "")
            info["title"] = data.get("name", "")
            info["description"] = data.get("description", "")
            info["repository"] = data.get("html_url", "")
            info["url"] = data["homepage"] or data["html_url"] or ""
            info["stars"] = data.get("stargazers_count", 0)
            info["language"] = data.get("language", "")
            info["forks"] = data.get("forks_count", 0)
            info["issues"] = data.get("open_issues", 0)
            info["license"] = (data["license"] or {}).get("spdx_id", "")
            info["tags"] = data.get("topics", [])
            info["since"] = data.get("created_at", "")[:10]
            info["last"] = data.get("pushed_at", "")[:10]
            return info
    except urllib.error.HTTPError as e:
        print(f"[{repo['gh']}] {e.code} {e.reason}")

with open("data.json", "r", encoding="utf-8") as file:
    repos = json.load(file)

data = []
for repo in repos:
    info = github(repo)
    if info is not None:
        data.append(info)

data = sorted(data, key=lambda u: u["stars"], reverse=True)

js = "const data = " + json.dumps(data, indent=2, ensure_ascii=False)
with open("docs/data.js", "w", encoding="utf-8") as file:
    file.write(js)

with open("spec.json", "r", encoding="utf-8") as file:
    spec = file.read()
    with open("docs/spec.js", "w", encoding="utf-8") as file:
        file.write("const spec = "+spec)

path = Path("docs/index.html")
built = date.today().isoformat()

pattern = re.compile(r"^([ \t]+Last built:).*$", re.MULTILINE)
html = path.read_text(encoding="utf-8")

html = pattern.sub(rf"\1 {built}", html, count=1)
path.write_text(html, encoding="utf-8")
