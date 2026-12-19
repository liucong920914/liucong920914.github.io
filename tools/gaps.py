#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""量刊头各块之间的垂直间距（墨迹到墨迹），对比模板与目标"""
import json, os, subprocess, sys, tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

TMPL = r"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>body{margin:0;font:12px monospace;padding:8px;white-space:pre}</style></head>
<body><div id="out">…</div><div id="hosts"></div>
<script>
const A = %(a)s, B = %(b)s;
const hosts = document.getElementById('hosts'), out = document.getElementById('out');
const res = [];
function measure(src, tag, done){
  const f = document.createElement('iframe');
  f.width = 1440; f.height = 1200; f.src = src;
  f.onload = () => { try{
    const d = f.contentDocument, w = f.contentWindow;
    const g = s => { const e = d.querySelector(s); return e ? e.getBoundingClientRect() : null; };
    const h1 = g('h1'), deck = g('.deck'), rm = g('.report-meta'), tr = g('.tagrow'),
          mh = g('.masthead'), toc = g('.toc'), tt = g('.toc-title'), ti = g('.toc-inner'),
          db = g('.doc-back'), mt = g('.mast-top');
    res.push({tag,
      'doc-back底→mast-top顶': mh ? +(mt.top - db.bottom).toFixed(1) : null,
      'h1顶−mast-top底': +(h1.top - mt.bottom).toFixed(1),
      'deck顶−h1底': +(deck.top - h1.bottom).toFixed(1),
      'report-meta顶−deck底': +(rm.top - deck.bottom).toFixed(1),
      'tagrow顶−report-meta底': +(tr.top - rm.bottom).toFixed(1),
      'masthead底−tagrow底': +(mh.bottom - tr.bottom).toFixed(1),
      'toc顶−masthead底': +(toc.top - mh.bottom).toFixed(1),
      'toc-inner顶−toc-title底': +(ti.top - tt.bottom).toFixed(1),
      'toc底−toc-inner底': +(toc.bottom - ti.bottom).toFixed(1),
      'h1高度': +h1.height.toFixed(1),
      'deck高度': +deck.height.toFixed(1),
      'masthead高度': +mh.height.toFixed(1),
      'toc高度': +toc.height.toFixed(1),
      'wrap宽': +d.querySelector('.wrap').getBoundingClientRect().width.toFixed(1),
    });
  }catch(e){ res.push({tag, err: String(e)}); }
    done(); };
  hosts.appendChild(f);
}
measure(A, '模板', ()=> measure(B, '目标', ()=>{
  const L = [];
  const keys = Object.keys(res[0]).filter(k=>k!=='tag');
  L.push(['指标'.padEnd(22), '模板'.padStart(12), '目标'.padStart(12), '差'.padStart(8)].join(' '));
  keys.forEach(k=>{
    const a = res[0][k], b = res[1][k];
    const d = (typeof a==='number' && typeof b==='number') ? +(b-a).toFixed(1) : '';
    L.push([k.padEnd(22), String(a).padStart(12), String(b).padStart(12), String(d).padStart(8)].join(' '));
  });
  out.textContent = L.join('\n');
}));
</script></body></html>
"""

def main():
    repo, a, b = sys.argv[1], sys.argv[2], sys.argv[3]
    html = TMPL % {"a": json.dumps("file://" + os.path.join(repo, "analysis", a)),
                   "b": json.dumps("file://" + os.path.join(repo, "analysis", b))}
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, "g.html")
        open(p, "w", encoding="utf-8").write(html)
        r = subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu",
                            "--allow-file-access-from-files", "--virtual-time-budget=10000",
                            "--dump-dom", "file://" + p], capture_output=True, text=True, timeout=180)
    dom = r.stdout
    s = dom.find('<div id="out">'); e = dom.find('</div>', s)
    if s < 0:
        print("无输出"); print(r.stderr[:500]); return
    print(dom[s+20:e].replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').replace('<br>','\n'))

main()
