#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查页面的 16 档横向溢出，以及标准刊头的说明栏和目录。

用法：python3 probe.py <目标.html> [--template <模板.html>]
有检查失败、测量缺档或浏览器错误时，进程返回非零退出码。
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

WIDTHS = [320, 360, 375, 390, 414, 430, 600, 680, 744, 768, 800, 860, 900, 1024, 1280, 1440]
TOC_WRAP_ALLOWANCE = {("pagsmile-analysis.html", 320): 3}

PROBE_TMPL = r"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"></head>
<body><pre id="result"></pre><div id="hosts"></div>
<script>
const widths = %(widths)s;
const target = %(target)s;
const template = %(template)s;
const result = {widths: [], styles: null};

function publish(){
  document.getElementById('result').textContent = JSON.stringify(result);
}

// Chrome headless 的窗口有最小宽度，用 iframe 测量窄屏。
function loadFrame(url, width, height){
  return new Promise((resolve, reject)=>{
    const frame = document.createElement('iframe');
    frame.width = width;
    frame.height = height;
    frame.onload = ()=>{
      const doc = frame.contentDocument;
      const win = frame.contentWindow;
      if(!doc?.body || win.location.href !== new URL(url).href){
        reject(new Error('未能加载页面'));
        return;
      }
      resolve({doc, win});
    };
    frame.onerror = ()=>reject(new Error('未能加载页面'));
    frame.src = url;
    document.getElementById('hosts').appendChild(frame);
  });
}

function inScroller(el, win){
  for(let parent = el.parentElement; parent; parent = parent.parentElement){
    if(['auto','scroll','hidden'].includes(win.getComputedStyle(parent).overflowX)) return true;
  }
  return false;
}

function metaRows(meta){
  const rows = new Map();
  for(const item of meta.children){
    const box = item.getBoundingClientRect();
    const top = Math.round(box.top);
    if(!rows.has(top)) rows.set(top, []);
    rows.get(top).push(Math.round(box.left));
  }
  return [...rows.entries()].sort(([a], [b])=>a-b).map(([, lefts])=>lefts.sort((a,b)=>a-b));
}

// 数正文文字的行，跳过序号。Grid 同行拉伸后的元素高度不能用来判折行。
function wraps(link, doc){
  const walker = doc.createTreeWalker(link, NodeFilter.SHOW_TEXT);
  const rects = [];
  for(let node = walker.nextNode(); node; node = walker.nextNode()){
    if(node.parentElement.closest('i') || !node.textContent.trim()) continue;
    const range = doc.createRange();
    range.selectNodeContents(node);
    for(const rect of range.getClientRects()){
      if(rect.width && rect.height) rects.push(rect);
    }
  }
  if(rects.length < 2) return false;
  // 同一行的普通、加粗等文字可能有不同的字框上缘，取共同的垂直范围。
  return Math.max(...rects.map(r=>r.top)) >= Math.min(...rects.map(r=>r.bottom));
}

function measure(w, doc, win){
  const {scrollWidth: sw, clientWidth: cw} = doc.scrollingElement;
  if(cw <= 0) throw new Error('实际视口宽度无效');

  let worst = null;
  let right = cw;
  if(sw > cw){
    for(const el of doc.querySelectorAll('body *')){
      const edge = el.getBoundingClientRect().right;
      if(edge > right && !inScroller(el, win)){
        right = edge;
        worst = el.tagName.toLowerCase() + (el.id ? '#' + el.id : '')
          + [...el.classList].map(name=>'.' + name).join('');
      }
    }
  }

  const meta = doc.querySelector('.report-meta');
  const toc = doc.querySelector('.toc-inner');
  const links = toc ? [...toc.querySelectorAll('a')] : [];
  return {w, sw, cw, worst, right: Math.round(right), standard: Boolean(doc.querySelector('.masthead')),
          meta: meta ? metaRows(meta) : null, toc: toc ? links.length : null,
          wrapped: links.flatMap((link, i)=>wraps(link, doc) ? [i + 1] : [])};
}

const selectors = ['.masthead','.doc-back','.brandline','.mast-date','h1','.deck',
                   '.report-meta','.report-meta b','.tagrow','.tag','.toc',
                   '.toc-title','.toc-inner','.toc a','.toc a i'];
const properties = ['fontFamily','fontSize','fontWeight','lineHeight','letterSpacing',
                    'margin','padding','borderTopWidth','borderBottomWidth','display',
                    'gap','maxWidth','color','textTransform'];

function compareStyles(reference, page){
  const diffs = [];
  for(const selector of selectors){
    const expected = reference.doc.querySelector(selector);
    const actual = page.doc.querySelector(selector);
    if(!expected || !actual){
      const missing = !expected && !actual ? '模板和目标都缺' : expected ? '目标缺' : '模板缺';
      diffs.push([selector, '元素', missing]);
      continue;
    }
    const a = reference.win.getComputedStyle(expected);
    const b = page.win.getComputedStyle(actual);
    for(const prop of properties){
      if(a[prop] !== b[prop]) diffs.push([selector, prop, `模板=${a[prop]} | 目标=${b[prop]}`]);
    }
  }
  return diffs;
}

