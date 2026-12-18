# 个人主页（含知识库）

纯静态 HTML 个人站点，无数据库、无构建工具，直接托管 GitHub（配合 GitHub Pages 可在线访问）。

## 站点结构

```
个人主页
├── 跨境行业动态            ← 按月一期，共 16 期
│   └── reports/
└── 知识库                  ← 按分区归档的个人笔记与文档，创作指数只统计这一部分
    ├── 行业分析  analysis/
    └── 系统设计  design/
```

侧边栏三个一级块（自上而下）：`主页` · `跨境行业动态` · `知识库`（下辖缩进的 `行业分析` / `系统设计`），
其中「跨境行业动态」与「知识库」同级；条目右侧显示条目数；无顶栏，内容区直接从页面标题开始。

## 目录结构

```
knowledge-base/
├── index.html          # 个人主页（行业动态板块 + 知识库板块 + 创作指数）
├── README.md
├── UPDATES.md          # 知识库更新台账（精确时间 + 文档 + 摘要，给人看）
├── assets/
│   ├── layout.css      # 目录页设计系统：侧栏骨架、板块标题、卡片、热力图
│   ├── layout.js       # 共享脚本：创作指数热力图渲染（仅首页有 #hm-grid）
│   └── article.css     # 文章内页阅读样式（返回链接 + 正文排版）
├── _template.html      # 新增文章内页时复制这个文件
├── analysis/           # 知识库分区：行业分析
├── design/             # 知识库分区：系统设计（其余分区按需新建）
└── reports/            # 跨境行业动态（按月一期的 html + 列表页 index.html）
```

`UPDATES.md` 是创作指数的完整版台账：热力图只告诉你「哪天几篇」，
台账记的是「哪天几点、哪一篇、讲了什么」，两者必须同步更新。

五个入口页（首页 / analysis / design / reports 目录页 + 文章内页）共用同一套视觉令牌：
白底、`1px #e5e6eb` 描边卡片、圆角 6px、**无阴影**；侧栏 `#f7f8fa` 无边框、
线性图标 15px；正文 13~13.5px，时间戳 11.5px 灰字；主色 `#3370ff` 仅用于
悬停/链接/"最新"标记。标题一律纯文字，不使用 emoji。

## 日常更新流程

1. **新增一篇内容**：复制 `_template.html`，改标题、返回链接和正文，保存到对应分区目录（如 `analysis/xxx.html`）
2. **更新入口**：打开 `index.html`，在对应分区卡片的 `<ul>` 里加一行：
   ```html
   <li>
     <a class="entry" href="analysis/xxx.html" data-title="标题 关键词">
       <span>条目标题</span><span class="date">2026-12-12</span>
     </a>
   </li>
   ```
   （分区卡片若还挂着 `<p class="empty">暂无内容</p>`，首次加内容时删掉它）
   并把该分区卡头 `<span class="count">` 与侧栏该条目的 `<span class="n">` 数字各 +1；
   同时在该分区的目录页（如 `analysis/index.html`）的 `<ul>` 顶部同步加一行、删掉 `.empty`，`.lede` 篇数 +1
3. **记录更新**（两处一起写，缺一不可）：
   - **台账 `UPDATES.md`**：在顶部对应日期下加一行，写明精确时间、分区、文档链接、内容摘要；
     当天已有小节就并进去并把「N 篇」改掉；summary 里若为修订旧文，标明「修订」
   - **创作指数**：在 `index.html` 底部 `window.CREATION_LOG` 数组追加一行：
     ```js
     { date: "2026-12-12", count: 1, note: "条目标题" },
     ```
     首页热力图据此渲染（同一天多条自动合并，count 为当天更新篇数）。
     热力图 5 级色阶：1/2/3/4 篇逐级加深，**≥5 篇为最高级**（`l5`，`layout.js` 里 `Math.min(5, count)`）；
     标题行右上角「不活跃 → 活跃」图例的色块与格子共用同一批 `.l1`~`.l5` 颜色。
   **行业动态不计入创作指数，也不进 UPDATES.md。**
   **修订旧文同样计入当日创作指数**（修订=更新，按 1 篇计，可跨日期修订同一篇，各按各自当天计）；
   **但同一天对同一篇反复改多次，热力图只记 1 次**——重复的多次不改 `CREATION_LOG`，
   只在本文件台账里逐次补「同日 HH:MM 修订：…」，保留修改轨迹。
   **本地更新完成后，须把 `index.html` 与 `UPDATES.md` 的改动一起展示给用户审核**（用户要求，2026-12-17）：
   在回复中同时贴出首页的条目/计数/CREATION_LOG 变化与台账对应小节，便于一眼核对两处是否同步；
   并用 `present_files` 把 `index.html` 与 `UPDATES.md` 作为**文件卡片**一并交付——用户要右键选「打开」或「打开文件夹」，
   只贴正文不够（2026-12-17 补充）
