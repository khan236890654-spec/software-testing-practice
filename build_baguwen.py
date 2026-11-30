"""把 八股本.md 生成为手机友好的单文件 HTML。

用法：双击 生成手机版.bat，或者运行
    .venv\\Scripts\\python.exe build_baguwen.py
"""

import html
import re
from pathlib import Path

BASE = Path(__file__).parent
SRC = BASE / "八股本.md"
OUT = BASE / "八股本.html"

FIELD_RE = re.compile(r"^[-*]\s*([^：:]+)[：:]\s*(.*)$")


def parse(md_text: str):
    sections = []
    cur_section = None
    cur_card = None

    for line in md_text.splitlines():
        s = line.strip()
        if not s:
            continue

        if s.startswith("## "):
            cur_section = {"title": s[3:].strip(), "cards": []}
            sections.append(cur_section)
            cur_card = None
            continue

        if s.startswith("### "):
            if cur_section is None:
                continue
            cur_card = {"q": s[4:].strip(), "fields": [], "status": "⬜"}
            cur_section["cards"].append(cur_card)
            continue

        if s.startswith("#"):
            # 一级标题（文件大标题），跳过
            continue

        m = FIELD_RE.match(s)
        if m and cur_card is not None:
            key, val = m.group(1).strip(), m.group(2).strip()
            if key == "状态":
                cur_card["status"] = val or "⬜"
            elif val:
                cur_card["fields"].append((key, val))
            else:
                cur_card["fields"].append((key, ""))
            continue

    return sections


