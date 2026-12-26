#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
「系统设计」专区配图 base64 内嵌工具（2026-12-26 起：六篇配图内嵌、仓库不再保留 design/img/）。

背景：2026-12-26 按维护者决定，六篇 205 张配图由外置 design/img/*.webp 改为
data:image/webp;base64,… 内嵌；CONFIG 第五节、6.1 已同步。日常无需运行；
只有「系统设计」篇目有新稿需要落地时才用到 embed / verify。

用法（在仓库根目录执行，Windows / macOS 通用）：
    python tools/embed_design_images.py embed   [--design-dir design] [--dry-run]
    python tools/embed_design_images.py verify  [--design-dir design]
    python tools/embed_design_images.py extract <篇目.html> --out <输出目录> [--prefix fig]

子命令：
    embed    把六篇 HTML 里 src="img/xxx.webp" 的相对路径引用读成字节 → base64 data URI 写回
             （只替换 src 属性值，alt / width / height / loading="lazy" / 灯箱等其它部分一律不动）。
             写回前逐张做 sha256 往返校验（原文件字节 == base64 解码回字节），不等即中止。
             已是 data URI 的篇目自动跳过（幂等）。
    verify   复核六篇：data URI 数量、每张可解码且 WebP 头合法、无 src="img/ 残留、页面体积。
    extract  把某篇的内嵌图按 DOM 出现顺序导出为 <prefix>001.webp…（无原名映射，仅应急看图；
             原始文件名见迁移前的 design/img/ 提交或备份包）。

新稿落地流程（详见 CONFIG 第五节 / 6.1）：新稿仍引用 img/… 时，先在仓库根目录从最后一个
带 design/img/ 的提交取回原图（git archive 14e2a75 design/img | tar -x，不动暂存区），
覆盖 HTML 后运行 embed → verify，确认无误后再删除临时 design/img/（不给 git 留外置目录）。
"""
import argparse
import base64
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MIME = {
    ".webp": "image/webp",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".svg": "image/svg+xml",
}
EXT = {
    "image/webp": ".webp",
    "image/png": ".png",
    "image/jpeg": ".jpg",
    "image/gif": ".gif",
    "image/svg+xml": ".svg",
}

IMG_SRC_RE = re.compile(r'src="img/([^"]+)"')
DATA_RE = re.compile(r'src="data:(image/[a-z0-9.+-]+);base64,([A-Za-z0-9+/=]+)"')
IMG_TAG_RE = re.compile(r"<img\b", re.I)


def pages(design_dir):
    """六篇正文（不含目录页 index.html）。"""
    return [p for p in sorted(design_dir.glob("*.html")) if p.name != "index.html"]


def valid_image(mime, raw):
    if mime == "image/webp":
        return len(raw) >= 12 and raw[:4] == b"RIFF" and raw[8:12] == b"WEBP"
    if mime == "image/png":
        return raw[:8] == b"\x89PNG\r\n\x1a\n"
    if mime == "image/jpeg":
        return raw[:2] == b"\xff\xd8"
    if mime == "image/gif":
        return raw[:6] in (b"GIF87a", b"GIF89a")
    if mime == "image/svg+xml":
        return b"<svg" in raw[:400]
    return False


def embed(design_dir, dry_run=False):
    cache = {}
    tot_n = tot_before = tot_after = 0
    for p in pages(design_dir):
        text = p.read_text(encoding="utf-8")
        refs = IMG_SRC_RE.findall(text)
        if not refs:
            have = len(DATA_RE.findall(text))
            print(f"{p.name}: 无需处理（data URI {have} 张）")
            continue

        def repl(m):
            rel = m.group(1)
            fp = design_dir / "img" / rel
            if not fp.is_file():
                raise SystemExit(f"缺少图片文件：{fp}")
            ext = fp.suffix.lower()
            if ext not in MIME:
                raise SystemExit(f"未知图片类型：{rel}")
            if rel not in cache:
                raw = fp.read_bytes()
                b64 = base64.b64encode(raw).decode("ascii")
                back = base64.b64decode(b64)
                if hashlib.sha256(back).hexdigest() != hashlib.sha256(raw).hexdigest():
                    raise SystemExit(f"往返校验失败：{rel}")
                cache[rel] = f"data:{MIME[ext]};base64,{b64}"
            return 'src="' + cache[rel] + '"'

        new_text = IMG_SRC_RE.sub(repl, text)
        left = IMG_SRC_RE.findall(new_text)
        if left:
            raise SystemExit(f"{p.name}: 仍有 {len(left)} 处 img/ 引用未替换")
        before = p.stat().st_size
        after = len(new_text.encode("utf-8"))
        if not dry_run:
            p.write_text(new_text, encoding="utf-8", newline="\n")
        print(f"{p.name}: 内嵌 {len(refs)} 张 | {before:,} B -> {after:,} B"
              + ("  [dry-run 未写盘]" if dry_run else ""))
        tot_n += len(refs)
        tot_before += before
        tot_after += after
    print(f"合计：{tot_n} 张 | {tot_before:,} B -> {tot_after:,} B"
          + ("  [dry-run]" if dry_run else ""))
    if not dry_run and tot_n:
        verify(design_dir)


def verify(design_dir):
    fail = 0
    for p in pages(design_dir):
        text = p.read_text(encoding="utf-8")
        left = len(IMG_SRC_RE.findall(text))
        items = DATA_RE.findall(text)
        bad = 0
        decoded = 0
        for mime, b64 in items:
            try:
                raw = base64.b64decode(b64, validate=True)
            except Exception:
                bad += 1
                continue
            if not valid_image(mime, raw):
                bad += 1
                continue
            decoded += len(raw)
        tags = len(IMG_TAG_RE.findall(text))
        status = "OK" if (left == 0 and bad == 0 and items) else "FAIL"
        if status != "OK":
            fail += 1
        print(f"{p.name}: data URI {len(items)} | 解码 {decoded:,} B | 残留 img/ {left} | 非法 {bad} | "
              f"<img> {tags} | 页面 {p.stat().st_size:,} B  {status}")
    if fail:
        raise SystemExit(f"verify 未通过：{fail} 篇")
    print("verify 全部通过")


def extract(html_path, out_dir, prefix="fig"):
    html_path = Path(html_path)
    text = html_path.read_text(encoding="utf-8")
    items = DATA_RE.findall(text)
    if not items:
        raise SystemExit(f"未找到内嵌图：{html_path}")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for i, (mime, b64) in enumerate(items, 1):
        raw = base64.b64decode(b64, validate=True)
        if not valid_image(mime, raw):
            raise SystemExit(f"第 {i} 张图数据非法（{mime}）")
        dst = out / f"{prefix}{i:03d}{EXT.get(mime, '.bin')}"
        dst.write_bytes(raw)
    print(f"已导出 {len(items)} 张 -> {out}（按出现顺序编号，原始文件名见迁移前的 design/img/）")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="「系统设计」配图 base64 内嵌工具")
    sub = ap.add_subparsers(dest="cmd", required=True)

    e = sub.add_parser("embed", help="把 src=\"img/...\" 内嵌为 data URI 并写回")
    e.add_argument("--design-dir", default=str(ROOT / "design"))
    e.add_argument("--dry-run", action="store_true")

    v = sub.add_parser("verify", help="复核 data URI 合法性 / 残留 / 体积")
    v.add_argument("--design-dir", default=str(ROOT / "design"))

    x = sub.add_parser("extract", help="导出某篇的内嵌图（按出现顺序）")
    x.add_argument("html")
    x.add_argument("--out", required=True)
    x.add_argument("--prefix", default="fig")

    a = ap.parse_args()
    if a.cmd == "embed":
        embed(Path(a.design_dir), dry_run=a.dry_run)
    elif a.cmd == "verify":
        verify(Path(a.design_dir))
    elif a.cmd == "extract":
        extract(a.html, a.out, a.prefix)


if __name__ == "__main__":
    main()
