import json
import subprocess
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def read_status():
    return json.loads((ROOT / "status.json").read_text(encoding="utf-8-sig"))


def render_page(service, status, commit):
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(service)} · 服务状态</title>
  <style>
    body {{ margin: 0; background: #f4f6f5; color: #172820; font-family: "Inter", "Microsoft YaHei", sans-serif; }}
    main {{ max-width: 36rem; margin: 12vh auto; padding: 2rem; background: white; border-top: 4px solid #35694b; }}
    h1 {{ margin: 0 0 2rem; font-size: 2rem; }}
    dt {{ margin-top: 1.5rem; color: #4f6156; }}
    dd {{ margin: 0.4rem 0 0; }}
    strong {{ font-size: 1.5rem; }}
    code {{ overflow-wrap: anywhere; }}
  </style>
</head>
<body>
  <main>
    <h1>{escape(service)}</h1>
    <dl>
      <dt>服务状态</dt>
      <dd><strong>{escape(status)}</strong></dd>
      <dt>提交 SHA</dt>
      <dd><code>{escape(commit)}</code></dd>
    </dl>
  </main>
</body>
</html>
"""


def main():
    record = read_status()
    commit = subprocess.check_output(
        ["git", "rev-parse", "--verify", "HEAD"], cwd=ROOT, text=True
    ).strip()
    output = ROOT / "dist" / "index.html"
    output.parent.mkdir(exist_ok=True)
    output.write_text(
        render_page(record["service"], record["status"], commit), encoding="utf-8"
    )
    print(f"dist/index.html  {commit}")


if __name__ == "__main__":
    main()
