#!/usr/bin/env python3
"""Builds controller.html: the nine studies (curves from studies.json) and a live loop to steer."""
import json
from pathlib import Path
HERE = Path(__file__).parent
data = json.loads((HERE / "studies.json").read_text()); data.pop("sweep")
html = (HERE / "page_template.html").read_text().replace("/*DATA*/null", json.dumps(data))
(HERE / "controller.html").write_text(html)
print("wrote controller.html", len(html), "bytes")