for(const w of widths){
  loadFrame(target, w, 900)
    .then(({doc, win})=>result.widths.push(measure(w, doc, win)))
    .catch(error=>result.widths.push({w, error: String(error)}))
    .finally(publish);
}
if(template){
  Promise.all([loadFrame(template, 1440, 2400), loadFrame(target, 1440, 2400)])
    .then(([reference, page])=>{result.styles = compareStyles(reference, page);})
    .catch(error=>{result.styles = [['探针', '测量', String(error)]];})
    .finally(publish);
}
publish();
</script></body></html>
"""


def find_chrome():
    windows_dirs = [Path(value) for name in ("ProgramFiles", "ProgramFiles(x86)", "LocalAppData")
                    if (value := os.environ.get(name))]
    for browser in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"):
        for folder in windows_dirs:
            candidate = folder / browser
            if candidate.is_file():
                return str(candidate)

    for candidate in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                      "/Applications/Chromium.app/Contents/MacOS/Chromium"):
        if Path(candidate).is_file():
            return candidate

    for name in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        if executable := shutil.which(name):
            return executable
    return None


def report(data, target, template):
    print("设定宽度 | sw=页面宽 cw=实际可用宽 ov=溢出 | 说明栏 | 正文目录")
    failures = 0
    exceptions = 0
    results = {}
    for row in data["widths"]:
        width = row["w"]
        if width in results or width not in WIDTHS:
            print(f"FAIL 收到重复或未请求的宽度 {width}px")
            failures += 1
        results[width] = row

    for width in WIDTHS:
        row = results.get(width)
        if row is None or "error" in row:
            print(f"{width:>4}px | FAIL {row['error'] if row else '缺少测量结果'}")
            failures += 1
            continue

        overflow = row["sw"] - row["cw"]
        horizontal = f"sw={row['sw']} cw={row['cw']} ov={overflow}"
        if overflow > 0:
            horizontal += " FAIL"
            if row["worst"]:
                horizontal += f"（最右 {row['right']}px，{row['worst']}）"
            failures += 1
        else:
            horizontal += " OK"

        meta = row["meta"]
        if meta is None:
            meta_result = "FAIL 缺少 .report-meta" if row["standard"] else "不适用"
        else:
            expected = [1, 1, 1, 1, 1] if width <= 680 else [1, 2, 2] if width <= 880 else [1, 4]
            groups = [len(items) for items in meta]
            if groups != expected:
                meta_result = f"FAIL 每行 {groups}，期望 {expected}"
            elif expected == [1, 2, 2] and meta[1] != meta[2]:
                meta_result = f"FAIL 两列起点不齐 {meta[1]} / {meta[2]}"
            else:
                meta_result = f"OK {len(groups)} 行"
        failures += meta_result.startswith("FAIL")

        wrapped = row["wrapped"]
        allowance = TOC_WRAP_ALLOWANCE.get((target.name, width), 0)
        if row["toc"] is None:
            toc_result = "FAIL 缺少 .toc-inner" if row["standard"] else "不适用"
        elif not row["toc"]:
            toc_result = "FAIL 目录没有条目"
        elif not wrapped:
            toc_result = f"OK {row['toc']} 项均单行"
        elif len(wrapped) <= allowance:
            toc_result = f"允许例外，折行 {len(wrapped)} 项（上限 {allowance} 项）"
            exceptions += 1
        else:
            toc_result = f"FAIL 折行 {len(wrapped)} 项（目录第 {', '.join(map(str, wrapped))} 项）"
        failures += toc_result.startswith("FAIL")

        print(f"{width:>4}px | {horizontal} | {meta_result} | {toc_result}")

    if template:
        print(f"\n1440px 计算样式对比（模板 {template}）")
        styles = data["styles"]
        if styles is None:
            print("FAIL 缺少样式对比结果")
            failures += 1
        else:
            style_failures = 0
            for selector, prop, detail in styles:
                if prop == "color":
                    print(f"色系差异 {selector} {prop} — {detail}")
                else:
                    print(f"FAIL {selector} {prop} — {detail}")
                    style_failures += 1
            if not style_failures:
                print("OK 非颜色属性一致")
            failures += style_failures

    if failures:
        print(f"\n结论：未通过（{failures} 项失败，{exceptions} 项允许例外）")
        return 1
    print(f"\n结论：通过（{len(WIDTHS)} 档，{exceptions} 项允许例外）")
    return 0


def run(path, template=None):
    target = Path(path).resolve()
    template = Path(template).resolve() if template else None
    print(f"页面 {target}")
    for page in (target, template):
        if page is not None and not page.is_file():
            print(f"结论：未通过（文件不存在 {page}）")
            return 1

    chrome = find_chrome()
    if not chrome:
        print("结论：未通过（未找到 Chrome、Chromium 或 Edge）")
        return 1

    markup = PROBE_TMPL % {
        "widths": json.dumps(WIDTHS),
        "target": json.dumps(target.as_uri()),
        "template": json.dumps(template.as_uri() if template else None),
    }
    try:
        with tempfile.TemporaryDirectory() as directory:
            probe = Path(directory) / "probe.html"
            probe.write_text(markup, encoding="utf-8")
            command = [chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                       "--allow-file-access-from-files", "--virtual-time-budget=12000",
                       "--dump-dom", probe.as_uri()]
            result = subprocess.run(command, capture_output=True, encoding="utf-8", errors="replace", timeout=180)
    except (OSError, subprocess.TimeoutExpired) as error:
        print(f"结论：未通过（浏览器运行失败 {error}）")
        return 1

    if result.returncode:
        print(f"结论：未通过（浏览器退出码 {result.returncode}）")
        return 1
    match = re.search(r'<pre id="result">(.+?)</pre>', result.stdout, re.S)
    if not match:
        print("结论：未通过（浏览器未返回测量结果）")
        return 1
    try:
        data = json.loads(html.unescape(match.group(1)))
    except json.JSONDecodeError:
        print("结论：未通过（浏览器返回的测量结果无效）")
        return 1
    return report(data, target, template)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="页面版式验收")
    parser.add_argument("target", help="待验收的 HTML 路径")
    parser.add_argument("--template", help="用于比对计算样式的 HTML 模板路径")
    args = parser.parse_args()
    raise SystemExit(run(args.target, args.template))
