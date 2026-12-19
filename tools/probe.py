#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
「行业分析」文章版式验收脚本。

用法：
    python3 probe.py <目标.html>
    python3 probe.py <目标.html> --template <模板.html>   # 额外做样式逐项对比

一次跑完：
  1. 16 档宽度页面级横向溢出
  2. 说明栏行数分档
  3. TOC 每项是否折行

依赖：本机 Chrome（macOS 默认路径 /Applications/Google Chrome.app）。
原理：Chrome headless 最小窗口宽 500px，所以全部测量都在一个自建的
      探针页里用 <iframe> 设宽度完成，不依赖 --window-size。
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
]

WIDTHS = [320, 360, 375, 390, 414, 430, 600, 680, 744, 768, 800, 860, 900, 1024, 1280, 1440]

PROBE_TMPL = r"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>body{margin:0;font:12px monospace;padding:8px;white-space:pre}</style></head>
<body><div id="out">…</div><div id="hosts"></div>
<script>
const WIDTHS = %(widths)s;
const TARGET = %(target)s;
const TEMPLATE = %(template)s;
const hosts = document.getElementById('hosts');
const out = document.getElementById('out');
const res = []; let done = 0; const total = WIDTHS.length + (TEMPLATE ? 1 : 0);

function inScroller(el, win){
  let p = el.parentElement;
  while(p){
    const cs = win.getComputedStyle(p);
    if(['auto','scroll','hidden'].includes(cs.overflowX)) return true;
    p = p.parentElement;
  }
  return false;
}

WIDTHS.forEach(w=>{
  const f = document.createElement('iframe');
  f.width = w; f.height = 900; f.src = TARGET;
  f.onload = ()=>{ try{
    const d = f.contentDocument, win = f.contentWindow;
    const de = d.scrollingElement;
    const sw = de.scrollWidth, cw = de.clientWidth;

    // 排除滚动容器后找最右元素
    let worst = null, wr = 0;
    d.querySelectorAll('body *').forEach(el=>{
      const r = el.getBoundingClientRect();
      if(r.right > cw + 1 && r.right > wr && !inScroller(el, win)){
        wr = r.right; worst = el.tagName + '.' + (el.className || '');
      }
    });

    const meta = d.querySelector('.report-meta');
    let rows = 0, lefts = [];
    if(meta){
      const kids = [...meta.children];
      rows = new Set(kids.map(k=>Math.round(k.getBoundingClientRect().top))).size;
      lefts = [...new Set(kids.map(k=>Math.round(k.getBoundingClientRect().left)))].sort((a,b)=>a-b);
    }

    const tocLinks = [...d.querySelectorAll('.toc-inner a')];
    // 折行判定必须数「文本的真实视觉行数」（Range.getClientRects），不能用元素高度：
    // grid 默认 align-items:stretch，只要一行里有 1 条折行，同行其余条目也会被拉到同样高度
    const lineCount = (el)=>{
      let max = 1;
      const wk = d.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      let n;
      while((n = wk.nextNode())){
        if(n.parentElement && n.parentElement.tagName === 'I') continue;   // 序号 i 不算
        if(!n.textContent.trim()) continue;
        const r = d.createRange(); r.selectNodeContents(n);
        const tops = new Set();
        for(const rc of r.getClientRects()) tops.add(Math.round(rc.top));
        max = Math.max(max, tops.size);
      }
      return max;
    };
    const wrapped = tocLinks.filter(a=>lineCount(a) > 1).length;   // 真·折行条数（不是高度>40）

    res.push({w, sw, cw, ov: sw-cw, worst, wr: Math.round(wr),
              rows, lefts, toc: tocLinks.length, wrapped});
  }catch(e){ res.push({w, err: String(e)}); }
    done++; if(done===total) finish(); };
  hosts.appendChild(f);
});

if(TEMPLATE){
  const f2 = document.createElement('iframe');
  f2.width = 1440; f2.height = 2400; f2.src = TEMPLATE;
  f2.onload = ()=>{ try{
    const probe = document.createElement('iframe');
    probe.width = 1440; probe.height = 2400; probe.src = TARGET;
    probe.onload = ()=>{
      try{
        const SELS = ['.masthead','.doc-back','.brandline','.mast-date','h1','.deck',
                      '.report-meta','.report-meta b','.tagrow','.tag','.toc',
                      '.toc-title','.toc-inner','.toc a','.toc a i'];
        const PROPS = ['fontFamily','fontSize','fontWeight','lineHeight','letterSpacing',
                       'margin','padding','borderTopWidth','borderBottomWidth','display',
                       'gap','maxWidth','color','textTransform'];
        const grab = (doc, win)=>{
          const o = {};
          SELS.forEach(s=>{
            const e = doc.querySelector(s);
            if(!e){ o[s] = null; return; }
            const cs = win.getComputedStyle(e); const rec = {};
            PROPS.forEach(p=>rec[p] = cs[p]);
            o[s] = rec;
          });
          return o;
        };
        const A = grab(f2.contentDocument, f2.contentWindow);
        const B = grab(probe.contentDocument, probe.contentWindow);
        const diffs = [];
        SELS.forEach(s=>{
          if(!A[s] || !B[s]){ diffs.push([s, 'MISSING', A[s] ? '目标缺' : '模板缺']); return; }
          PROPS.forEach(p=>{
            if(A[s][p] !== B[s][p]) diffs.push([s, p, `模板=${A[s][p]} | 目标=${B[s][p]}`]);
          });
        });
        window.__STYLE_DIFFS__ = diffs;
      }catch(e){
        window.__STYLE_DIFFS__ = [['ERR', 'grab', String(e)]];
      }
      done++; if(done===total) finish();
    };
    hosts.appendChild(probe);
  }catch(e){
    window.__STYLE_DIFFS__ = [['ERR', 'outer', String(e)]];
    done++; if(done===total) finish();
  } };
  hosts.appendChild(f2);
}