def build_html(sections) -> str:
    total = sum(len(s["cards"]) for s in sections)
    mastered = sum(1 for s in sections for c in s["cards"] if c["status"] == "✅")
    partial = sum(1 for s in sections for c in s["cards"] if c["status"] == "🟡")

    parts = []
    idx = 0
    for sec in sections:
        if not sec["cards"]:
            continue
        parts.append(f'<h2>{html.escape(sec["title"])}</h2>')
        for card in sec["cards"]:
            idx += 1
            body = "".join(
                f'<div class="row"><span class="k">{html.escape(k)}</span>'
                f'<span class="v">{html.escape(v) if v else "<em>待填</em>"}</span></div>'
                for k, v in card["fields"]
            )
            parts.append(
                f'<details class="card" data-status="{card["status"]}" '
                f'data-key="{html.escape(card["q"])[:60]}">'
                f'<summary><span class="q"><b>{idx}.</b> {html.escape(card["q"])}</span>'
                f'<span class="dot" title="点击切换掌握程度">{card["status"]}</span></summary>'
                f'<div class="body">{body}</div></details>'
            )

    cards_html = "\n".join(parts)

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>我的八股本</title>
<style>
  * {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}
  body {{
    margin: 0; padding: 0 14px 80px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", sans-serif;
    background: #f6f7f9; color: #1f2328; line-height: 1.65;
    font-size: 16px;
  }}
  header {{
    position: sticky; top: 0; z-index: 10;
    background: rgba(246,247,249,.96); backdrop-filter: blur(8px);
    margin: 0 -14px; padding: 14px 14px 10px;
    border-bottom: 1px solid #e5e7eb;
  }}
  h1 {{ font-size: 19px; margin: 0 0 8px; }}
  .stats {{ font-size: 13px; color: #57606a; margin-bottom: 10px; }}
  .stats b {{ color: #1f883d; }}
  #search {{
    width: 100%; padding: 10px 12px; font-size: 15px;
    border: 1px solid #d0d7de; border-radius: 10px; background: #fff;
    outline: none;
  }}
  #search:focus {{ border-color: #0969da; }}
  h2 {{
    font-size: 15px; color: #57606a; margin: 26px 0 10px;
    padding-left: 10px; border-left: 4px solid #0969da;
  }}
  .card {{
    background: #fff; border: 1px solid #e5e7eb; border-radius: 12px;
    margin-bottom: 10px; overflow: hidden;
  }}
  .card[data-status="✅"] {{ border-color: #b7e4c7; }}
  summary {{
    list-style: none; cursor: pointer; padding: 13px 14px;
    display: flex; align-items: flex-start; gap: 10px;
    font-size: 15px; font-weight: 550;
  }}
  summary::-webkit-details-marker {{ display: none; }}
  .q {{ flex: 1; }}
  .q b {{ color: #8c959f; font-weight: 400; margin-right: 2px; }}
  .dot {{ flex: none; font-size: 17px; line-height: 1.2; padding: 0 2px; }}
  .body {{ padding: 0 14px 14px; }}
  details[open] {{ background: #fbfcfd; }}
  .row {{ display: flex; gap: 8px; padding: 6px 0; border-top: 1px dashed #eaecef; font-size: 14.5px; }}
  .k {{ flex: none; width: 56px; color: #57606a; }}
  .v {{ flex: 1; color: #1f2328; }}
  .v em {{ color: #b1b8c0; font-style: normal; }}
  .hidden {{ display: none; }}
  footer {{ margin-top: 30px; font-size: 12.5px; color: #8c959f; text-align: center; }}
</style>
</head>
<body>
<header>
  <h1>我的八股本</h1>
  <div class="stats">共 <b>{total}</b> 条 ｜ 已掌握 <b id="m">{mastered}</b> ｜ 半懂 <b id="p">{partial}</b> ｜ 未答 <b id="n">{total - mastered - partial}</b></div>
  <input id="search" type="search" placeholder="搜索关键词，如「边界值」">
</header>
{cards_html}
<footer>点右上角小圆点切换掌握状态 ｜ 状态存在本机浏览器里</footer>

<script>
(function () {{
  var KEY = 'baguwen-status-v1';
  var store = {{}};
  try {{ store = JSON.parse(localStorage.getItem(KEY) || '{{}}'); }} catch (e) {{ store = {{}}; }}

  var cards = Array.prototype.slice.call(document.querySelectorAll('.card'));
  var CYCLE = ['⬜', '🟡', '✅'];

  function keyOf(card) {{
    return card.getAttribute('data-key') || '';
  }}

  function refresh() {{
    var m = 0, p = 0, n = 0;
    cards.forEach(function (c) {{
      var s = c.getAttribute('data-status');
      if (s === '✅') m++; else if (s === '🟡') p++; else n++;
    }});
    document.getElementById('m').textContent = m;
    document.getElementById('p').textContent = p;
    document.getElementById('n').textContent = n;
  }}

  cards.forEach(function (card) {{
    var k = keyOf(card);
    if (store[k]) {{
      card.setAttribute('data-status', store[k]);
      card.querySelector('.dot').textContent = store[k];
    }}
    var dot = card.querySelector('.dot');
    dot.addEventListener('click', function (e) {{
      e.preventDefault(); e.stopPropagation();
      var cur = card.getAttribute('data-status');
      var next = CYCLE[(CYCLE.indexOf(cur) + 1) % 3];
      card.setAttribute('data-status', next);
      dot.textContent = next;
      store[k] = next;
      try {{ localStorage.setItem(KEY, JSON.stringify(store)); }} catch (err) {{}}
      refresh();
    }});
  }});

  refresh();

  var input = document.getElementById('search');
  input.addEventListener('input', function () {{
    var kw = input.value.trim().toLowerCase();
    cards.forEach(function (c) {{
      var hit = !kw || c.textContent.toLowerCase().indexOf(kw) > -1;
      c.classList.toggle('hidden', !hit);
      if (kw && hit) c.open = true;
    }});
    Array.prototype.forEach.call(document.querySelectorAll('h2'), function (h2) {{
      var el = h2.nextElementSibling, any = false;
      while (el && el.tagName === 'DETAILS') {{
        if (!el.classList.contains('hidden')) any = true;
        el = el.nextElementSibling;
      }}
      h2.classList.toggle('hidden', !any);
    }});
  }});
}})();
</script>
</body>
</html>
"""


def main():
    sections = parse(SRC.read_text(encoding="utf-8"))
    OUT.write_text(build_html(sections), encoding="utf-8")
    total = sum(len(s["cards"]) for s in sections)
    print(f"已生成 {OUT.name} ｜ {len(sections)} 个模块，{total} 条题目")


if __name__ == "__main__":
    main()
