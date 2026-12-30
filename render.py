#!/usr/bin/env python3

from jinja2 import Environment, FileSystemLoader, select_autoescape
import json

with open("data/config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

env = Environment(
    loader=FileSystemLoader("templates"),
    autoescape=select_autoescape(["html", "xml"]),
)

template = env.get_template("index.html")
html = template.render(config)

with open("docs/index.html", "w", encoding="utf-8") as file:
    file.write(html)