function finish(){
  res.sort((a,b)=>a.w-b.w);
  const lines = [];
  lines.push('=== 1. 横向溢出（16 档）===');
  let fail = 0;
  res.forEach(r=>{
    if(r.err){ lines.push(`  ${String(r.w).padStart(5)} | ERR ${r.err}`); fail++; return; }
    const ok = r.ov <= 0;
    if(!ok) fail++;
    lines.push(`  ${String(r.w).padStart(5)} | sw=${r.sw} cw=${r.cw} ov=${r.ov} ${ok?'OK':'FAIL'}`
      + (ok ? '' : ` | 最右=${r.wr} << ${r.worst}`));
  });
  lines.push('');
  lines.push('=== 2. 说明栏分档 ===');
  res.forEach(r=>{
    if(r.err) return;
    let expect;
    if(r.w >= 900) expect = 2;
    else if(r.w > 680) expect = 3;
    else expect = 5;
    const ok = r.rows === expect;
    lines.push(`  ${String(r.w).padStart(5)} | 行=${r.rows} (期望${expect}) ${ok?'OK':'CHECK'} | 左起点=${JSON.stringify(r.lefts)}`);
  });
  lines.push('');
  lines.push('=== 3. TOC 折行 ===');
  const first = res.find(r=>!r.err);
  if(first) lines.push(`  条目数=${first.toc}  折行项=${first.wrapped} ${first.wrapped===0?'OK':'FAIL'}`);
  res.forEach(r=>{ if(!r.err && r.wrapped>0) lines.push(`    ${r.w}px 折行 ${r.wrapped} 项`); });

  const diffs = window.__STYLE_DIFFS__;
  if(diffs){
    lines.push('');
    lines.push('=== 4. 计算样式对比（模板 vs 目标，1440px）===');
    const colorOnly = diffs.filter(d=>/color/i.test(d[1]));
    const real = diffs.filter(d=>!/color/i.test(d[1]));
    if(real.length===0){
      lines.push(`  OK 无非颜色差异（颜色差异 ${colorOnly.length} 处，属正常色系不同）`);
      colorOnly.forEach(d=>lines.push(`     [色系] ${d[0]} ${d[1]}: ${d[2]}`));
    } else {
      real.forEach(d=>lines.push(`  FAIL ${d[0]} ${d[1]}: ${d[2]}`));
    }
  }
  lines.push('');
  lines.push(`结论：${fail===0 ? '横向溢出全部通过' : fail+' 档溢出，需修复'}`);
  out.textContent = lines.join('\n');
}
</script></body></html>
"""


def find_chrome():
    for p in CHROME_CANDIDATES:
        if os.path.exists(p):
            return p
    return None


def run(path, template=None):
    chrome = find_chrome()
    if not chrome:
        sys.exit('未找到 Chrome，请先安装或改 CHROME_CANDIDATES')

    target_abs = os.path.abspath(path)
    if not os.path.exists(target_abs):
        sys.exit(f'文件不存在：{target_abs}')

    tmpl_abs = os.path.abspath(template) if template else None
    if tmpl_abs and not os.path.exists(tmpl_abs):
        sys.exit(f'模板不存在：{tmpl_abs}')

    html = PROBE_TMPL % {
        'widths': json.dumps(WIDTHS),
        'target': json.dumps('file://' + target_abs),
        'template': json.dumps('file://' + tmpl_abs if tmpl_abs else None),
    }

    with tempfile.TemporaryDirectory() as td:
        probe = os.path.join(td, 'probe.html')
        with open(probe, 'w', encoding='utf-8') as f:
            f.write(html)
        cmd = [chrome, '--headless=new', '--no-sandbox', '--disable-gpu',
               '--allow-file-access-from-files', '--virtual-time-budget=12000',
               '--dump-dom', 'file://' + probe]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)

    dom = r.stdout
    start = dom.find('<div id="out">')
    end = dom.find('</div>', start)
    if start < 0:
        sys.exit('探针未产出结果，检查 Chrome 是否可执行：\n' + r.stderr[:800])
    body = dom[start + len('<div id="out">'):end]
    body = (body.replace('&lt;', '<').replace('&gt;', '>')
                .replace('&amp;', '&').replace('&quot;', '"').replace('<br>', '\n'))
    print(body)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='行业分析文章版式验收')
    ap.add_argument('target', help='待验收的 html 路径')
    ap.add_argument('--template', help='模板 html 路径（给出则额外做样式逐项对比）')
    a = ap.parse_args()
    run(a.target, a.template)
