#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""量「目录下边界 → section 顶 → sec-head 顶 → h2 盒顶」，验章节间距是否对齐模板"""
import json, os, subprocess, sys, tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

TMPL = r"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>body{margin:0;font:12px monospace;padding:8px;white-space:pre}</style></head>
<body><div id="out">…</div><div id="hosts"></div>
<script>
const FS = %(files)s;
const hosts = document.getElementById('hosts'), out = document.getElementById('out');
const res = [];
function measure(src, tag, done){
  const f = document.createElement('iframe');
  f.width = 1440; f.height = 2400; f.src = src;
  f.onload = () => { try{
    const d = f.contentDocument, w = f.contentWindow;
    const toc = d.querySelector('.toc'), sec = d.querySelector('section'),
          sh = sec.querySelector('.sec-head'), h2 = sec.querySelector('h2');
    const cs = w.getComputedStyle(sec);
    res.push({tag,
      'toc 下边界': +toc.getBoundingClientRect().bottom.toFixed(1),
      'section 顶': +sec.getBoundingClientRect().top.toFixed(1),
      'sec-head 顶': +sh.getBoundingClientRect().top.toFixed(1),
      'h2 盒顶': +h2.getBoundingClientRect().top.toFixed(1),
      '线→h2 盒顶': +(h2.getBoundingClientRect().top - toc.getBoundingClientRect().bottom).toFixed(1),
      'section paddingTop': cs.paddingTop,
      'marginBottom': cs.marginBottom,
    });
  }catch(e){ res.push({tag, err: String(e)}); } done(); };
  hosts.appendChild(f);
}
(function step(i){
  if(i >= FS.length){
    const keys = Object.keys(res[0]).filter(k=>k!=='tag');
    const L = [['文件'.padEnd(30), ...keys.map(k=>k.padStart(13))].join('')];
    res.forEach(r=>{
      L.push([r.tag.padEnd(30), ...keys.map(k=>String(r[k]).padStart(13))].join(''));
    });
    out.textContent = L.join('\n'); return;
  }
  measure(FS[i][0], FS[i][1], ()=>step(i+1));
})(0);
</script></body></html>
"""

def main():
    repo = sys.argv[1]
    files = [["file://" + os.path.join(repo, "analysis", f), f] for f in sys.argv[2:]]
    html = TMPL % {"files": json.dumps(files)}
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, "s.html")
        open(p, "w", encoding="utf-8").write(html)
        r = subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu",
                            "--allow-file-access-from-files", "--virtual-time-budget=12000",
                            "--dump-dom", "file://" + p], capture_output=True, text=True, timeout=180)
    dom = r.stdout
    s = dom.find('<div id="out">'); e = dom.find('</div>', s)
    if s < 0:
        print("无输出"); print(r.stderr[:500]); return
    print(dom[s+20:e].replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').replace('<br>','\n'))

main()
