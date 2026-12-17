#!/usr/bin/env python3
import json, subprocess, struct
from pathlib import Path
app=Path("apps/ambient_config")
s=json.loads((app/"app.json").read_text())
assert s["id"]=="ambient_config" and s["title"]=="M_LED"
assert s["screens"][0]["title"]==s["texts"]["zh-CN"]["title"]=="M_LED"
assert subprocess.check_output(["git","hash-object",str(app/"icon.png")],text=True).strip()=="f0c0d86270d857e2e014e3eb8ad1c4ceaf60077d"
b=(app/"icon.png").read_bytes()
assert b.startswith(bytes.fromhex("89504e470d0a1a0a")) and struct.unpack(">II",b[16:24])==(140,140)
