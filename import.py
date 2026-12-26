import json
import urllib.request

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
            info["nips"] = [f"NIP{nip:02}" for nip in repo.get("nips", [])]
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

js = "var data = " + json.dumps(data, indent=2, ensure_ascii=False)
with open("spa/data.js", "w", encoding="utf-8") as file:
    file.write(js)