4. **更新月度行业动态**：新一期 html 放入 `reports/`，在 `reports/index.html` 对应年份
   `<ul>` 最上方加一行 `<li>`（"最新"标记挪到新期），并同步首页入口列表与
   `.board-desc` 的期数、侧栏 `<span class="n">16</span>` 的期数
5. **新增一个分区**：新建目录并复制 `analysis/index.html` 改标题、条目与 active 状态；
   在首页「知识库」板块加一张 `<section class="card section-card">`（含 card-head 的 SVG 图标）；
   在侧栏「知识库」下加一行 `.nav-item.child` 链接（带 `<span class="n">` 计数）
6. **提交**：`git add -A && git commit -m "add: xxx" && git push`

## 交互

- 分区标题（卡片头部的文字）可点击进入该分区的目录页
- 月报目录页按年份分组、条目双列排布
- 无搜索功能；条目上的 `data-title` 属性保留，仅作语义标注
- 未做 JS 分区增删/拖拽（纯静态站要改结构请直接改 HTML）

## 发布到 GitHub Pages

仓库 Settings → Pages → Source 选 `main` 分支根目录，即可获得
`https://<用户名>.github.io/<仓库名>/` 的在线地址。

## 约定

- **双端自适应（强制）**：每个页面必须同时适配 PC 浏览器与主流 iPhone。
  - 每页都要有 `<meta name="viewport" content="width=device-width, initial-scale=1.0">`
  - 验收标准只看**页面级横向滚动**：`document.scrollingElement.scrollWidth` 不得超过视口宽；
    容器内可横向滑动（如 `.tablewrap` 里的宽表格）是允许的
  - 须在 320 / 360 / 375 / 390 / 414 / 430 六档宽度无页面级滚动
  - 网格布局一律写 `minmax(0, 1fr)`，不要写裸 `1fr`——后者的最小宽度是 `auto`，窄屏会被内容撑破
  - **不溢出 ≠ 好读**：还要看窄屏下「第一屏是什么、图能不能看清」。两条硬要求：
    1. **`@media` 块必须写在它所覆盖的基础规则之后**。CSS 同优先级后写的胜出，
       媒体查询写在前头会被后面的基础规则顶掉（如 `.side{display:none}` 被 `.side{display:flex}` 覆盖，
       窄屏目录没隐藏，整屏占了 792px，正文被推到 865px 之后）。
    2. **宽图必须有窄屏放大方案**。本站图解原图 1080px 宽，缩到手机 304px 只剩 28%，
       图注字只有 4~5px 无法辨认；灯箱的 `max-width:100%` 在手机上同样放不大。
       做法：窄屏灯箱默认「适配屏宽」显示整图，轻点切到 1:1 原像素并支持手指拖动平移，
       再轻点或点空白返回
  - 窄屏正文内距：`.wrap` 12px + `.content` 18px，16.5px 字号下每行约 17~19 字（320px 下 13 字）
- `data-title` 里写标题 + 若干关键词（当前仅作语义标注，搜索功能已移除）
- 内页统一引入 `../assets/article.css`，顶部一行「← 主页」返回链接，`.meta` 里链回所属分区
- **例外**：从外部导入、自带完整样式与阅读框架的长文档（如 `analysis/payment-industry-questions.html`、
  `analysis/yeepay-analysis.html`、`design/payment-accounting-design.html`）**保留其原本的内联样式和排版**，
  不引 `article.css`，只补一个返回所属分区的入口：正文在原文档内加 `.doc-back`，在 `@media print` 里隐藏
- **导入前先体检**：`grep -c 'data:image'` 看有没有内嵌 base64 图片。体积过大就把图片解码成
  **无损 WebP**（`lossless=True, quality=100`）放到同级 `img/` 目录，`src` 改相对路径、保留 `loading="lazy"`，
  单页 HTML 控制在几十 KB 量级