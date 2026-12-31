# CONFIG.md — 站点维护配置与规范

本文件面向**站点维护者与协作 Agent**，收纳从 `README.md` 移出的实现细节、站点约定，以及「行业分析」分区 HTML 报告的完整写作规范。

- `README.md`：面向人类访客的干净介绍（初衷 / 内容 / 使用方式），不放配置细节。
- `CONFIG.md`：本文件，维护手册。**后续新增的标准、踩坑、约定，请补到本文件对应章节**。
- `UPDATES.md`：知识库更新台账（见第九节 9.8「记账」）。

## 目录 · 按章节取用

> 本文件是**单文件维护手册**，全部内容都在 `CONFIG.md` 内，可按章节取用、不必通读。目录按「什么时候读」标注用途，点章节名直达对应位置。**规则正文**（一～九章）是必须遵守的约定；**附录**（A～D）是查阅型内容，用到时再查；章内小节见该章下的 `###` 标题。

**规则正文**

| 章节 | 包含小节 | 什么时候读 |
|---|---|---|
| [一、站点结构与目录](#ch1) | — | 新增或调整分区、目录树、文件命名时 |
| [二、视觉与设计系统](#ch2) | — | 改动字体、颜色、间距等视觉令牌时 |
| [三、双端自适应与版式硬约束](#ch3) | — | 改响应式、验收横向溢出时 |
| [四、交互约定](#ch4) | — | 改导航、锚点、折叠等交互时 |
| [五、外部文档导入与依赖约束](#ch5) | — | 从外部导入文档、处理外部依赖时 |
| [六、日常更新流程与发布](#ch6) | 6.1～6.7 | 新增文章、更新入口、记账、提交与发布时 |
| [七、报告写作通用约定](#ch7) | — | 写任何报告前的通用写作要求 |
| [八、「系统设计」专区规范](#ch8) | 8.1～8.9 | 写 / 改「系统设计」专区文章时 |
| [九、「行业分析」专区规范](#ch9) | 9.1～9.8 | 写 / 改「行业分析」专区文章时 |

**附录（查阅型）**

| 附录 | 什么时候读 |
|---|---|
| [附录 A 完整 CSS 参考](#appA) | 要整段复制刊头 / 目录 / 正文标准组件 CSS 时 |
| [附录 B 验收细则](#appB) | 验收刊头 / 目录 / 正文组件改完是否达标时（一～十一） |
| [附录 C 本机验收脚本](#appC) | 要用脚本跑 16 档 / 间距 / 章节间距，或做「系统设计」配图内嵌 / 复核时 |
| [附录 D 变更记录](#appD) | 追溯某条约定何时、为何加入时 |

---

**第一区 · 站点基础（一～五章）**

<a id="ch1"></a>

## 一、站点结构与目录

```
个人主页
├── 跨境行业动态            ← 按月一期，共 16 期
│   └── reports/
└── 知识库                  ← 按分区归档的个人笔记与文档，创作指数只统计这一部分
    │  （门户页 knowledge/index.html：创作指数 + 四分区卡）
    ├── 行业分析  analysis/
    ├── 前瞻推演  foresight/   ← 2026-12-20 新建，2026-12-25 首篇入库
    ├── 系统设计  design/
    └── 项目复盘  review/
```

侧边栏三个一级块（自上而下）：`主页` · `跨境行业动态` · `知识库`（可点击进入知识库门户页，下辖缩进的 `行业分析` / `前瞻推演` / `系统设计` / `项目复盘`，每个子项前也有小图标），
其中「跨境行业动态」与「知识库」同级；条目右侧显示条目数（「知识库」显示四分区合计）；无顶栏，内容区直接从页面标题开始。

```
liucong920914.github.io/
├── index.html          # 个人主页（行业动态板块 + 知识库板块 + 创作指数）
├── README.md           # 面向访客的项目介绍（不含配置细节）
├── CONFIG.md           # 本文件：维护配置与规范
├── UPDATES.md          # 知识库更新台账（精确时间 + 文档 + 摘要，给人看）
├── assets/
│   ├── layout.css      # 目录页设计系统：侧栏骨架、板块标题、卡片、热力图
│   ├── layout.js       # 共享脚本：创作指数热力图渲染（页面有 #hm-grid 时渲染）
│   ├── creation-log.js # 创作指数数据 window.CREATION_LOG（首页与知识库门户页共用）
│   └── article.css     # 文章内页阅读样式（返回链接 + 正文排版）
├── _template.html      # 新增文章内页时复制这个文件
├── analysis/           # 知识库分区：行业分析
├── foresight/          # 知识库分区：前瞻推演
├── design/             # 知识库分区：系统设计（六篇配图 base64 内嵌，无 img/ 子目录，见第五节）
├── knowledge/          # 知识库门户页（热力图 + 四分区卡）
├── review/             # 知识库分区：项目复盘（其余分区按需新建）
├── reports/            # 跨境行业动态（按月一期的 html + 列表页 index.html）
└── tools/              # 验收与维护脚本（probe.py / gaps.py / secgap.py / embed_design_images.py，见附录 C）
```

- `_work/` 是本地调试/截图临时目录（已在 `.gitignore`，不进仓库）；探针脚本与截图都放这里，任务收尾可清理。
- `UPDATES.md` 是创作指数的完整版台账：热力图只告诉你「哪天几篇」，台账记的是「哪天几点、哪一篇、讲了什么」，两者必须同步更新。
- **文档分工**：`README.md` 只给访客看，不写配置细节；结构/样式/流程/规范一律写本文件；内容更新同步写 `UPDATES.md` + `assets/creation-log.js`。

<a id="ch2"></a>

## 二、视觉与设计系统

入口页（首页 / knowledge 门户页 / analysis / foresight / design / review / reports 目录页 + 文章内页）共用同一套视觉令牌：
白底、`1px #e5e6eb` 描边卡片、圆角 6px、**无阴影**；侧栏 `#f7f8fa` 无边框、
线性图标 15px（侧栏图标统一蓝色 `#4a7dff`，2026-12-20 起）；正文 13~13.5px，时间戳 11.5px 灰字；主色 `#3370ff` 用于
悬停/链接/"最新"标记与侧栏图标的选中态。标题一律纯文字，不使用 emoji。

首页知识库卡片网格 `.grid` 固定两列（`repeat(2, minmax(0,1fr))`），`≤945px` 收成单列；
四张卡按 DOM 顺序「行业分析 → 前瞻推演 → 系统设计 → 项目复盘」排成两行两列
（第一行：行业分析、前瞻推演；第二行：系统设计、项目复盘）。

**侧栏图标分两级，但同一图形语言**（规格：`viewBox 0 0 24 24`、圆头圆角、`currentColor`、`stroke-width 1.7~1.8`；颜色由 CSS 统一给 `#4a7dff`，悬停/选中态变 `#3370ff`）：

| 层级 | 条目 | 图形 | 语义 |
|---|---|---|---|
| 一级 | 主页 | 工作台（桌面 + 支架 + 屏幕） | 研究与写作的桌面 |
| 一级 | 跨境行业动态 | 简报页（方形版面 + 缩略块 + 文字行） | 按月一期的情报简报 |
| 一级 | 知识库 | 书架竖排（两本立书 + 一本斜靠） | 资料归档成书 |
| 分区子项 | 行业分析 | 坐标轴 + 折线 | 数据与趋势研究（同卡头 `.ico`） |
| 分区子项 | 前瞻推演 | 棋盘 + 实心/空心两枚棋子（棋局落子） | 在格局里推演下一步（同卡头 `.ico`） |
| 分区子项 | 系统设计 | 三层叠片 | 分层架构（同卡头 `.ico`） |
| 分区子项 | 项目复盘 | 环形箭头 + 时钟指针 | 回看与复盘（同卡头 `.ico`） |

- **一级图标在 7 个带侧栏页面各写一份**（`index.html` 与 `knowledge/`、`analysis/`、`foresight/`、`design/`、`review/`、`reports/` 六个 `index.html`），换图标必须 7 页同步替换（每页 `.side-nav` 里 3 个 `.nav-item.top` 的 `<svg>`，共 21 处），不能只改首页。
- **分区子项图标同样在 7 页各写一份**（`<a class="nav-item child">` 内、文字前，14px / `stroke-width 1.8`，共 4×7=28 处），图形与对应分区卡头 `.ico` 一致；`.nav-item.child` 用 `padding-left:22px; gap:7px`，标签相对一级标签再缩进 12px。
- 分区卡片头部的 `.ico`（15px、`stroke-width 1.8`、蓝色 `#4a7dff`）与侧栏分区图标是同一图形；一级导航图标（15px、`stroke-width 1.7`）是另一组语义，别混。

<a id="ch3"></a>

## 三、双端自适应与版式硬约束

- **双端自适应（强制）**：每个页面必须同时适配 PC 浏览器与主流 iPhone。
  - 每页都要有 `<meta name="viewport" content="width=device-width, initial-scale=1.0">`
  - 验收标准只看**页面级横向滚动**：`document.scrollingElement.scrollWidth` 不得超过视口宽；
    容器内可横向滑动（如 `.tablewrap` 里的宽表格）是允许的
  - 须在 **16 档宽度**无页面级滚动：320 / 360 / 375 / 390 / 414 / 430 / 600 / 680 / 744 / 768 / 800 / 860 / 900 / 1024 / 1280 / 1440
  - 网格弹性列用 `minmax(0, 1fr)` 兜住窄屏宽度。新建页面时按此写法，旧页面在修改相关布局时逐篇对齐。
  - **`@media` 块必须写在它所覆盖的基础规则之后**。CSS 同优先级后写的胜出，媒体查询写在前头会被后面的基础规则顶掉（例：`.side{display:none}` 被后面的 `.side{display:flex}` 覆盖，窄屏目录没隐藏，整屏占了 792px，正文被推到 865px 之后）
- **不溢出 ≠ 好读**：还要看窄屏下「第一屏是什么、图能不能看清」。
  - **宽图必须有窄屏放大方案**：本站图解原图 1080px 宽，缩到手机 304px 只剩 28%，图注字只有 4~5px 无法辨认；灯箱的 `max-width:100%` 在手机上同样放不大。做法：窄屏灯箱默认「适配屏宽」显示整图，轻点切到 1:1 原像素并支持手指拖动平移，再轻点或点空白返回。
  - 窄屏正文内距：`.wrap` 12px + `.content` 18px，16.5px 字号下每行约 17~19 字（320px 下 13 字）。
- `data-title` 里写标题 + 若干关键词（当前仅作语义标注，搜索功能已移除）。
- 内页统一引入 `../assets/article.css`，顶部一行「← 主页」返回链接，`.meta` 里链回所属分区。

<a id="ch4"></a>

## 四、交互约定

- 分区标题（卡片头部的文字）可点击进入该分区的目录页
- 月报目录页按年份分组、条目双列排布
- 无搜索功能；条目上的 `data-title` 属性保留，仅作语义标注
- 手机端（≤880px）顶部栏只显示 `主页 / 跨境行业动态 / 知识库` 三个入口（`@media (max-width:880px)` 里的 `.nav-item.child{display:none}`），知识库的分区链接收进门户页；分区页（子项 active）时用 `body:has(.nav-item.child.active) .side-nav .nav-item.top[href*="knowledge"]` 把高亮让给一级「知识库」。桌面侧栏仍显示分区子链接
- 知识库门户页 `knowledge/index.html` 只含三段：页头（`h1 知识库` + `.lede`「N 个分区 · M 篇」）→ 创作指数热力图（与首页同款 `.heat-card`）→ 四张分区卡（每卡最多列该分区最近 5 条，底部 `.card-more`「查看全部 N 篇 →」链到分区目录页；空分区放 `.empty` + 「查看专区 →」）；**不放「最近更新」板块**（2026-12-19 按用户要求去掉，`layout.css` 的 `.cat` 徽标样式已随之删除）
- 首页 `index.html` 的知识库分区卡与门户页同一套卡片规则（2026-12-21 起）：每卡**最多列最近 5 条**（超出不放正文，走底部 `.card-more`「查看全部 N 篇 →」进分区目录页；空分区同样是 `.empty` + 「查看专区 →」），卡头 `.count` 仍显示该分区总篇数
- 页内目录条（顶栏文本条 / 胶囊条）滚动居中一律用 `getBoundingClientRect()` 算条目在可视区里的位置；**不要用 `offsetLeft`**——sticky 容器是 offsetParent，算出来的居中会偏约 20px
- `.nav-parent` 规则仍留在 `layout.css`，但当前已无页面使用（侧栏「知识库」分组标题已升级为可点的一级条目 `.nav-item.top`）
- 「系统设计」六篇窄屏（≤1080px）目录用正文上方 `<details>` 折叠块、桌面侧栏滚动展开二级；完整规则（顶栏不放目录按钮、收起后双 rAF 定位、spy 两处同步、打印隐藏）见 8.3 / 8.4
- 未做 JS 分区增删/拖拽（纯静态站要改结构请直接改 HTML）

<a id="ch5"></a>

## 五、外部文档导入与依赖约束

- **例外**：从外部导入、自带完整样式与阅读框架的长文档（如 `analysis/payment-industry-questions.html`、`analysis/yeepay-analysis.html`、`design/payment-accounting-design.html`、`design/payment-routing-design.html`）**保留其原本的内联样式和排版**，不引 `article.css`，只补一个返回所属分区的入口：正文在原文档内加 `.doc-back`，在 `@media print` 里隐藏。
- **配图一律 base64 内嵌，仓库不保留 `design/img/`（2026-12-26 起，替代原「解码成无损 WebP 外置到同级 `img/`」规则）**：
  - 「系统设计」六篇的 205 张配图全部以 `data:image/webp;base64,…` 直接写在 `<img src="…">` 里（data URI 字符集只有 `A–Z a–z 0–9 + / =`，放双引号属性内无需转义）；`alt`、`width`/`height`、`loading="lazy"`、灯箱脚本照旧保留。**仓库不再有 `design/img/` 目录**，单页 HTML 自包含，与 8.7 SOURCE 卡片「图片已内嵌，无需联网即可打开」的文案一致。其他专区正文无位图（`<img>` 0 个），不涉及本规则；新导入文档若原图是 PNG/JPEG 且体积偏大，可先转 WebP（PNG 源无损、JPEG 源质量 92，与六篇入库时做法一致）再内嵌，仍然不外置 `img/`。
  - **体积口径**（2026-12-26 实测）：六篇合计 418,909 B → 10,835,224 B（约 10.33 MiB；其中 WebP 原图 7,816,094 B，base64 增量约 33%），gzip 后合计 8,078,962 B（7.70 MiB，内嵌前约 136 KB）；GitHub Pages 对 HTML 默认压缩，单文件最大 3.67 MB，远低于单文件 100 MB / 站点 1 GB 上限。`loading="lazy"` 对 data URI 无省流量作用，保留无害；灯箱、打印与 16 档宽度均不受影响。
  - **新稿落地**（维护者新稿仍用 `src="img/xxx.webp"` 时）：① 在仓库根目录取回原图 `git archive 25f8b70 design/img | tar -x`（`25f8b70` 是内嵌提交 `a9fb19d` 的直接父提交，保留全部原图。取图不动暂存区，也可直接解压维护者的 zip 备份）→ ② 用新稿覆盖对应 HTML 并保留 8.1～8.9 的适配 → ③ `python tools/embed_design_images.py embed`（内嵌并自动 verify）→ ④ `python tools/embed_design_images.py verify` 复核 → ⑤ 删除临时 `design/img/`（不进提交），再按 6.1 / 6.3 验收记账。
  - **工具** `tools/embed_design_images.py`（纯 Python 标准库）：`embed` 只替换 `src` 属性值、逐张 sha256 往返校验、已内嵌篇目自动跳过（幂等）；`verify` 复核 data URI 数量、每张可解码且 WebP 头合法、无 `src="img/` 残留；`extract <篇.html> --out <dir>` 按 DOM 顺序导出内嵌图应急查看（无原名映射，原名见提交或备份包）。详见附录 C。
- **禁止外部字体 CDN 依赖**：不引用任何外部 `<link>` 字体（2026-12-18 已移除四篇行业分析里的 `miaoda.feishu.cn` Noto CDN），一律用系统回退栈：
  ```css
  --serif:"Noto Serif SC","Songti SC","Source Han Serif SC","Noto Serif CJK SC",STSong,SimSun,serif;
  --sans:"Noto Sans SC","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
  ```
- 归属站点后如需加「常驻顶栏」：行业分析篇按 9.6、系统设计篇按 8.1（侧栏 sticky 与锚点偏移让位见 8.1 第 4 条）。
- **顶栏目录形态与导入原则，别互相套用**：
  - 「行业分析」篇统一为**品牌 + 文本目录条**的 Topbar TOC；品牌文案（KCBE 金城银行专属、其余「企业英文名 / 公司分析报告」）、章节条 ≤5 字与 `revealChip` 自动居中规则见 9.6。
  - `review/intermediate-account-review.html`（项目复盘）保留原稿自带的**胶囊式**顶栏（白底圆角胶囊条 + 蓝色渐变高亮），不改造为 Topbar TOC；只补手机端适配（`@media (max-width:640px)` 收紧胶囊条与字号、nav 高约 61px、章节条 ≤5 字、`.sec{scroll-margin-top:80px}`）与 `revealChip` 滑动逻辑。（项目复盘专区暂无独立章节，其顶栏规则暂寄于此。）
  - 导入的自带顶栏/框架的长文档：**保留原设计**，不要因为「统一」把它改成别篇的样子；其中「系统设计」专区的顶栏另按第八节 8.1「顶栏规范」适配。

---

**第二区 · 内容维护（六～七章）**

<a id="ch6"></a>

## 六、日常更新流程与发布

### 6.1 新增一篇内容

复制 `_template.html`，改标题、返回链接和正文，保存到对应分区目录（如 `analysis/xxx.html`）。

**「系统设计」篇目新稿落地（2026-12-26 起配图内嵌）**：新稿若仍引用 `src="img/xxx.webp"`，按第五节「新稿落地」五步走——`git archive 25f8b70 design/img | tar -x` 取回原图 → 覆盖 HTML → `python tools/embed_design_images.py embed` → `verify` → 删临时 `design/img/`（不进提交）；再按 6.2 同步入口（标题 / 篇数有变时）、6.3 记账，并跑 `tools/probe.py` 确认 16 档横向溢出为 0。

### 6.2 更新入口

打开 `index.html`，在对应分区卡片的 `<ul>` 里加一行：

```html
<li>
  <a class="entry" href="analysis/xxx.html" data-title="标题 关键词">
    <span>条目标题</span><span class="date">2026-12-12</span>
  </a>
</li>
```

（分区卡片若还挂着 `<p class="empty">暂无内容</p>`，首次加内容时删掉它）
并把该分区卡头 `<span class="count">` 与侧栏该条目的 `<span class="n">` 数字各 +1；
同时在该分区的目录页（如 `analysis/index.html`）的 `<ul>` 顶部同步加一行、删掉 `.empty`，`.lede` 篇数 +1。
还要同步知识库门户页 `knowledge/index.html`：对应分区卡的 `<ul>` 顶部加一行（最多列 5 条，超出用「查看全部 N 篇 →」）、卡头 `.count` 与「查看全部 N 篇 →」的数字 +1、以及全部页面的侧栏知识库总数与分区计数 +1。首页分区卡同样最多列 5 条（与门户页一致）。

### 6.3 记录更新（两处一起写，缺一不可）

- **台账 `UPDATES.md`**：在顶部对应日期下加一条记录——标题行 `### 时间 · 分区 · 新增/修订 · 文档链接`，下方摘要分段写清改动与校验；
  当天已有小节就并进去并把「N 篇（…）」改掉；旧文修订的类型写「修订」。
- **创作指数**：在 `assets/creation-log.js` 的 `window.CREATION_LOG` 数组追加一行：
  ```js
  { date: "2026-12-12", count: 1, note: "条目标题" },
  ```
  首页与知识库门户页的热力图据此渲染（同一天多条自动合并，count 为当天更新篇数）。
  热力图 5 级色阶：1/2/3/4 篇逐级加深，**≥5 篇为最高级**（`l5`，`layout.js` 里 `Math.min(5, count)`）；
  标题行右上角「不活跃 → 活跃」图例的色块与格子共用同一批 `.l1`~`.l5` 颜色。
- **行业动态不计入创作指数，也不进 UPDATES.md。**
- **修订旧文同样计入当日创作指数**（修订=更新，按 1 篇计，可跨日期修订同一篇，各按各自当天计）；
  **但同一天对同一篇反复改多次，热力图只记 1 次**——重复的多次不改 `CREATION_LOG`，
  只在本文件台账里逐次补「同日 HH:MM 修订：…」，保留修改轨迹。
- **技术维护不计创作指数（2026-12-26 起）**：不改内容的纯技术维护（如专区配图 base64 内嵌、批量资源迁移）不进热力图——`assets/creation-log.js` 不动，UPDATES 当日标题的「N 篇（…）」与「计入创作指数 N 篇」口径也不变，只在当日小节内（`**当日小结**` 之前）加一条标明「技术维护」的记录：时间 · 范围 · 改了什么 · 校验与备份；规范沉淀仍写 `CONFIG.md` 附录 D。首例：2026-12-26「系统设计」六篇 205 张配图 base64 内嵌并删除 `design/img/`。
- **审核交付（用户偏好）**：本地更新完成后，须把 `index.html` 与 `UPDATES.md` 的改动一起展示给用户审核——在回复中同时贴出首页的条目/计数/CREATION_LOG 变化与台账对应小节；用户要求审核文件时，用 `present_files` 把 `index.html` 与 `UPDATES.md` 作为**文件卡片**一并交付（用户要右键选「打开」或「打开文件夹」，只贴正文不够）。

### 6.4 更新月度行业动态

新一期 html 放入 `reports/`，在 `reports/index.html` 对应年份
`<ul>` 最上方加一行 `<li>`（"最新"标记挪到新期），并同步首页入口列表与
`.board-desc` 的期数、侧栏 `<span class="n">16</span>` 的期数。

### 6.5 新增一个分区

新建目录并复制 `analysis/index.html` 改标题、条目与 active 状态；
在首页「知识库」板块加一张 `<section class="card section-card">`（含 card-head 的 SVG 图标）；
在知识库门户页 `knowledge/index.html` 的 `.grid` 加一张分区卡（含「查看全部 N 篇 →」）；
在侧栏「知识库」下加一行 `.nav-item.child` 链接（含分区小图标 `<svg>` 与 `<span class="n">` 计数，位置按专区顺序插在「行业分析」之后或末尾），并把一级「知识库」的计数与门户页 `.lede` 的分区数、篇数更新；
同时在其余带侧栏的页面（`analysis/`、`design/`、`knowledge/`、`reports/` 等目录页）补上该分区的侧栏链接。

### 6.6 本地审核与 Git 提交

1. **本地审核**。完成修改和验收后按 6.3 交付审核。用户要求先看本地时，改动留在工作树。
2. **本地 Git 提交**。收到明确的提交指令后，先用 `git status --short` 核对改动范围。用 `git add -- <本次文件路径>` 按文件暂存，再检查 `git diff --cached`，确认没有其他任务的改动或 `_work/`、`*.bak` 等临时文件，最后执行 `git commit`。

提交信息使用语义前缀，例如 `feat(...)`、`style(...)`、`fix(...)`、`docs(...)`。一次改动混有多个语义时，按意图拆分提交。探针脚本、截图、旧稿副本等临时文件放本地任务目录。

### 6.7 推送与 GitHub Pages 发布

**GitHub 推送**。收到明确的推送指令后，确认本地 `main` 的待推送提交，再执行 `git push origin main`。用 `git ls-remote origin refs/heads/main` 核对远端提交。Pages 部署完成后单独核对在线页面。

本仓库是账号主页仓库 `liucong920914.github.io`。GitHub Pages 在 Settings → Pages 中选择从分支部署，使用 `main` 分支的根目录（`/`）。访问地址为 `https://liucong920914.github.io/`。

<a id="ch7"></a>

## 七、报告写作通用约定

- 独立报告/文章内**不出现版本标识**（刊头、页脚、标题等页面可见位置不写 `v1.1`、"修订说明"等）；版本只体现在文件名（如 `xxx_v1.1.html`）与工作记录里。
- 借鉴参考报告的体例时只借鉴结构与视觉，成稿中**不出现对参考对象的比较或对照表述**。
- 对外文章统一不写版本号；文件名带版本号用于内部回溯。
- **表格单元格垂直居中（知识库通用，2026-12-22 起）**：知识库所有页面的 `<table>` 一律 `th, td { vertical-align: middle }`，不用 `top`——多行文字格与短词格混排时，顶部对齐会让短词悬在行顶、行列看起来歪斜。不是 `<table>` 的"表格化"并排字段（如风险矩阵卡片左侧的标题与等级两列）同样垂直居中（`align-items: center`），其中的长描述列可单独 `align-self: start` 保持顶对齐。行业分析同样适用（见第九节 9.1「四条硬规则」第 4 条）。
- **表格列宽按内容与美观酌情调整（2026-12-22 起）**：列宽没有硬性标准，也不写死百分比；逐表按内容长度与留白微调，避免——相邻列贴得太挤（数值列右对齐后紧接文字说明列尤其明显）、最右列太靠边、某列过窄导致换行过多、左边大片留空而右侧拥挤（列宽 `%` 只是提示，实际由内容分配）。调整时兼顾 1440 桌面与 390 手机（窄屏 `.tbl-wrap` 横向滑动规则不变）；如日常维护发现某张表列宽不理想，由维护者单独指出后再逐表改。**两行表头对齐（2026-12-28 起）**：表头括号说明需换行时用 `<br>` 拆到第二行，若希望两行文字彼此居中但整块贴格子左侧（避免整块悬在格子中央），把表头文字包进 `<span class="hd">` 并配 `th .hd{display:inline-block;text-align:center}`，`th` 本身保持 `text-align:left`——块内居中、块整体左对齐；能改写成单行短语的表头优先改文案不换行（如「机构净得（扣通道成本后，估）」→「机构扣通道成本后净得」）。块内对齐方式按语义选择：两行为「名称 + 括号补充」时用块内居中；两行为「类别短词 + 举例列举」时块内改左对齐（如 `th:nth-child(n+3) .hd{text-align:left}`），让短词与下行左缘对齐、不悬空；举例列举独立成行时可不带括号。
- **正文引号统一使用中文弯引号（2026-12-28 起）**：报告与文章正文统一使用中文弯引号 `“”`（嵌套引号用 `‘’`），不使用直角引号 `「」` 或英文直引号 `"`（HTML 标签属性、CSS/JS 代码与纯文本 URL 除外）。
- **旧文修订保留初稿日期（2026-12-30 起）**：修订已入库的报告/文章时，刊头、页脚与入口页默认保留初稿日期，不随修订改写页面日期；历次迭代的时间与改动摘要统一记入 `UPDATES.md`（及相应 `assets/creation-log.js`），避免页面日期与入口页脱节或引发正文时点倒挂。

---

**第三区 · 专区规范（八～九章）**

<a id="ch8"></a>

## 八、「系统设计」专区规范

### 8.1 顶栏规范（六篇通用，新增文章按此适配）

「系统设计」分区每篇都是自带完整框架的长文，入库时**保留原独立设计**，只在顶栏套用以下同一套规则（`design/recon-system.html`、`design/payment-accounting-design.html`、`design/payment-routing-design.html`、`design/accounting-system-detail.html`、`design/accounting-core-design.html`、`design/bank-core-design.html` 六篇均已如此）：

1. **结构**：`sticky` 顶栏（`top:0`，高 `56px`、含底边总高 57px，底部 1px 边线 + 毛玻璃底），内部左起只有两块：返回入口 `<a class="back" href="index.html">← 系统设计</a>` + 标题（对账 / 账务入门 / 账务核心 / 银行核心篇用 `.topbar-title` 内含 `<span>`；路由 / 详解账务篇用 `.brand` 内含 `<b>`；样式 `flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis`）。**顶栏不放目录按钮**（目录见 8.3 折叠块约定），也不放圆点/品牌装饰符号（如 `.dot`，2026-12-20 已从路由篇删掉）。
2. **标题默认不显示、滚过刊头后淡入**：页面顶部已有 `h1`，顶栏标题在页面顶部属于重复信息，默认 `opacity:0`；页面滚动越过刊头/文章标题后淡入。两种既有写法任一即可：
   - 对账 / 账务入门 / 账务核心 / 银行核心篇：`.topbar-title span{opacity:0;transition:opacity .25s}` + `.topbar-title.show span{opacity:1}`，`onScroll` 里 `tbTitle.classList.toggle('show', st > 320)`；
   - 路由 / 详解账务篇：`.brand{opacity:0;transform:translateY(-4px);pointer-events:none;transition:opacity .18s,transform .18s}` + `body.title-in .brand{opacity:1;transform:none;pointer-events:auto}`，`onScroll` 里按刊头 `h1` 的 `getBoundingClientRect().bottom <= 顶栏高(56)` 切换 `body.title-in`（找不到 `h1` 时退回 `st > 100`）。
3. **各宽度一致（PC / 手机端同规则）**：六篇统一——**页面在顶部时任何宽度都只显示「← 系统设计」**，标题不出现（`opacity:0` / 无 `.show` / 无 `body.title-in`）；向下滚动越过刊头后标题在 PC 端与手机端都淡入显示（1440 档同样淡入）。**不要**再写 `@media (min-width:681px){.brand{display:none}}` 之类按宽度隐藏标题的规则（2026-12-20 曾对路由 / 详解两篇设过、2026-12-21 用户取消并已删除）；也不再对 PC 端隐藏标题。
4. **锚点与侧栏让位**：`scroll-margin-top` 取顶栏高 + 余量（各篇 76~80px，账务核心篇 / 银行核心篇 80px），侧栏 `sticky` 的 `top` 取顶栏高；≤1080px 隐藏侧栏、目录改正文上方 `<details>` 折叠块（见 8.3）。
5. **打印**：`@media print` 隐藏顶栏、进度条、侧栏、折叠目录、灯箱与回到顶部。
6. **新增 / 导入文章时**：保留原样式与框架，按 1~5 补齐——返回入口、标题默认隐去滚动淡入（含页面顶部初始不显示，PC / 手机端一致）、锚点偏移 76px，再同步各入口与计数。
7. **验收**：1440 与 390~500 两档都看——初始顶栏只有「← 系统设计」、标题不出现；向下滚动越过 `h1` 后标题淡入（`body.title-in` / `.show` 生效、PC 端也不隐藏、无横向溢出）。

### 8.2 页面布局统一规范（六篇通用，2026-12-21 起）

「系统设计」六篇（路由 / 对账 / 账务入门 / 详解账务 / 账务核心 / 银行核心）的**顶栏 + 左目录 + 正文栏**几何统一为一套参数（2026-12-21 统一：此前各篇容器 1180~1360、目录宽 224~288、正文栏 742~800 不等，已全部改齐）。**只统布局几何**；目录的配色 / 字号 / 选中态与正文排版风格保持各篇原样。

**桌面端（≥1081px）**

| 项目 | 统一值 | 对应 class（各篇叫法） |
|---|---|---|
| 顶栏内层 | `max-width:1240px` 居中，左右内边距 `28px`，高 `56px`（加底部 1px 边线总高 57px） | `.topbar-inner` / `.topbar-in` |
| 主容器 | `max-width:1240px` 居中，`padding:0 28px`，`display:grid;grid-template-columns:224px minmax(0,1fr);gap:48px`（对账篇 `.side` 跨行 `grid-row:1 / span 2`，`gap:0 48px` 等价） | `.shell` / `.wrap` |
| 左栏目录 | 宽 `224px`；`position:sticky;top:56px;align-self:start`，`max-height:calc(100vh - 56px)`，顶部留白 `48px`（`padding:48px 8px 60px 0` 或 flex 列 `padding-top:48px` 两种写法均可） | `.sidebar` / `.side` |
| 正文栏 | `max-width:760px`，顶部留白 `48px`（`.content{padding:48px 0 …}` / `main.article{padding:48px 0 96px}` / `.hero{padding:48px 0 34px}` 等） | `.article` / `main` / `main.article` |
| 锚点偏移 | `scroll-margin-top:76~80px`（顶栏 56 + 余量，各篇保持原值） | — |

1440 视口几何校验：六篇顶栏与主容器左缘均 x=100，侧栏 x=128、宽 224，正文 x=400、宽 760，正文顶边约 y=105。

**窄屏**
- **≤1080px**：单栏、隐藏侧栏（目录改正文上方 `<details>` 折叠块），主容器统一 `max-width:800px;margin:0 auto;padding:0 20px`（路由 / 银行核心两篇原先无 max-width 居中，已补；详解账务篇断点由 1120 改 1080）。
- **≤640 / 680px**（各篇原断点）：主容器与顶栏内层左右统一 `18px`；顶栏高统一 `56px`（对账篇原 48px 已改）。折叠目录样式见 8.3。

**新增 / 导入文章时**：按上表取容器宽度 / 内边距 / 栅格列宽 / gap、侧栏 sticky 与顶部留白、正文列宽、顶栏内层宽度，不要另起 1280 / 1360 / 288 之类尺寸；色板与目录视觉仍保留原设计（`--paper:#faf8f4` 见「正文背景色」条）。

**验收**：`python3 tools/probe.py <file>` 16 档横向溢出全 0；1440 / 1081 / 1080 / 1024 / 768 / 390 实测上述几何一致；1440 滚到 2000 后侧栏吸在 top:56、高亮目录项可见；390 档顶栏总高 57、内距 18、正文 x=18 宽 354。

### 8.3 手机端折叠目录样式（路由篇同款，六篇通用）

≤1080px 时隐藏左侧目录，在正文上方显示一个默认收起的 `<details>` 目录卡；对账篇、账务入门篇、路由篇、详解账务篇、账务核心篇、银行核心篇六篇统一为路由篇 `design/payment-routing-design.html` 的样式（2026-12-20 起）：

- **外观**：白底卡片 `1px` 边框、`12px` 圆角；summary 一行 `padding:13px 18px`、字号 `13.5px`、`letter-spacing:.05em`，左侧「目录」，右侧主色 `＋`（展开后变 `－`，`margin-left:auto`）；**不显示条数、不用折线箭头**。
- **展开列表**：列表内边距 `2px 6px 12px`（路由篇为 `4px 6px 12px`）；条目 `padding:6px 12px`、字号 `13.5px`、`border-radius:0 6px 6px 0`；二级缩进 `26px`、字号 `12.5px`；当前项主色 + 浅底（`--accent-soft`）。长目录（如详解账务篇 116 条）展开区加 `max-height:60vh;overflow-y:auto` 内滚，其余三篇不设上限。
- **色板变量替换**：路由 / 详解账务 `--text-soft` / `--accent` / `--line` / `--bg-elev`；对账篇 `--text-soft` / `--accent` / `--border` / `--card`；账务入门篇 `--ink-2` / `--accent` / `--line` / `--card`（summary 文字色对应 `--ink-2`，列表条目 `--ink-3`）；账务核心篇 `--text` / `--accent` / `--line` / `--card`；银行核心篇 `--ink-2` / `--accent` / `--line` / `--card`。
- **HTML 骨架**（保留各篇现有 class 结构，去掉计数 span 即可；条目为嵌套 `ul.toc-list > li.toc-l1 > a + ul.toc-sub > li.toc-l2 > a`，见 8.4「侧边目录滚动展开二级」）：

```html
<details class="toc-m" id="tocPanel">
  <summary><span class="toc-m-t">目录</span></summary>
  <div class="toc-m-in"><nav class="toc" id="tocM">
    <ul class="toc-list">
      <li class="toc-l1"><a href="#toc-5"><span>5. 记账全流程</span></a>
        <ul class="toc-sub">
          <li class="toc-l2"><a href="#sec-1"><span>5.1. 支付记账完整顺序图</span></a></li>
        </ul>
      </li>
    </ul>
  </nav></div>
</details>
```

  对账篇为 `<details class="side-d" id="sideD"><summary class="side-sum"><span class="side-sum-t">目录</span></summary><div class="side-in" id="tocBox"><nav class="toc" id="toc">…</nav></div></details>`。

- **CSS 基准**：

```css
.toc-m{display:none;margin:0 0 28px;border:1px solid var(--line);border-radius:12px;background:var(--card);overflow:hidden}
.toc-m>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:8px;padding:13px 18px;font-size:13.5px;color:var(--text-soft);letter-spacing:.05em;user-select:none;-webkit-user-select:none}
.toc-m>summary::-webkit-details-marker{display:none}
.toc-m-t{font-weight:400}
.toc-m>summary::after{content:"＋";margin-left:auto;color:var(--accent);font-size:14px;line-height:1}
.toc-m[open]>summary::after{content:"－"}
.toc-m:not([open])>.toc-m-in{display:none}
.toc-m[open]>.toc-m-in{display:block}
.toc-m-in{padding:2px 6px 12px}
.toc-m .toc a{padding:6px 12px;font-size:13.5px;border-radius:0 6px 6px 0}
.toc-m .toc a.on{background:var(--accent-soft)}
.toc-m .toc-l2>a{padding-left:26px;font-size:12.5px}
.toc-m .toc-sub{display:block}   /* 面板内二级常显，不做单组展开 */
```

- **交互**：点目录条目先收起面板 → 双 rAF → `scrollIntoView({behavior:'instant'})` + `replaceState`；窄屏 scroll spy 以 `.on` 标记当前条目（同步到折叠块内目录）；面板展开时二级全部常显（不随滚动单组展开）；桌面端隐藏 `<details>`（基础 `display:none` 写在前面，`@media (max-width:1080px)` 才改 `display:block`）。
- **打印**：`@media print` 隐藏折叠目录。
- **验收**：390 档看折叠条为「目录 + 主色＋」无条数与箭头，展开后「－」出现、列表缩进与高亮正常，点条目后收起并落位。

### 8.4 侧边目录滚动展开二级（桌面端，六篇通用）

2026-12-20 起，六篇的桌面侧边目录（>1080px）统一为「**默认只显示一级章节，正文滚动到对应章节时才展开该章二级**」：同一时刻只有当前所在的那一个一级分组展开（手风琴式），离开即收起。设计来源：用户提供的 `侧边目录_默认一级_滚动展开二级_设计与实现规范.md`（`手把手教你做对账系统.html` 样本），已按六篇结构落地。六篇现状：路由篇 9 组 / 18 个二级、详解账务篇 10 组 / 106 个二级（h3/h4/h5）、对账篇 8 组 / 3 个二级、账务入门篇 7 组 / 14 个二级、账务核心篇 7 组 / 21 个二级、银行核心篇 9 组 / 28 个二级。

**交互（验收基准）**

| 场景 | 期望表现 |
| --- | --- |
| 页面首次打开（未滚过任何标题） | 侧栏只显示一级章节（`li.toc-l1 > a`），所有 `ul.toc-sub` 隐藏；只高亮首个一级链接、不展开（见下「首屏规则」） |
| 正文滚动到某章（h2 顶部越过阈值） | 该章 `li.toc-l1` 加 `.on` 展开二级，其一级链接 `a.on` 高亮 |
| 继续滚进该章某个小节（h3 / h4 / h5） | 该小节链接 `a.on` 高亮；所属一级分组保持展开、一级链接不再高亮；同一时刻只有一组 `li.toc-l1.on` |
| 进入下一章 | 上一组收起，下一组展开并高亮当前条目 |
| 点击一级 / 二级目录链接 | 原生锚点 + `html{scroll-behavior:smooth}` 平滑滚动，滚动过程中 scroll spy 自动展开并高亮（不绑 click） |
| ≤1080px | 侧栏隐藏，改用正文上方 `<details>` 折叠面板；面板内二级**常显**（`.toc-sub{display:block}` 覆盖），不做单组展开 |
| 打印 | 侧栏与折叠面板都隐藏（已有 `@media print`） |

**状态模型（`.on`，整页唯一状态 class）**

- `li.toc-l1.on`：该一级分组**已展开** → `.toc-l1.on > .toc-sub{display:block}`。
- `a.on`：当前滚动位置的标题链接（当前在一级标题上 → 加在 `.toc-l1 > a`；在二级标题上 → 加在 `.toc-l2 > a`，一级链接只保持展开不抢高亮）。
- 每次同步先清空目录内所有 `.on`，再按当前标题重新打标，天然保证「同一时刻只有一组展开」。
- **首屏规则（站内细化）**：还没滚过任何标题时只给首个一级链接加 `a.on`、**不加** `li.on`，保证「首次打开只显示一级」；滚过某个标题后才展开其所属分组。（对账篇 / 入门篇首项无子项，表现即高亮首个一级。）

**DOM 约定**

1. 目录嵌套：`nav.toc > ul.toc-list > li.toc-l1 > (a + ul.toc-sub > li.toc-l2 > a)`；没有二级的一级分组只有 `a`，不带 `ul.toc-sub`。
2. 正文每个 `h2` / `h3` 带唯一 `id`，目录 `a[href="#id"]` 一一对应。路由篇、详解账务篇的目录由 JS 从正文标题生成（`buildToc` 输出上述嵌套结构，同时生成桌面 + 手机两份）；对账篇、账务入门篇是静态 HTML（入门篇桌面 `#toc` 与手机 `#tocM` 是两份镜像，改目录要两处一起改）。
3. 超过两档标题的篇目（详解账务篇有 h4/h5）：h3/h4/h5 一律收进所属一级的 `ul.toc-sub`，用 `li.toc-l2.lv4` / `.lv5` 的缩进与字号区分层级，随组一起展开，不另做三级展开。

**CSS 基准（桌面侧栏，路由篇）**

```css
.toc-list,.toc-sub{list-style:none;margin:0;padding:0}
.toc-l1{margin:0 0 2px}
.toc a{display:block;padding:6px 12px;font-size:13.5px;line-height:1.55;color:var(--text-soft);text-decoration:none;border-left:2px solid transparent;border-radius:0 6px 6px 0;transition:.15s;overflow:hidden;text-overflow:ellipsis}
.toc a:hover{color:var(--accent);background:var(--accent-soft)}
.toc-sub{display:none;margin:0 0 8px}
.toc-l1.on>.toc-sub{display:block}
.toc-l2>a{padding-left:26px;font-size:12.5px;color:var(--text-faint)}
.toc-l2>a:hover{color:var(--accent)}
.toc a.on{color:var(--accent);border-left-color:var(--accent);background:var(--accent-soft);font-weight:600}
.toc-l2>a.on{font-weight:500}
```

其余三篇沿用各自既有色板与间距，只把平铺目录替换成同一套 `.toc-list/.toc-sub/.toc-l1/.toc-l2` + `.on`：

- 详解账务：`.toc-l1{margin:6px 0 2px}`、`.toc-l1>a{font-weight:600;color:var(--text)}`、`.toc-l2>a{padding-left:22px;font-size:12.5px}`、`.toc-l2.lv4>a{padding-left:34px;font-size:12px}`、`.toc-l2.lv5>a{padding-left:46px;font-size:11.5px}`、高亮带 `var(--accent-soft)` 浅底。
- 对账篇：`.toc a{padding:5px 0 5px 12px;font-size:13px;color:var(--muted)}`、`.toc-l2>a{padding-left:26px;font-size:12.5px}`、高亮为 `color` / `border-left-color` 主色 + 加粗（无浅底）。
- 账务入门篇：`.toc-l1>a{font-weight:500}`、`.toc-l2>a{padding-left:24px;font-size:12.3px}`、高亮主色 + 左线 + 加粗（无浅底）；手机端 `.toc-m .toc-l2>a{padding-left:26px;font-size:12.5px}`。

**JS 基准（scroll spy + 单组展开）**

```js
function activate(id, reached){            // reached=false：仅高亮，不展开（首屏）
  var ons = document.querySelectorAll('.toc .on');
  for(var i = 0; i < ons.length; i++) ons[i].classList.remove('on');
  tocLinks.forEach(function(a){            // 静态篇按 href / 索引匹配
    if(a.getAttribute('data-target') !== id) return;
    a.classList.add('on');
    if(!reached) return;
    var li = a.parentNode;
    var grp = li.classList.contains('toc-l1') ? li : (li.parentNode && li.parentNode.parentNode);
    if(grp && grp.classList && grp.classList.contains('toc-l1')) grp.classList.add('on');
  });
}
function syncToc(){
  var activeId = heads.length ? heads[0].id : null, reached = false;
  for(var i = 0; i < heads.length; i++){
    if(heads[i].getBoundingClientRect().top <= 130){ activeId = heads[i].id; reached = true; }
  }
  activate(activeId, reached);
}
```

- 阈值沿用各篇现有值：路由 130 / 详解 140 / 对账 120 / 入门 120 / 账务核心 120 / 银行核心 120（均大于 `scroll-margin-top:76~80`，点锚点落位后能正确激活）；滚动回调仍用 rAF 或 40ms 节流。
- 路由 / 详解：目录 `a` 带 `data-target=id`，`activate` 按 id 同时标记桌面 + 手机两份目录；首屏未滚过标题时 `reached=false`（只高亮 `heads[0]`）。
- 对账 / 入门 / 银行核心：静态目录 `activate(nav, list, idx)` 按索引取 `a`，对桌面 `#toc` 与手机 `#tocM` 各调一次；入门篇 `idx<0` 时不高亮不展开，对账篇 `idx<0` 兜底为 0（首项无子项，只高亮不展开）；银行核心篇 `activate(nav, list, idx, reached)` 多带 `reached` 标记，首屏（未滚过标题）`reached=false` 只高亮首个一级、不加 `li.on`（首项带二级，避免打开即展开，2026-12-21 补），滚过标题后才展开所属组。
- **手机端覆盖**：路由 `.toc-mobile .toc-sub{display:block}`、详解 `.toc-mobile .toc-sub{display:block}`、入门 / 银行核心 `.toc-m .toc-sub{display:block}`、对账在 `@media (max-width:1080px)` 内 `.toc-sub{display:block}`；这些规则必须写在桌面 `.toc-sub{display:none}` 之后。
- **可选增强（站内已加）**：桌面侧栏自身可滚动时，把当前高亮项滚进可视区（`getBoundingClientRect` 比较，超出即调 `scrollTop`）。

**验收（1280/1440 打开 + 滚动）**：① 首屏 `visibleSubs=0`、只列一级；② 滚到某 h2 → `li.toc-l1.on` 仅 1 个、该组二级可见、一级 `a.on`；③ 滚到该组 h3/h4 → 二级 `a.on`、组仍展开、一级无 `on`；④ 进入下一章 → 只有新组展开；⑤ 回到顶部 → 全部收起；⑥ 390 档折叠面板展开后二级全部可见、无横向溢出。

### 8.5 标题规范（原始标题 / 专区标题）

「系统设计」各篇是外部长文的离线存档，每篇同时保有**原始标题**（原文标题）与**专区标题**（入库时维护者命名）。二者不得互相替代；新增/导入或改名时按两套位置分别维护。

- **原始标题**（属于原文本身，只放在文章内容 / 出处里）：
  - 刊头 `<h1>`：保持原文标题（可用 `<wbr>` 标换行点），也是打印稿唯一保留的标题；标题较长时允许自然换行，不要加 `nowrap`。
  - 出处说明：SOURCE 区块（`.source`，见 8.7「文末出处区块」）写明「原文标题：《…》」，与作者、发布时间、原文 URL 并列。
- **专区标题**（属于本知识库的编目名，只放在站点壳 / 目录 / 记录里）：
  - 文章 `<title>`；顶栏滚动淡入标题（`.topbar-title span` / `.brand b`）；文末 `.article-foot` 左侧；
  - `design/index.html` 条目；`index.html` 首页「系统设计」卡片与 `data-title` 首段；`knowledge/index.html` 门户卡片最近条目与 `data-title` 首段；
  - `assets/creation-log.js` 的 note；`UPDATES.md` 台账链接与当日小结；`README.md`、`CONFIG.md` 的篇名引用。
  - 文件名 / URL 不随标题改名；`meta description` 是摘要不是标题槽位，不改。
- **当前六篇对照**：

| 文件 | 原始标题（`h1` / 原文标题） | 专区标题 |
| --- | --- | --- |
| `design/payment-accounting-design.html` | 图解支付系统账务系统设计入门 | 图解账务系统设计入门 |
| `design/recon-system.html` | 美团配送资金安全治理之对账体系建设 | 对账系统设计入门 |
| `design/payment-routing-design.html` | 系统设计之路由篇 | 支付路由系统设计入门 |
| `design/accounting-system-detail.html` | 账务系统 | 账务系统设计详解 |
| `design/accounting-core-design.html` | 支付最后的黑盒，账务核心 | 账务核心设计入门 |
| `design/bank-core-design.html` | 银行核心系统之账务<br/>设计思路详述及浅谈会计分录解析（`h1` 分两行无冒号；原文标题带全角冒号） | 会计引擎设计入门 |

- **导入 / 改名检查**：原始标题只落在 `h1` 与出处行；专区标题同步上述所有列表 / 记录 / 顶栏 / `<title>` / `.article-foot`（首页、门户、目录的可见文字与 `data-title` 首段都要改），计数不变；改完重跑 16 档溢出，重点看 `h1` 变长（如对账篇 17 字）与手机端顶栏标题。

### 8.6 正文背景色（六篇通用）

「系统设计」六篇只有一套亮色版式，**不做暗色模式**（`@media (prefers-color-scheme: dark)` 及相关暗色变量一律不保留，2026-12-20 已从对账篇、账务入门篇移除）。正文**直接铺在页面底色（暖纸色）上**，不另套白色卡片，正文背景色六篇统一（2026-12-20 起）：

| 页面 / 正文背景 | 变量 | 说明 |
| --- | --- | --- |
| `#faf8f4` | 路由 / 对账 / 详解 `--bg`；账务入门 / 账务核心 / 银行核心 `--paper` | 暖纸色，六篇同值，唯一底色 |

- **正文不套卡片**：`body` 取 `#faf8f4`；`article` / `.main` / `.content` **不设背景、边框、圆角、阴影**（原对账篇、账务入门篇的白色 `article` 卡片已去掉，2026-12-20）；刊头与正文左对齐同一列，正文列宽上限六篇统一 `760px`（2026-12-21 起；此前路由 742 / 入门 800 等各篇不一已统一，见「页面布局统一规范」条）。
- **白色只作辅助区块底色**：折叠目录卡、SOURCE 出处卡、本文点评、灯箱图底等仍用 `#ffffff`（`--bg-elev` / `--card`），与暖纸底区分，形成「页面暖纸底 + 白色小卡片」的层级。
- **顶栏与渐变随底色**：毛玻璃顶栏用底色的 RGB 分量（`rgba(250,248,244,.86~.9)` 或 `--bg-rgb:250,248,244`）；目录滚动淡出渐变（`.toc-fade`）终点取同一底色；换底色时这些硬编码的 rgba 一并改。
- **新增 / 导入文章时**：保留原稿排版，但 `body` 底色对齐 `#faf8f4`；若原稿带 `@media (prefers-color-scheme: dark)` 暗色变量或暗色规则，整块删除；若原稿把正文包在白卡里（`article{background:#fff;border;box-shadow}`），去掉卡片底色 / 边框 / 阴影，原卡片内边距改为正文列宽上限（`max-width:760px`）并对齐刊头左边界，手机端左右留白由容器统一给（≤1080 内距 `20px`、≤640/680 内距 `18px`）。
- **验收**：1440 档六篇并排，正文区背景同为 `#faf8f4`（整片暖纸底、无白色卡片与阴影）；系统切到深色外观时页面仍保持同一套亮色版式（`prefers-color-scheme: dark` 下无任何样式变化）；16 档横向溢出为 0。

### 8.7 文末出处区块（SOURCE 卡片 + 署名条，六篇通用）

「系统设计」各篇结尾统一为两段式（自上而下）：`.source` SOURCE 卡片 → `.article-foot` 署名条（上方 1px 分隔线）。原稿自带的旧式文末（`footer.end`、`footer.foot`、`footer.copyright` 含统计数字行等）一律删除，改成本区块（2026-12-20 起六篇均已落地）。

1. **结构**
   - `.source`：圆角卡片，内依次 5 项——
     - `<span class="label">Source</span>`：小号、大写（`text-transform:uppercase`）、`.16em` 字距，页面显示「SOURCE」；
     - `作者：{作者}　·　发布于 YYYY-MM-DD`；
     - `原文标题：《{原始标题}》`（用**原始标题**，不用专区标题，见「标题规范」）；
     - `原文：{URL}`（`<a>` 文字就是整条 URL，可点击）；
     - `本文件为离线存档副本，图片已内嵌，无需联网即可打开。`（可接版权归属，如「版权归原作者及美团所有。」）。
   - `.article-foot`：`border-top` 1px 分隔线 + 两端对齐；左 = **专区标题**，右 = `{来源站点/博客名} · {作者}`（如 `Echo Blog · houbb`、`美团技术团队 · 甄超、宏伟`、`人人都是产品经理 · 隐墨星辰`、`腾讯云开发者社区`）。
   - **位置**：与正文同列、放在 `<article>` 末尾。有「本文点评」时顺序为 `.source` → `aside.editor-note` → `.article-foot`。
   - 原稿文末的统计行（如「20 张图解 / 4303 字正文 / 7 个章节」）不保留。

2. **HTML 骨架**

```html
      <div class="source">
        <span class="label">Source</span>
        <p>作者：{作者}　·　发布于 {YYYY-MM-DD}</p>
        <p>原文标题：《{原始标题}》</p>
        <p>原文：<a href="{URL}" target="_blank" rel="noopener">{URL}</a></p>
        <p>本文件为离线存档副本，图片已内嵌，无需联网即可打开。</p>
      </div>

      <div class="article-foot">
        <span>{专区标题}</span>
        <span>{来源站点} · {作者}</span>
      </div>
```

3. **CSS 基准**（透明底版式：路由篇 / 详解账务篇，变量取该篇已有色板）

```css
.source{margin-top:2.6rem;padding:20px 22px;background:var(--bg-elev);border:1px solid var(--line);border-radius:var(--radius);font-size:13.5px;line-height:1.9;color:var(--text-soft)}
.source p{margin:.3em 0}
.source .label{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--text-faint);display:block;margin-bottom:8px}
.source a{overflow-wrap:anywhere;word-break:break-word}
.article-foot{margin-top:2.4rem;padding-top:1.5rem;border-top:1px solid var(--line);font-size:12.5px;color:var(--text-faint);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
```

4. **变量替换**（对账篇 / 账务入门篇）

| 篇目 | `.source` 背景 | 边框 / 分隔线 | 正文色 | 标签与署名条 |
| --- | --- | --- | --- | --- |
| 对账篇 | `var(--card)` | `var(--border)` | `var(--text-soft)` | `var(--muted)` |
| 账务入门篇 | `var(--card)` | `var(--line)` | `var(--ink-3)` | `var(--ink-3)`（标签可 `opacity:.75`） |
| 账务核心篇 | `var(--card)` | `var(--line)` | `var(--muted)` | `var(--muted)`（标签可 `opacity:.75`） |
| 银行核心篇 | `var(--card)` | `var(--line)` | `var(--ink-3)` | `var(--ink-3)`（标签可 `opacity:.75`） |

   六篇正文均直接铺在暖纸底色上（见「正文背景色」），`.source` 一律用白色卡片底（`--bg-elev` / `--card`）与页面底色区分；圆角统一 12px。

5. **手机端与打印**
   - 手机端（各篇既有断点 640 / 680 / 760 均可）：`.source{padding:16px 16px;font-size:13px}`；`.article-foot` 靠 `flex-wrap:wrap` + `gap` 自适应换行。
   - 打印 `@media print`：`.source,.article-foot{break-inside:avoid}`；`.source{background:#f7f7f7}`。

6. **验收**：1440 档看 SOURCE 卡片、分隔线、左专区标题 / 右站点·作者两端对齐；390 档看长 URL 断行不溢出；16 档横向溢出为 0。

### 8.8 本文点评区块（通用组件，按篇添加）

「系统设计」各篇可在文末 `.source`（SOURCE 区块）之后、`.article-foot` 之前加一段独立的**个人点评**，对外是文章的一部分，样式统一。**不是每篇都必须有**，由维护者按需添加（2026-12-20 先在《账务系统设计详解》落地，后续文章沿用同一套 class 与样式即可）。

- **位置**：`</div>` 结束 `.source` 之后、`.article-foot` 之前；**放在 `#body` 之外**，用 `<aside class="editor-note" id="review" aria-label="本文点评">` 而不是 `h2`/`h3`——自动目录（`buildToc` 只抓 `#body` 内标题）不会自动收录它，目录项按下面「点评入目录」规则手动补。
- **点评入目录（2026-12-21 起；2026-12-26 补「附」变体）**：凡本篇有「本文点评」区块，左侧边栏目录与手机折叠目录的**末尾**都要加一项「点评」，链接到 `#review`，排在全部分章之后。写法二选一，**默认不带数字序号**（不写 `<i>`、不在文字前加编号或圆点）；经维护者指定时，可在「点评」前加「附」并与上方数字对齐（见下条「加『附』」）：
  - 固定锚点 `id="review"`，并给 `#review` 设 `scroll-margin-top:76~80px`（与本篇标题一致，避免被顶栏盖住）。
  - 静态目录篇（如银行核心篇，桌面 `#toc` 与手机 `#tocM` 是两份镜像）：两处末尾都追加「点评」项。**默认（无序号）**写 `<li class="toc-l1 toc-plain"><a href="#review"><span>点评</span></a></li>`，并补无序号对齐缩进（桌面 `.toc .toc-plain>a{padding-left:40px}`、手机 `.toc-m .toc-plain>a{padding-left:38px}`，等于「左内边距 + 序号 `i` 宽 16px + gap 10px」的位置，文字与带序号的一级项左对齐）。
  - 加「附」（2026-12-26 起，仅维护者指定时；首例《会计引擎设计入门》）：两处末尾写 `<li class="toc-l1"><a href="#review"><i>附</i><span>点评</span></a></li>`——「附」放进序号 `<i>` 槽位（不是数字、**不加 `toc-plain`**、**不新增任何 CSS**），直接复用 `.toc a i`（`flex:0 0 16px`、11px、`#bcbcb2`、`padding-top:3px`）与 `.toc a` 的 `gap:10px`，因此与上方 `01`…`09` 同列左对齐（2026-12-26 实测：桌面 `i` 左缘 136.5px、文字左缘 162.5px；手机 38px / 64px，与数字项逐项一致；高亮态随 `.toc a.on i` 变主色）；该篇原先为无序号写法准备的 `toc-plain` 两行缩进 CSS 同时删掉，不留死代码。JS 生成目录篇若采用，同样把「附」放进 `<i>` 槽位（`li.toc-l1 > a` 内 `<i>附</i>` + 文字「点评」，不加 `toc-plain`）。
  - JS 生成目录篇（如详解账务篇）：`buildToc` 后向 `#tocDesktop` / `#tocMobile` 的 `ul.toc-list` 各追加 `li.toc-l1 > a[href="#review"][data-target="review"]`（文字「点评」），追加要在收集 `tocLinks` 之前，保证高亮与点击收起面板都生效。
  - scroll spy：静态目录篇把 `#review` 纳入高亮判断即可（按 `href="#review"` 取元素，`heads` 末尾会自动多出这一项）；JS 生成目录篇在 `onScroll` 里补一条——`#review` 顶部到阈值（140px）**或页面已滚到底**时，当前项判为 `review`（点评是文末最后一节，页尾滚不动时其顶部到不了阈值，不加「滚到底」条件会一直高亮上一章）。
  - 没有点评的篇目（路由 / 对账 / 账务入门 / 账务核心）不加此项；以后某篇补了点评，目录同步加这一条。
- **文案结构**（建议 3 段，按需增删）：
  1. 这篇文章把什么问题讲清楚了、适合谁读（定位与价值）；
  2. 局限 / 未覆盖的方面 + 怎么搭配其他材料读（使用建议）；
  3. 优先读哪几章（章节号与主题，直接可操作）。
- **HTML 骨架**：

```html
      <aside class="editor-note" id="review" aria-label="本文点评">
        <p class="note-h">本文点评</p>
        <p>第一段：文章定位与价值。</p>
        <p>第二段：局限与搭配阅读建议。</p>
        <p>第三段：优先阅读章节。</p>
      </aside>
```

- **CSS**（放进该篇 `<style>`，`--bg-elev` / `--line` / `--accent` / `--radius` 取该篇已有变量；下图以《账务系统设计详解》色系为例）：

```css
.editor-note{margin-top:1.6rem;padding:22px 26px 24px;background:var(--bg-elev);border:1px solid var(--line);border-left:3px solid var(--accent);border-radius:var(--radius);font-size:15px;line-height:1.95;color:var(--text)}
.editor-note .note-h{display:flex;align-items:center;gap:8px;margin:0 0 10px;font-size:12px;font-weight:600;letter-spacing:.14em;color:var(--accent)}
.editor-note .note-h::before{content:"";width:4px;height:4px;border-radius:50%;background:var(--accent);flex:none}
.editor-note p{margin:.7em 0}
.editor-note p:last-child{margin-bottom:0}
```

- **手机端**（≤680px）：`.editor-note{font-size:14.5px;padding:18px 18px 20px;line-height:1.9}`。
- **打印**：`@media print` 的「不跨页」名单带上它（与 `.lede,.source` 同列 `break-inside:avoid`），背景沿用 `#f7f7f7`。
- **样式要点**：白底卡片 + `1px` 边框与 12px 圆角；左侧 `3px` 主色竖条（`border-left`）；标题行是 `4px` 圆点 + 「本文点评」小字（主色、`.14em` 字距），不用图标、不加大标题；正文 15px / 1.95 行高，段间距 `.7em`。

### 8.9 段后注解「注」（通用组件，按篇添加）

「系统设计」各篇可在正文段落之后插入**段后注解**，用来补充维护者的评论、勘误或口径说明（原文没有的信息），样式以《支付路由系统设计入门》（`design/payment-routing-design.html`）为准，作为专区标准；2026-12-21 先在《账务核心设计入门》5.2.3 段后落地一条。**不是每篇都必须有**，按需添加。

- **位置**：紧跟被注解的段落之后（下一个标题 / 图 / 段落之前），`<p class="note">` 直接放在正文流里，不包 `<div>` / `<aside>`；不加 `id`，也不进目录（目录只抓 h2/h3）。
- **文案**：以 `<span class="note-tag">注：</span>` 开头接正文，可含 `<strong>`、`<br>`、`<sub>` 等行内标签；只做补充或纠偏，不改原文正文。
- **HTML 骨架**：

```html
<p class="note"><span class="note-tag">注：</span>注解正文。</p>
```

- **CSS**（整块照抄；颜色固定为批注蓝，不随各篇 `--accent` 变化；`figure.note-figure` 供「注」附带的配图使用）：

```css
.article p.note{
  margin:.55em 0 1.55em;
  padding:11px 16px;
  border-left:3px solid #2f6fc0;
  border-radius:0 8px 8px 0;
  background:rgba(47,111,192,.07);
  color:#1e5aa8;
  font-size:15.5px;
  line-height:1.9;
  text-align:left;
  letter-spacing:.01em;
}
.article p.note .note-tag{font-weight:700;letter-spacing:.04em;color:#174a91}
.article figure.note-figure{margin:1.2rem 0 .2rem}
.article figure.note-figure figcaption{color:#1e5aa8}
```

- **打印**（放进该篇 `@media print`）：`.article p.note{border-left-color:#2f6fc0 !important;background:#f2f6fc !important;color:#1e5aa8 !important;-webkit-print-color-adjust:exact;print-color-adjust:exact;break-inside:avoid;page-break-inside:avoid;}`
- **手机端**：不做单独调整（与路由篇一致，维持 15.5px / 1.9）。
- **样式要点**：浅蓝底 + 左侧 `3px` 蓝色竖条 + 右圆角 8px；正文 `#1e5aa8`，标签「注：」加粗 `#174a91`；上距 `.55em`、下距 `1.55em`，与后续段落拉开；与原文自带的 `.callout`（暖灰提示块）区分——`note` 是维护者批注，固定蓝色。

<a id="ch9"></a>

## 九、「行业分析」专区规范

以下为「行业分析」分区 HTML 报告的统一格式规范，含正文规范、完整 CSS 参考与验收细则。
文中出现的 `references/acceptance.md`、`assets/header.css`、`tools/*.py` 分别对应附录 B「验收细则」、附录 A「完整 CSS 参考」与附录 C 的脚本说明。



### 9.1 文章格式规范与四条硬规则

「行业分析」分区里的**公司分析报告**（2026-12-27 起全面升级为 V1.1 统一规范）统一采用同一套**刊头 + 目录 + 正文核心骨架与组件体系**；金城银行等非公司分析类的专题调查报告保留各自原设计。

**基准模板**：`liucong920914.github.io/analysis/yeepay-analysis.html`（易宝支付）。任何尺寸有疑问，直接量这份文件，不要凭记忆。

#### 四条硬规则

1. **色系各篇自定，令牌名全专区统一**。每篇保留自己的主题色（易宝绿 `#00a651`、新国都蓝 `#1b5e8a`、UseePay 红褐 `#e0631f`、Pagsmile 薄荷绿 `#01c394`、PayerMax 墨绿 `#1f5e4a`），但 `:root` 变量名全专区统一收口为 `--accent`（主色）、`--accent-d`（深色）、`--accent-l`（浅底），并配套统一基础令牌 `--paper / --card / --ink / --ink-2 / --muted / --line / --line-2 / --serif / --sans` 与语义色 `--amber / --amber-l / --red / --red-l / --blue / --blue-l`（不再保留历史 `--green*` / `--brand*` 别名）。**改样式时不许动各篇主题色值**——只改版式，不动色系。
2. **页头的一切尺寸、间距、元素顺序逐项照抄模板**。按附录 B 三对照 15 个选择器的 14 项计算样式，色系差异单独列出。
3. **网格一律 `minmax(0,1fr)`**，不要裸 `1fr`——裸 `1fr` 会被长内容撑破，导致页面级横向滚动。
4. **表格默认左对齐、纵向居中与列宽防错位**：
   - **水平对齐**：专区内所有表格的表头与单元格（含 `td.num, th.num` 数值列）**默认统一左对齐**（`text-align: left`），避免同表内左右对齐混排产生割裂感；仅极少数短分值/单值列（如情景支持度得分）在左对齐观感失衡时，可按单列特例居中。
   - **纵向对齐**：全表统一 `th, td { vertical-align: middle }`，不用 `top`；表头统一 `th { white-space: nowrap }`（全知识库通用要求与理由见第七节「表格单元格垂直居中」）。
   - **列宽与防错位**：列宽不写死全局比例，桌面端（`≥901px`）按各列内容长度与留白观感逐表适当调整（多列或长短悬殊的表格可用 `table-layout: fixed` 配百分比列宽，窄屏 `≤900px` 自动回退流式宽度并在 `.tablewrap` 内横向滚动），避免相邻列间距不均、短词列无意义折行或单列过宽挤占其余列；时间列（如关键动态表首列，配 `font-variant-numeric: tabular-nums`）与短枚举列（如风险汇总表前三列）在桌面端显式加 `white-space: nowrap`（`≤680px` 酌情放开）；`class="num"` 仅用于纯数字或短数值列，含长句说明的列（如竞争格局表的「规模」列）**禁止**挂 `.num`，以免撑宽整表并挤窄其余列。

### 9.2 HTML 骨架与章节结构（元素顺序不可调换）

```html
<div class="wrap">

<!-- ===== 刊头 ===== -->
<header class="masthead">
  <a class="doc-back" href="index.html">← 行业分析</a>
  <div class="mast-top">
    <div class="brandline">Company Analysis / <b>公司名</b></div>
    <div class="mast-date">独立研究笔记<span>2026年12月 · 中国 · 行业</span></div>
  </div>
  <h1>主标题<em>强调片段</em><br>副标题：X 的四层解剖</h1>
  <p class="deck">导语：3~5 句，交代公司是谁 + 这份报告从哪几个层面拆 + 最想回答的那个问题（用 <b> 加重）。</p>
  <div class="report-meta">
    <span class="wide"><b>分析对象</b>公司全称（英文名，主体全称）</span>
    <span><b>报告日期</b>2026 年 12 月 18 日</span>
    <span><b>信息截止</b>2026 年 12 月公开信息</span>
    <span><b>视角</b>支付产品／商业分析</span>
    <span><b>数据性质</b>公开资料整理 + 估算</span>
  </div>
  <div class="tagrow">
    <span class="tag">标签一</span>
    <span class="tag">标签二</span>
  </div>
</header>

<!-- ===== 目录 ===== -->
<div class="toc">
  <div class="toc-title">Contents</div>
  <div class="toc-inner">
    <a href="#s1"><i>01</i>章节名</a>
    ...
  </div>
</div>
```

> **刊头与基础约定**：
> - `.report-meta` 在 `.tagrow` **之前**；`.doc-back` 放在 `<header>` **里面**；刊头与目录之间不许夹任何内容。
> - **`Company Analysis`** 不是 `Company Research`（`.brandline` 有 `text-transform:uppercase`）。
> - **`<title>`**：统一写作 `中文名（英文名）公司分析报告 · 2026`（纯英文名公司为 `英文名 公司分析报告 · 2026`）。
> - **`<h1>`**：统一采用纯文本 + `<em>` + `<br>`，不套 `.h1-a/.h1-b` 等额外折行包装。
> - **章节副题**：全专区走易宝基准，**统一不加**章节副题（`p.sec-sub` / `p.lede`），`.sec-head` + `.sec-rule` 后直接进入正文。
> - **正文角标、附录锚点与表号（2026-12-30 统一）**：正文表格标题不带 `表 X｜` 序号前缀；正文引用上标统一采用 `<sup><a href="#rN">[N]</a></sup>`（不再使用无链接纯文本或 `sup.ref`），同组多引用紧贴无逗号、严格按升序排列；附录 `<ol class="refs">` 严格按正文**首次出现顺序**编排 `id="r1"`–`id="rN"` 与两位序号 `01`–`NN`，与正文引用 100% 闭环（无断链、无孤条），附录内外部 URL 保持纯文本（0 个 `<a>`）；`.refs li` 配 `scroll-margin-top:64px`（防吸顶导航遮挡）与 `:target` 浅底高亮（`var(--accent-l)`）。
>
> **判断后置（用户 2026-12-18 明确，V1.1 延续）**：`01` 节只放事实与中性定性（开篇速写 → 4 格 `.kpi-grid` + `p.src-note` → `.callout.key`「一句话定位」，只讲「它是什么」，不评「它好不好」）；总结性价值判断统一后置到倒数第二章《综合评价与评分卡》开篇 `.callout.key`「综合结论」。判据：**读者在还不知道「它是什么」时读到「它好不好」，就是错位。** 扫描排查见附录 B 七。

#### 目录骨架：「8 固定 + 0~1 灵活专题槽」（2026-12-27 定型）

全专区公司分析报告锁定 **8～9 章**、锚点 `#s1`～`#s8`/`#s9`，每条目录标题 **≤16 个汉字宽**（确保 100% 统一走 3 列 × 3 行），附录统一带 `class="appendix"` 且正式收入 `.toc`：

- **开头 2 章锁定**：`01 公司速写与关键数据`、`02 股权、牌照与清算底座`；
- **中段核心 3 章 + 0~1 章灵活专题槽**：`商业模式：<定制副题>` → `竞争位置：<定制副题>` → `未来发展预期：<定制副题>`（冒号后必须按公司真实切口定制，禁止照抄）；允许在 `02` 之后、`风险清单` 之前任意合适位置插入最多 1 章专题（如新国都 `04 PayKKa 专题`、UseePay `05 客户与口碑`）；
- **结尾 3 章锁定**：`风险清单：<定制副题>` → `综合评价与评分卡` → **`附录：口径说明与引用材料`**（与正文「先口径、后引用」顺序一致）。

#### 01～08 章必选骨架速查表

| 章节 | 必选模块与顺序 | 边界与可选模块 |
|---|---|---|
| **01 公司速写与关键数据** | 开篇速写（2~3 段）→ **4 格 `.kpi-grid`** + `p.src-note` → **`.callout.key`「一句话定位」** → 业务版图速览（1 段） | 可选：发展时间线（≤7 节点）、非上市口径核对 `h3`；工商牌照明细归 `02`、大表归 `03` |
| **02 股权、牌照与清算底座** | `h3` 股权/资本/治理 → `h3` **牌照三层剥皮表**（实质牌照 / 登记与技术认证 / 申请中）→ `h3` 清算席位与通道底座（收口「底座物种定性」） | 辅助核验/口径说明用 `.aside`；不铺纯 MOU 通稿清单 |
| **03 商业模式** | 开篇定调 → **4 步横排 `.chain`** → 赚钱引擎与单位经济拆解（财报型或拆账型）→ 章末 **`.callout.key`「商业模式小结」** | 可选：产品矩阵表、叙事验伪；竞品对比归 `04`，未起量新业务留给 `05` |
| **04 竞争位置** | 格局定坐标 → 横向对标表（1–2 张）→ 章末 **`.callout.key`「竞争判断」** | 可选：护城河边界拆解、能力可迁移性验伪 |
| **05 未来发展预期** | 开篇去伪存真 → 增长驱动分拆 → **三情景卡片**（`.scen > .scard.hi / .mid / .lo`，顺序锁定：**乐观 / 基准 / 谨慎**） | 可选：行业费池测算、估值换算锚；章末不加 `.callout.key` |
| **06 风险清单**（9 章版 `07`） | 分条风险展开（4–8 条，**改版 A1 左侧轨道 `.rk-list`**，条目内**严禁嵌套任何 `.callout`/`.note` 框**）→ **章末风险汇总表**（4 列起） | 章末不加 `.callout.key` |
| **07 综合评价与评分卡**（9 章版 `08`） | ① **`.callout.key`「综合结论」**（不单加 `h3`）→ ② `<h3>评分卡</h3>` + `.score` + `p.src-note` + `0~1` 段简短「分数怎么读」+ **`.tail-risk`** → ③ `<h3>具体评价</h3>`（无数字前缀，可下挂 `h4`）→ ④ `<h3>SWOT 一览</h3>`（2×2 `.swot`）→ ⑤ `<h3>对不同读者的含义</h3>`（2×2 `.readers`，固定顺序：`商户／合作方 → 同业／研究者 → 投资者／资本方 → 求职者`）→ ⑥ `<h3>核心跟踪指标</h3>`（**四列表格**：`指标｜当前可核值｜观察阈值 / 信号｜数据来源`） | 表下不留长 `.tfoot`；原 `.watch-box` 已废弃（以核心跟踪指标表自然收尾即可，有独立增量事实再按需补段） |
| **08 附录：口径说明与引用材料**（9 章版 `09`） | `<section class="appendix">`：① `<h3>口径与局限说明</h3>`（**`.aside` + `.aside-list`** 悬挂编号 `①②③…` 逐条换行，可配多源口径冲突表）→ ② `<h3>引用材料清单</h3>`（分层排版 + **纯文本不可点击 URL**，不加 `<a>`）→ ③ 两行语义化 `<footer>`（免责 + 日期） | 「先口径、后引用」顺序不可颠倒 |

### 9.3 正文组件与 CSS 规范（完整可复制版见附录 A）

刊头、目录及正文标准组件的固定 CSS 值**只以附录 A 为准**（整段照抄，本节不重列），颜色只允许从本篇 `:root` 令牌派生（见 9.1 硬规则 1）。

#### 正文标准组件体系（V1.1 定型，2026-12-27 起）

1. **章节编号 `.sec-num` 与 `h3` 小标题**：章节编号 `.sec-num` 统一采用响应式字号 `clamp(16px,2vw,18px)`（`font-weight:600`、`letter-spacing:.10em`）；`h3` 统一**不带数字编号**（去掉 `2.1` / `3.2` 前缀），左侧配 `3px × 15px` 主色小竖线（`h3::before`）。
2. **关键数据卡 `.kpi-grid`（2026-12-30 补齐对齐与量级规则）**：固定 **4 格**、透明底水平居中且**纵向顶部对齐**（`.kpi` 用 `justify-content:flex-start`，防止单格底部说明换行导致同排其余格子下沉错位）、数字用 `29px` 粗衬线体 + `tabular-nums`；**量级词（万、亿）随主数字放大**（如 `3亿<small>元</small>`、`1万<small>+</small>`、`10亿<small>美元+</small>`），仅纯单位与符号（元、美元+、+、家、年、%）放入 `<small>`；`.kpi .n` 底部说明宜控制在单行（约 ≤12–14 字）；PC 端仅保留卡片间 3 根极淡竖线（`var(--line-2)`），≤680px 退为 2×2 极淡十字分隔；卡下配 `p.src-note` 交代口径。
3. **三类互不撞脸的提示块体系**（正式淘汰旧 `.callout.note` / `.callout.warn` / `.callout.danger` / `.callout.judge` / `.verdict` / `.watch-box`）：
   - **`.callout.key`（主线高光框，全篇锁死 4 处）**：仅用于 `01 一句话定位`、`03 商业模式小结`、`04 竞争判断`、`07 综合结论`；唯一保留 `4px` 左粗主色边 + 浅主色渐变底；`.lab` 为 `15px` 粗衬线体（`--accent-d`），**无边框、无左侧圆点**。
   - **`.tail-risk`（评分卡尾部风险披露栏）**：无左粗线；白底细框 + 顶部 `2px` 琥珀色条 + 浅暖底 `.tr-head` + `.tr-body`。
   - **`.aside`（轻旁注条）**：无左粗线、无重色底；浅灰底 `#f7f8f6` + 上下细线 + `13.5px` 灰字；单条用 `.aside-lab`，多条（含附录口径说明）用 `.aside-list`（`<span class="an">①</span><span>…</span>`）悬挂换行。
4. **行内标签 `.mark`**：严格锁死 **3 个枚举**——`事实`（`.mark.fact`）、`判断`（`.mark.judge`）、`风险`（`.mark.risk`），无边框柔和浅底微标签，仅放段首且去掉后上下文仍须自然连贯（废弃 `est` 及 `.badge`/`.tag-*`）。
5. **风险清单（改版 A1）**：`.rk-list > .rk-item`（`48px minmax(0,1fr)`），左轨为两位数衬线编号 + `8px` 等级圆点 + `2px` 同色竖带（`.rk-hi` 红 / `.rk-mid` 琥珀 / `.rk-lo` 灰）；**不加顶线与条目间分隔横线**（`.rk-list` 不设 `border-top`、`.rk-item` 不设 `border-bottom`，仅以左侧色带轨道与留白自然分段）；**`.rk-head` 纵向左对齐排布**（标题在上，影响等级与性质/时间胶囊在其正下方）；**条目内部严禁嵌套任何 `.callout`/`.note` 框**。
6. **其他结构化组件**：4 步价值链统一类名 `.chain`（废弃 `.flow`）；发展时间线统一类名 `.timeline`；三情景统一 `.scen > .scard.hi/.mid/.lo`；SWOT 与读者视角统一 2×2 `.swot` 与 `.readers`；`核心跟踪指标` 统一四列表格。

#### 评分卡：横条评分组件（评价节统一，2026-12-22 起，V1.1 修订）

「行业分析」公司分析报告的评价节**一律用横条评分组件 `.score`**，不用大段文字表、不用字母等级。每篇评价节只放 1 个 `.score`，位于 `<h3>评分卡</h3>` 下。六维固定权重（战略 15% / 场景护城河 20% / 合规与资质 20% / 盈利可见度 20% / 成长性 10% / 治理与透明度 15%）、打分尺度、合规特例与一因子一归属属撰写方法，见 skill `industry-analysis-report`；本文件只管版式与色系。

结构（每维一行，带权重列，末行综合）：

```html
<div class="score">
  <div class="srow has-wt"><div class="name">战略清晰度</div><div class="wt">15%</div><div class="bar"><span style="width:84%"></span></div><div class="val">4.2</div></div>
  <div class="srow has-wt"><div class="name">场景护城河</div><div class="wt">20%</div><div class="bar"><span class="mid" style="width:70%"></span></div><div class="val">3.5</div></div>
  <div class="srow has-wt"><div class="name">合规与资质</div><div class="wt">20%</div><div class="bar"><span class="mid" style="width:68%"></span></div><div class="val">3.4</div></div>
  <div class="srow has-wt"><div class="name">盈利可见度</div><div class="wt">20%</div><div class="bar"><span class="low" style="width:36%"></span></div><div class="val">1.8</div></div>
  <div class="srow has-wt"><div class="name">成长性</div><div class="wt">10%</div><div class="bar"><span class="mid" style="width:72%"></span></div><div class="val">3.6</div></div>
  <div class="srow has-wt"><div class="name">治理与透明度</div><div class="wt">15%</div><div class="bar"><span class="low" style="width:40%"></span></div><div class="val">2.0</div></div>
  <div class="srow total has-wt"><div class="name">综合（区间）</div><div class="wt">100%</div><div class="bar"><span style="width:60%"></span></div><div class="val">2.8–3.2</div></div>
</div>
```

色系搭配规则（全部从 `:root` 统一令牌派生，CSS 见附录 A）：

| 部件 | 取色 | 说明 |
|---|---|---|
| 轨道底 | `var(--line-2)` | 本篇浅线色，与页面底色同族 |
| 高分条（≥4.0） | `var(--accent)` 100% | 主色实心 |
| 中分条（3.0–3.9） | `.mid`，主色 `opacity:.45` | 主色降一档，不换色 |
| 低分条（<3.0） | `.low` → `var(--amber)` | 统一琥珀暖色 |
| 综合行底纹 | `var(--accent-l)` | 主色浅底，与 `.tagrow .tag` 同源 |

- 条长 = 得分 ÷ 5 × 100%（整数百分比）；综合行条长取区间中点，数值列写一位小数区间（en dash `–`），**不写两位小数精确总分**。
- 分档由作者按分数加类：≥4.0 不加类；3.0–3.9 加 `mid`；<3.0 加 `low`；综合行不加分档类。
- 公司分析报告统一带权重列（`class="srow has-wt"`）。固定权重为 15/20/20/20/10/15；合规特例篇（易宝、新国都）将其余五维等比归一为 18.75% / 25% / 25% / 12.5% / 18.75%，并在 `p.src-note` 注明「本综合分不含合规维度」，紧随其后放 `.tail-risk` 披露栏「特别说明 · 合规未纳入评分」（其余 6 维篇目同样用 `.tail-risk` 单列尾部风险）。
- **卡下精简纪律（V1.1 定型）**：各维度打分事实应有机融入 `01`–`06` 对应章节；评分卡下方只保留 `p.src-note` + **0~1 段简短「分数怎么读」** + `.tail-risk`，不再重复堆砌 5–6 段逐维评分依据。
- **改分联动自检（2026-12-30 起）**：修订报告调整任一维度分值时，必须同步完成四项联动——① 重算加权总分与综合区间；② 更新该行进度条 `width` 与分档类名（≥4.0 实心、3.0–3.9 `.mid`、<3.0 `.low`）及综合行进度条中点；③ 同步更新 `p.src-note` 与附录口径说明中的算式及区间；④ 清除改稿过程话术残留（如“原……合并为……”“权重降至……”等脚手架痕迹）。
- 验收：1440 / 390 两档评分卡不溢出；综合行底纹与分项对齐、条左右端点对齐；每条 `span` 的 width 与 `val` 数字对应；篇内只出现 1 个 `.score`。

#### 章节间距：由 `section{padding-top:64px}` 提供，**不用** `margin-bottom`

```css
section{padding-top:64px}   /* ← 正确：间距由本节内距提供 */
/* section{margin-bottom:72px; padding-top:0}  ← 错误：对「本节标题到上一块下边界」毫无作用 */
```

- `margin-bottom` 只推开**下一节**，不改变「本节标题距上方那条线」的距离，01 节会被压到只剩 10px；改成 `padding-top` 后，**每一节**的距离都一致。
- 数值取 **64px** 而不是 72px，因为 `.toc` 自带 `margin-bottom:8px`，**8 + 64 = 72** 才是模板量到的「线 → h2 盒顶」。
- `.sec-head` **不要再加 `padding-top`**（多 `2px` 会让实测变成 74px）。
- 验收见附录 B 六（`tools/secgap.py`，用法 `secgap.py <repo> <篇1.html> <篇2.html> …`，repo 用绝对路径）。

#### 字体栈与继承污染（外观一致的前提，比间距更容易漏）

1. **字体栈属站点规范，不属色系**——`--serif` / `--sans` 必须与模板完全相同：
   ```css
   --serif:"Noto Serif SC","Songti SC","Source Han Serif SC","Noto Serif CJK SC",STSong,SimSun,serif;
   --sans:"Noto Sans SC","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
   ```
2. **正文行高 `1.8` 的老稿不要改正文**：模板 `body` 是 `line-height:1.85`。若老稿正文是 1.8，只在 `.masthead` 与 `.toc` 上写 `line-height:1.85`，把差异限制在刊头区。
3. **全局 `p{letter-spacing:.005em}` 会遗传给 `.deck`**：`.deck` 必须显式 `margin:0; letter-spacing:normal`。

```css
/* 刊头 + 目录统一行高与字距，不动正文 */
.masthead{…; line-height:1.85}
.toc{…; line-height:1.85}
.deck{…; margin:0; letter-spacing:normal; padding-bottom:21px}
```

#### 间距链（墨迹到墨迹，1440px 实测，改版式后必须仍是这组数）

```
标题 → 导语        52 px
导语 → 分割线       29 px   ← 比带内松，把正文段和元信息带隔开
分割线 → 说明栏首行  20 px
说明栏 行间          20 px
说明栏末行 → 胶囊    20 px
胶囊 → 下分割线      21 px
```

这组数的来源（改一个就要重算另一个）：
- 上 52 = `h1 margin-bottom 40` + `h1` 行距余量 ≈ 13（52−40）
- 导语→线 29 = `.deck padding-bottom 21` + 行距余量 ≈ 8
- 线→说明栏 20 = `.report-meta padding-top 15` + 余量 ≈ 5
- 说明栏→胶囊 20 = `.tagrow padding-top 14` + 余量 ≈ 6
- 胶囊→线 21 = `.tagrow padding-bottom 20` + 边框 1

#### 响应式（断点顺序）

`@media(max-width:680px)` 单列块**必须**写在 `@media(max-width:880px)` 两列块之后，否则 2 列规则盖住单列，320px 直接横向溢出。断点与完整写法见附录 A CSS 末尾 `@media` 段。

### 9.4 目录（Contents）的列数规则

**全专区公司分析报告统一锁定 `3 列 × 3 行`（8～9 章，标题 ≤16 个汉字宽），不再维护 2 列长标题特例分支**，也不用 `auto-fit`（`repeat(auto-fit,minmax(200px,1fr))` 在 1440px 会摊成 4 列导致折行）。

`.wrap` 上限 `max-width:980px`、内距 32×2 → **内容宽最大 916px**。3 列下每条宽 286px、减去序号 22 + gap 10 后可用文字宽 254px（13.5px 下容 18.8 个汉字宽，纯汉字 16 字安全；半角字母/数字约 7.4px，「PayKKa 专题：第二曲线的真实成色」实占约 16 个汉字宽，全档 0 折行）：

```css
/* 全专区统一（8 章 / 9 章共用，断点 870px / 590px）*/
.toc-inner{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px 28px;padding-bottom:24px}
@media(max-width:870px){.toc-inner{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:590px){.toc-inner{grid-template-columns:minmax(0,1fr)}}
```

| 篇目 | 章节 | 列 × 行 | 断点 | 实测（2026-12-27） |
|---|---|---|---|---|
| 易宝 YeePay | 8 | 3 × 3（末行 2） | 870 / 590 | 16 档 0 折行 |
| 新国都 NEXGO | 9 | 3 × 3 | 870 / 590 | 16 档 0 折行 |
| UseePay | 9 | 3 × 3 | 870 / 590 | 16 档 0 折行 |
| Pagsmile | 8 | 3 × 3（末行 2） | 870 / 590 | 16 档 0 折行 |
| PayerMax | 8 | 3 × 3（末行 2） | 870 / 590 | 16 档 0 折行 |

> **4 列是陷阱**：内容宽上限 916px，4 列每条只能容 13 个汉字宽；一条折行会把同行所有 grid item 一起拉高，故 8 章一律走 3 列。

### 9.5 常见坑（都踩过）

其余已在新位置成文、不再重复：`@media` 顺序与响应式见 9.3 / 附录 A；目录折行与列数见 9.4 与附录 B 四；字体栈 / 行高 / 字距继承见 9.3「字体栈与继承污染」；间距链见附录 B 五；章节间距见 9.3 与附录 B 六；判断后置见 9.2 与附录 B 七。

1. **`.deck` 是 `<p>`**，全局 `p{margin-bottom:15px}` 会被继承 → 下方凭空多 15px，上下一对称就崩。必须显式 `margin:0`（字距继承同见 9.3）。
2. **`.report-meta span.wide` 用 `width:100%` 而不是 `flex:0 0 100%`**——后者配合 `white-space:nowrap` 会把容器顶破。
3. **别写 `grid-template-columns:repeat(4,auto)` + `nowrap`**：680–860px 下 4 列合计 700+px 会把 768px 档顶破；改用可换行 flex 基线 + 880px 2×2。
4. **`report-meta` 的上下两条线不要自己画两条**：上沿 `border-top`，下沿复用 `.masthead` 的 `border-bottom`，两条 1px 会叠成双线。
5. **`tag` 的边框色**是各篇色系的手工取值（易宝 `#cfeadb`、UseePay `#ffd4b8`、Pagsmile `#b8ebe0`、新国都 `#cfdfea`、PayerMax `#c7dcd3`），换色系时要单独调。
6. **`--accent*` 变量必须全篇统一与对比度分层**：不再保留 `--green*` / `--brand*` 等旧名；各篇主色 `--accent`（用于图形、竖线、进度条）由维护者单独拍板，确定或更换后必须同步派生加深安全色 `--accent-d`（用于白底/浅底强调文字，保证可读性）、浅底色 `--accent-l` 与 `.tag` 边框色，并回写本节第 5 条色值登记，不要混用未定义变量。
7. **`.tagrow .tag` 的作用域不能写宽**：刊头标签必须写 `.tagrow .tag`，禁止裸 `.tag` 污染正文。
8. **三类提示块不混用 + 风险条目禁嵌套**：主线高光框 `.callout.key` 全篇严格锁死 4 处，尾部风险用 `.tail-risk`，口径/核验旁注用 `.aside`；`06` 风险条目 `.rk-item` 内部**严禁嵌套任何 `.callout`/`.note` 框**（会与左侧色带形成双层叠框）。

### 9.6 手机端固定顶栏目录（Topbar TOC）

长文在窄屏阅读时，页面顶部常驻一条**横向章节条**：章节名精简到 ≤5 字，点一下快速定位；正文翻到哪里，目录条对应章节就高亮，并**自动横向滑到可视区**。用户 2026-12-19 认可此设计并定为规范（已落地：`analysis/jincheng-analysis.html` 金城银行）。

**适用范围**：≥8 章的长文新稿默认带；已落地六篇——金城银行（`analysis/jincheng-analysis.html`，原本就有，2026-12-19 优化）＋ 易宝 / UseePay / 新国都 / Pagsmile / PayerMax 五篇公司分析报告。新稿一律带；色系随本篇 `--accent-d`，导航底色取本篇页面底色 rgba。

#### 结构：顶栏里只有两块，**不要返回链接**

```html
<nav>
  <div class="nav-inner">
    <div class="nav-brand">Pagsmile <em>/</em> 公司分析报告</div>
    <div class="nav-links">
      <a href="#s1">公司速写</a>
      <a href="#s2">股权牌照</a>
      <!-- 公司分析报告固定 8 词 + 最多 1 个专题词 -->
    </div>
  </div>
</nav>
```

- **顶栏品牌文案按篇取，不能串用（2026-12-21 明确）**：`KCBE / 跨境战略调查` 是**金城银行（`analysis/jincheng-analysis.html`）专属**，只该篇使用，不得扩展到其他文章。其余公司分析报告篇统一写作「**企业英文名** `/` **公司分析报告**」，如 `YeePay / 公司分析报告`、`NEXGO / 公司分析报告`、`UseePay / 公司分析报告`、`Pagsmile / 公司分析报告`、`PayerMax / 公司分析报告`；斜杠用 `<em>` 着本篇 `--accent-d`。若遇到企业没有英文名等例外，一事一议再定。
- **顶栏最左侧不放「← 行业分析」返回入口**（用户 2026-12-19 明确去掉）。目录条占满可用宽度，已有刊头返回链接继续放在刊头。金城银行报告和「项目复盘」的中间户余额调整说明在文末提供分区返回链接，打印时隐藏。
- **公司分析报告标准短标签**：固定 8 词 `公司速写 / 股权牌照 / 商业模式 / 竞争位置 / 未来预期 / 风险清单 / 综合评价 / 附录` + 最多 1 个 2~4 字专题词（如 `PayKKa`、`客户口碑`）。
- 目录条里挂**全部章节**，窄屏放不下靠横向滑动；不要截断成「当前章节 + 下拉」。

#### CSS（颜色取本篇色系变量）

```css
nav{position:sticky;top:0;z-index:100;background:rgba(246,243,237,.92);
    backdrop-filter:saturate(140%) blur(10px);border-bottom:1px solid var(--line)}
/* .nav-inner 的 max-width / padding 与各篇 .wrap 保持一致（金城 1120/24；其余五篇 980/32；≤900 与 .wrap 同步收 22） */
.nav-inner{max-width:1120px;margin:0 auto;padding:0 24px;display:flex;align-items:center;gap:18px;height:56px}
.nav-brand{font-family:"Noto Serif SC",serif;font-weight:700;font-size:15px;letter-spacing:.06em;white-space:nowrap}
.nav-brand em{font-style:normal;color:var(--gold)}
/* 目录条：横向滚动但隐藏滚动条 */
.nav-links{display:flex;gap:2px;overflow-x:auto;scrollbar-width:none;flex:1}
.nav-links::-webkit-scrollbar{display:none}
.nav-links a{font-size:13px;color:var(--ink-2);text-decoration:none;border:0;padding:6px 9px;border-radius:5px;white-space:nowrap;transition:.2s}
.nav-links a:hover{background:#ece6da;color:var(--ink)}
/* active 字色取本篇纸色（金城 #f8f4ea；其余五篇用 var(--card)） */
.nav-links a.active{background:var(--ink);color:#f8f4ea}
@media (max-width:900px){ .nav-brand{display:none} }   /* 窄屏把整条让给目录 */
```

#### JS：高亮 + 自动横向滑动（缺一不可）

```js
var links = Array.prototype.slice.call(document.querySelectorAll('.nav-links a'));
var secs  = links.map(function(a){ return document.querySelector(a.getAttribute('href')); });
var strip = document.querySelector('.nav-links');
var cur = -1;
function revealChip(a){
  if (!strip || strip.scrollWidth <= strip.clientWidth + 1) return;   // 放得下就不滑
  var b = strip.getBoundingClientRect(), r = a.getBoundingClientRect();
  var max = strip.scrollWidth - strip.clientWidth;
  var left = strip.scrollLeft + (r.left - b.left) - (strip.clientWidth - r.width) / 2;
  left = Math.max(0, Math.min(max, left));                            // 首尾贴边 clamp
  if (strip.scrollTo) strip.scrollTo({left:left, behavior:'smooth'});
  else strip.scrollLeft = left;
}
function setActive(){
  var y = window.scrollY + 120;
  var idx = 0;
  for (var i = 0; i < secs.length; i++) if (secs[i] && secs[i].offsetTop <= y) idx = i;
  if (idx === cur) return;                                            // 只在切换时滑，不跟手动滑动打架
  cur = idx;
  links.forEach(function(a,i){ a.classList.toggle('active', i === idx); });
  if (links[idx]) revealChip(links[idx]);
}
window.addEventListener('scroll', setActive, {passive:true});
window.addEventListener('resize', function(){ if (cur >= 0 && links[cur]) revealChip(links[cur]); });
setActive();
```

#### 要点（踩过的）

1. **只高亮不滑动 = 用户投诉的那个 bug**：390 宽下 12 条目录条 `scrollWidth 797 / clientWidth 342`，正文滚到「风险矩阵」时高亮在第 9 条、早已滚出视区——用户只看到「没有高亮」。所以 `setActive` 切章时**必须**调 `revealChip`。
2. **居中而非最小可见**：`target = 当前 scrollLeft + (chip.left − strip.left) − (strip.clientWidth − chip.width)/2`；首尾用 `[0, max]` clamp（第 9 条以后即贴右端，仍完整可见）。实测 390：滚到 s5「组织与人才」时 stripLeft=179、条目在「129..212」正好居中（strip 中心 171）。
3. **`idx === cur` 早退**：不早退的话用户手指横滑目录条时，下一帧就被弹回当前章；`resize` 单独监听（转屏/改窗宽后重新居中当前条目）。
4. **放得下就别滑**：桌面 1440 目录条不溢出（`scrollWidth == clientWidth`），`revealChip` 直接 return，`scrollLeft` 恒 0。
5. **窄屏把品牌藏掉**（`≤900px .nav-brand{display:none}`）：省出 ~180px 给目录条；顶栏 56px 高 + 1px 底边框 = 57。
6. **`text-decoration:none` 必须显式写**（2026-12-19 踩坑）：金城篇有全局 `a{text-decoration:none}` 所以顶栏不出下划线；当时接入的四篇没有全局 `a` 重置，只写 `border:0` 时浏览器默认的下划线会透出来。`.nav-links a` 里 `text-decoration:none` 与 `border:0` 一起写死，不依赖全局重置。

#### 验收（headless 坑多，照这个做）

- 16 档溢出检查通过后，390 宽滚到 s0/s3/s5/s8/s9/s11/END：每次 `active` 条目**完整可见**（`chip.left−strip.left ≥ 0` 且 `chip.right−strip.left ≤ strip.clientWidth`），中间章节居中（左右余量 ≈ 相等），首尾贴边；回到顶部 `stripLeft` 回 0；1440 档 `scrollLeft` 恒 0。
- **虚拟时间（`--virtual-time-budget`）下窗口 `scroll` 事件派发不稳定**——同一脚本连跑两次可能一次成功一次不触发，别当成代码 bug；验证时 scroll 后手动 `w.dispatchEvent(new w.Event('scroll'))` 强制跑一次 `setActive`。
- **`scrollTo({behavior:'smooth'})` 的动画在虚拟时间下不推进**，`scrollLeft` 读出来一直 0：验收时把目录条的 `scrollTo` 临时换成即时落位（`this.scrollLeft = o.left`），或复制一份把 `smooth` 改成 `instant` 的副本测几何；别因此把实现改成 `instant`，真机要平滑。
- 截图验证高亮/滑动状态：iframe 包一份 `smooth→instant` 的副本，`load` 后 `w.scrollTo({top: section.offsetTop, behavior:'instant'})` 再 `dispatchEvent(scroll)`；Chrome headless 最小窗宽 500px，390 截图必须套 iframe。

### 9.7 改完必须验收

统一按附录 B「验收细则」逐项过：横向溢出、说明栏分档、计算样式逐项对比、目录不折行、间距链与章节间距、阅读流、手机端顶栏目录（9.6「验收」）、打印、记账。本机脚本见附录 C。

### 9.8 记账（改完别忘）

按 6.3「记录更新」两处一起写（`UPDATES.md` 台账 + `assets/creation-log.js` 创作指数），并在 `.workbuddy/memory/YYYY-MM-DD.md` 追加一条。同一天修订同一篇只续补台账「同日 HH:MM 修订」、不重复计创作指数。

---

**第四区 · 附录（查阅型内容，A～D）**

<a id="appA"></a>

## 附录 A 完整 CSS 参考（assets/header.css）

```css
/* ============================================================
   行业分析文章 · 刊头 + 目录 标准样式
   基准：liucong920914.github.io/analysis/yeepay-analysis.html
   用法：整段粘进目标文件 <style> 中，放在全局 p{} / a{} 规则之后。
   只需保证 :root 里有 --accent / --accent-d / --accent-l 三个变量。
   ⚠️ 不要改数值，只改三个色系变量的值。
   ⚠️ 若本篇正文 body 的 line-height 不是 1.85（老稿常见 1.8），
     不要改正文，给 .masthead 与 .toc 各加一句 line-height:1.85 即可。
   ============================================================ */

/* ---------- 刊头 ---------- */
.masthead{border-bottom:1px solid var(--line);padding:26px 0 0}

.doc-back{display:inline-block;margin-bottom:20px;font-size:12.5px;color:var(--muted);text-decoration:none;transition:color .15s}
.doc-back:hover{color:var(--accent-d)}

.mast-top{display:flex;justify-content:space-between;align-items:flex-start;gap:24px;flex-wrap:wrap}
.brandline{font-size:12px;letter-spacing:.22em;color:var(--muted);text-transform:uppercase}
.brandline b{color:var(--accent-d);font-weight:500}
.mast-date{font-size:12px;color:var(--muted);letter-spacing:.06em;text-align:right}
.mast-date span{display:block;color:var(--ink-2);letter-spacing:.02em;margin-top:4px;font-size:13px}

h1{
  font-family:"Noto Serif SC","Songti SC","Source Han Serif SC","Noto Serif CJK SC",STSong,SimSun,serif;
  font-weight:700;font-size:clamp(34px,5vw,52px);line-height:1.24;letter-spacing:.01em;
  margin:34px 0 40px;
}
h1 em{font-style:normal;color:var(--accent-d)}

/* .deck 是 <p>：全局 p{margin-bottom:15px} 与 p{letter-spacing:.005em} 都会传染，
   必须显式 margin:0 + letter-spacing:normal（后者算出来是 .0825px，逐项比对会 FAIL） */
.deck{font-size:16.5px;color:var(--ink-2);max-width:720px;line-height:1.9;margin:0;letter-spacing:normal;padding-bottom:21px}

/* ---------- 元信息带（说明栏）---------- */
/* 上分割线用自身 border-top；下分割线复用 .masthead 的 border-bottom，不要画两条 */
.report-meta{
  display:flex;flex-wrap:wrap;align-items:baseline;gap:9px 38px;
  font-size:12.5px;color:var(--ink-2);line-height:1.7;
  border-top:1px solid var(--line);padding:15px 0 0;
}
.report-meta span{white-space:nowrap;min-width:0}
.report-meta span.wide{width:100%}
.report-meta b{color:var(--muted);font-weight:400;margin-right:9px;font-size:11.5px;letter-spacing:.02em}

/* ---------- 标签行 ---------- */
/* 必须写成 .tagrow .tag 而不是裸 .tag，避免污染正文 */
.tagrow{display:flex;gap:8px;flex-wrap:wrap;padding:14px 0 20px}
.tagrow .tag{
  font-size:12px;letter-spacing:.04em;color:var(--accent-d);
  background:var(--accent-l);
  border:1px solid #cfeadb;  /* ← 各篇按色系手工取浅色：易宝 #cfeadb / UseePay #ffd4b8 / Pagsmile #b8ebe0 / 新国都 #cfdfea / PayerMax #c7dcd3 */
  padding:4px 11px;border-radius:2px;
}

/* ---------- 目录（全专区统一 3 列 × 3 行，8～9 章 ≤16 汉字宽）---------- */
.toc{margin:0 0 8px;padding:22px 0 0;border-bottom:1px solid var(--line)}
.toc-title{font-size:11px;letter-spacing:.2em;color:var(--muted);padding:30px 0 10px;text-transform:uppercase}
.toc-inner{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px 28px;padding-bottom:24px}
.toc a{display:flex;gap:10px;font-size:13.5px;color:var(--ink-2);text-decoration:none;padding:5px 0;transition:color .15s}
.toc a:hover{color:var(--accent-d)}
.toc a i{font-style:normal;color:var(--accent);font-size:11.5px;min-width:22px;font-weight:500}
@media(max-width:870px){.toc-inner{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:590px){.toc-inner{grid-template-columns:minmax(0,1fr)}}

/* ---------- 响应式（顺序不可颠倒）---------- */
/* 680~880px：四项放不进一行，改规整 2×2 */
@media(max-width:880px){
  .report-meta{display:grid;grid-template-columns:max-content max-content;column-gap:38px;row-gap:9px;align-items:baseline}
  .report-meta span.wide{grid-column:1/-1;width:auto}
}
/* ≤680px：收内距 + 刊头顶栏纵向左对齐 + 说明栏退回单列。必须写在 880px 那块之后！ */
@media(max-width:680px){
  .wrap{padding:0 22px 80px}
  .mast-top{flex-direction:column}
  .mast-date{text-align:left}
  .report-meta{grid-template-columns:minmax(0,1fr);row-gap:7px}
  .report-meta span{white-space:normal}
  .report-meta span.wide{grid-column:auto;width:auto}
}

/* ---------- 正文标准组件（V1.1 定型，2026-12-27 起）---------- */
/* 章节编号 .sec-num 响应式字号 */
.sec-num{font-size:clamp(16px,2vw,18px);font-weight:600;letter-spacing:.10em;color:var(--accent-d)}

/* h3 左侧主色小竖线（全专区无数字编号） */
h3{font-family:var(--serif);font-weight:700;font-size:18px;margin:38px 0 12px;color:var(--ink);letter-spacing:.01em;display:flex;align-items:center;gap:10px}
h3::before{content:"";display:block;width:3px;height:15px;background:var(--accent);flex:0 0 auto;border-radius:1px}

/* 4 格透明底 KPI 卡（水平居中 + 顶部对齐；PC 极淡三竖线 / 手机 2×2 十字分隔） */
.kpi-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin:18px 0 12px}
.kpi{background:transparent;padding:18px 14px 16px;text-align:center;display:flex;flex-direction:column;justify-content:flex-start;align-items:center;border-right:1px solid var(--line-2)}
.kpi:last-child{border-right:none}
.kpi .v{font-family:var(--serif);font-size:29px;font-weight:700;line-height:1.2;letter-spacing:-.01em;font-variant-numeric:tabular-nums}
.kpi .v small{font-size:13px;font-weight:500;color:var(--muted);margin-left:3px;letter-spacing:0}
.kpi .k{font-size:12px;color:var(--muted);letter-spacing:.03em;margin-top:8px;line-height:1.5}
.kpi .n{font-size:11px;color:var(--accent-d);margin-top:4px;line-height:1.45}
@media(max-width:680px){
  .kpi-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .kpi:nth-child(2n){border-right:none}
  .kpi:nth-child(-n+2){border-bottom:1px solid var(--line-2)}
  .kpi .v{font-size:24px}
}

/* 三类互不撞脸的提示块体系 */
.callout.key{border-left:4px solid var(--accent);background:linear-gradient(135deg,var(--accent-l) 0%,#ffffff 100%);border-top:1px solid var(--line);border-right:1px solid var(--line);border-bottom:1px solid var(--line);padding:22px 26px;margin:28px 0;box-shadow:0 2px 10px rgba(16,26,38,.04)}
.callout.key .lab{font-family:var(--serif);font-size:15px;font-weight:700;letter-spacing:.06em;color:var(--accent-d);margin-bottom:10px;line-height:1.4}
.callout.key p{margin:0;font-size:15px;line-height:1.9;color:var(--ink)}

.tail-risk{margin:18px 0 28px;background:var(--card);border:1px solid #e6d5b3;border-top:2px solid var(--amber);border-radius:2px;overflow:hidden}
.tail-risk .tr-head{background:var(--amber-l);padding:9px 18px;font-size:12.5px;font-weight:600;letter-spacing:.08em;color:var(--amber);border-bottom:1px solid #efe3c8}
.tail-risk .tr-body{padding:14px 18px}
.tail-risk .tr-body p{font-size:13.5px;line-height:1.85;color:var(--ink-2);margin-bottom:10px}
.tail-risk .tr-body p:last-child{margin-bottom:0}

.aside{margin:14px 0 18px;padding:12px 16px;background:#f7f8f6;border-top:1px solid var(--line);border-bottom:1px solid var(--line);font-size:13.5px;line-height:1.85;color:#4a5564}
.aside b{color:var(--ink-2);font-weight:600}
.aside-lab{display:inline-block;font-size:12px;font-weight:600;color:var(--muted);letter-spacing:.04em;margin-right:8px;padding-right:8px;border-right:1px solid var(--line)}
.aside p{font-size:13.5px;line-height:1.85;color:#4a5564;margin:0}
.aside-list{list-style:none;margin:0;padding:0}
.aside-list li{display:grid;grid-template-columns:20px minmax(0,1fr);gap:6px;margin-bottom:7px}
.aside-list li:last-child{margin-bottom:0}
.aside-list .an{color:var(--muted);font-weight:500}

/* 行内标签 .mark（锁死 3 枚举 + 无边框轻量化） */
.mark{display:inline-block;font-size:11px;font-weight:500;letter-spacing:.04em;padding:0 6px;line-height:1.65;border-radius:3px;vertical-align:1px;margin-right:7px;white-space:nowrap}
.mark.fact{color:var(--accent-d);background:var(--accent-l)}
.mark.judge{color:var(--blue);background:var(--blue-l)}
.mark.risk{color:var(--red);background:var(--red-l)}

/* 4 步价值链 .chain / 评分卡 .score / 三情景 .scen */
.chain{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin:26px 0 10px;border:1px solid var(--line);background:#fff}
.chain .node{padding:20px 18px;position:relative}
.chain .node + .node{border-left:1px solid var(--line)}
@media(max-width:720px){.chain{grid-template-columns:minmax(0,1fr)}.chain .node + .node{border-left:none;border-top:1px solid var(--line)}}

.score{--sc-main:var(--accent);--sc-low:var(--amber);--sc-track:var(--line-2);--sc-tint:var(--accent-l);margin:18px 0 10px;border-top:1px solid var(--line)}
.srow{display:grid;grid-template-columns:128px minmax(0,1fr) 64px;gap:16px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line-2)}
.srow .name{font-size:13.5px;color:var(--ink)}
.srow .bar{height:6px;background:var(--sc-track);position:relative;overflow:hidden}
.srow .bar span{position:absolute;left:0;top:0;bottom:0;background:var(--sc-main)}
.srow .bar span.mid{opacity:.45}
.srow .bar span.low{background:var(--sc-low)}
.srow .val{text-align:right;font-size:13px;font-variant-numeric:tabular-nums;color:var(--ink-2)}
.srow.total{border-top:1px solid var(--line);border-bottom:none;background:var(--sc-tint);margin:0 -10px;padding:12px 10px}
.srow.total .name,.srow.total .val{font-weight:600;color:var(--ink)}
.srow.has-wt{grid-template-columns:128px 54px minmax(0,1fr) 64px}
.srow .wt{font-size:11.5px;color:var(--muted);font-variant-numeric:tabular-nums;text-align:right}
@media(max-width:560px){.srow{grid-template-columns:96px minmax(0,1fr) 52px;gap:10px}.srow.has-wt{grid-template-columns:88px 46px minmax(0,1fr) 56px;gap:8px}}

.scen{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:24px 0 10px}
.scard{background:#fff;border:1px solid var(--line);padding:20px 18px;position:relative}
.scard.hi{border-top:3px solid var(--accent)}
.scard.mid{border-top:3px solid #c9cdc5}
.scard.lo{border-top:3px solid var(--amber)}
@media(max-width:720px){.scen{grid-template-columns:minmax(0,1fr)}}

/* 风险清单（改版 A1 左侧轨道 + 纵向 .rk-head，无顶线与条目间横线） */
.rk-list{margin:20px 0 26px}
.rk-item{display:grid;grid-template-columns:48px minmax(0,1fr);gap:16px;padding:22px 0}
.rk-rail{display:flex;flex-direction:column;align-items:center;padding-top:2px}
.rk-num{font-family:var(--serif);font-size:23px;font-weight:700;line-height:1;color:var(--muted);font-variant-numeric:tabular-nums}
.rk-dot{width:8px;height:8px;border-radius:50%;margin:10px 0 8px;flex-shrink:0}
.rk-line{width:2px;flex:1;border-radius:2px;min-height:24px}
.rk-hi .rk-dot,.rk-hi .rk-line{background:var(--red)}
.rk-hi .rk-lvl{background:var(--red-l);color:var(--red)}
.rk-mid .rk-dot,.rk-mid .rk-line{background:var(--amber)}
.rk-mid .rk-lvl{background:var(--amber-l);color:var(--amber)}
.rk-lo .rk-dot{background:var(--muted)}
.rk-lo .rk-line{background:var(--line)}
.rk-lo .rk-lvl{background:var(--line-2);color:var(--muted)}
.rk-head{display:flex;flex-direction:column;align-items:flex-start;gap:6px;margin-bottom:12px}
.rk-title{margin:0;font-family:var(--serif);font-size:18px;font-weight:600;color:var(--ink);line-height:1.45}
.rk-tags{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.rk-pill{display:inline-block;font-size:11px;font-weight:500;padding:2px 8px;border-radius:2px;line-height:1.45;white-space:nowrap}
.rk-meta{background:var(--line-2);color:var(--muted)}

/* SWOT 与读者视角（2×2） */
.swot,.readers{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:20px 0 16px}
.sw{background:var(--card);border:1px solid var(--line);padding:18px 20px}
.sw.s{border-top:3px solid var(--accent)} .sw.s h4{color:var(--accent)}
.sw.w{border-top:3px solid var(--amber)}  .sw.w h4{color:var(--amber)}
.sw.o{border-top:3px solid var(--blue)}   .sw.o h4{color:var(--blue)}
.sw.t{border-top:3px solid var(--red)}    .sw.t h4{color:var(--red)}
.readers .r{background:var(--card);border:1px solid var(--line);border-top:2px solid var(--accent);padding:18px 20px}
@media(max-width:680px){
  .rk-item{grid-template-columns:minmax(0,1fr);gap:8px;padding:18px 0}
  .rk-rail{flex-direction:row;gap:8px;align-items:center;padding-top:0}
  .rk-num{font-size:18px}
  .rk-dot{margin:0}
  .rk-line{height:2px;width:auto;min-height:0;flex:1}
  .swot,.readers{grid-template-columns:minmax(0,1fr)}
}

/* 正文引用上标与附录锚点高亮（2026-12-30 统一） */
sup{font-size:10.5px;color:var(--accent-d);font-weight:500;padding:0 1px;line-height:0}
sup a{color:inherit;text-decoration:none}
sup a:hover{text-decoration:underline}
.refs li{scroll-margin-top:64px}
.refs li:target{background:var(--accent-l);border-radius:2px}

/* ---------- 打印 ---------- */
@media print{
  nav,.doc-back,.toc{display:none}
  body{background:#fff}
  section{padding-top:32px;page-break-inside:auto}
  h2,h3{page-break-after:avoid}
  .kpi-grid,.chain,.tablewrap,.scen,.scard,.callout.key,.tail-risk,.aside,.rk-item,.score,.sw,.readers .r{page-break-inside:avoid;break-inside:avoid}
}
```

<a id="appB"></a>

## 附录 B 验收细则（references/acceptance.md）

改完「行业分析」文章的刊头 / 目录后，逐项过一遍，任何一项不过都不要交付。规则正文在各自小节，本条只写验收做法。

### 一、横向溢出（最重要）

站点接受标准：**只能有页面内元素的容器内滚动，不能有页面级横向滚动**。判定等价于：

```js
document.scrollingElement.scrollWidth <= document.scrollingElement.clientWidth
```

宽度档位同第三节（320…1440 共 16 档）：前 6 档是主流手机，`744` 是 iPad mini 竖屏，`768` 是 iPad 竖屏（最容易出事的一档，4 列说明栏在这附近顶破），`860` 是临界，其余是平板与桌面。

##### 排查手法

若某档 `ov > 0`，别猜，按此顺序定位：

1. 遍历 `body *`，取 `getBoundingClientRect().right` 最大的元素——但它可能是表格。
2. **排除滚动容器内的元素**：向上找祖先，若任一祖先 `overflowX` 是 `auto/scroll/hidden`，跳过。`.tablewrap` 有 `overflow-x:auto`，表格宽 593px 在 320px 下超宽是正常的。
3. 剩下还超的就是真凶。历史案例：`span.wide` 在 320px 下 `right=425`（`cw=320`）——因为 880px 的两列网格规则盖住了 680px 的单列规则。

##### 一个易踩的检测陷阱

Chrome headless 存在最小窗口宽度限制。测窄屏时用固定宽度的 iframe，探针用 `--hide-scrollbars` 去掉桌面滚动条占宽。输出首列是设定宽度，`cw` 是页面实际可用宽度，`sw` 是页面内容宽度。每页应收齐 16 档结果。

### 二、说明栏（`.report-meta`）的分档行为

| 视口 | 期望 |
|---|---|
| > 880px | `display:flex`，`.wide` 独占一行，另 4 项共占一行 |
| > 680px 且 ≤ 880px | `display:grid`，`.wide` 跨两列，另 4 项排成 2×2 |
| ≤ 680px | 单列，5 行 |

按 `.report-meta` 直接子元素的 `getBoundingClientRect().top` 分行，检查每行项数。中档的两组各有两项，且左右起点分别对齐。标准 `.masthead` 缺少说明栏视为失败，金城银行等没有该组件的页面标记「不适用」。

### 三、计算样式逐项对比模板

将下面 15 个选择器的 14 个属性与 `yeepay-analysis.html` 逐项比对。

- 选择器：`.masthead` `.doc-back` `.brandline` `.mast-date` `h1` `.deck` `.report-meta` `.report-meta b` `.tagrow` `.tag` `.toc` `.toc-title` `.toc-inner` `.toc a` `.toc a i`
- 属性：`fontFamily` `fontSize` `fontWeight` `lineHeight` `letterSpacing` `margin` `padding` `borderTopWidth` `borderBottomWidth` `display` `gap` `maxWidth` `color` `textTransform`

**只允许 `color` 类属性不同**（各篇色系不同是设计）；其余必须 100% 相同。`.toc-inner` 的 `gridTemplateColumns` 允许不同（章节数不同），但要在报告里说明。

### 四、目录标题不折行（列数规则见 9.4）

使用 `Range.getClientRects()` 测量目录项的文字框，跳过序号 `<i>`。文字框分布在不相交的垂直范围时判为折行。同一行其他目录项会被 Grid 拉高，需按各项文字的位置判断。

正文目录检查覆盖全部 16 档。标准 `.masthead` 缺少 `.toc-inner` 或目录为空时视为失败；所有公司分析报告须在全部 16 档实现 0 折行（已取消原 Pagsmile 320px 例外）。金城银行等采用其他目录形态的页面标记「不适用」。

### 五、间距链复测（规则与 6 个墨迹值见 9.3「间距链」）

跑 `tools/gaps.py <repo> <模板.html> <目标.html>`，比 12 个量（其中 9 个是墨迹/盒间距，差值应全为 0）：

```
doc-back底→mast-top顶   20
h1顶−mast-top底          34
deck顶−h1底              40
report-meta顶−deck底      0   （padding-top 15 撑出视觉 20）
tagrow顶−report-meta底    0
masthead底−tagrow底       1
toc顶−masthead底          0
toc-inner顶−toc-title底   0
toc底−toc-inner底         1
masthead 总高        576.6   （1440px，h1 单行/双行会变）
toc 总高             219.3   （8～9 章 3 列 3 行）
```

标签胶囊不一定是绿色——各篇色系不同。

### 六、章节间距复测（规则与原因见 9.3「章节间距」）

跑 `tools/secgap.py <repo> <篇1.html> <篇2.html> …`（**repo 用绝对路径**，文件名不带 `analysis/` 前缀，脚本自动拼），五篇应全部一致：

| 篇目 | toc 下边界 | section 顶 | sec-head 顶 | h2 盒顶 | 线→h2 盒顶 | paddingTop | marginBottom |
|---|---|---|---|---|---|---|---|
| `yeepay-analysis.html` | 852.9 | 860.9 | 924.9 | 924.9 | 72 | 64px | 0px |
| `useepay-analysis.html` | 884.2 | 892.2 | 956.2 | 956.2 | 72 | 64px | 0px |
| `nexgo-analysis.html` | 852.9 | 860.9 | 924.9 | 924.9 | 72 | 64px | 0px |
| `pagsmile-analysis.html` | 890.8 | 898.8 | 962.8 | 962.8 | 72 | 64px | 0px |
| `payermax-analysis.html` | 884.2 | 892.2 | 956.2 | 956.2 | 72 | 64px | 0px |

前四列绝对值随刊头内容（h1 行数、标签条等）修订而变，**验收只看后三列**：线→h2 盒顶 = 72、paddingTop = 64px、marginBottom = 0px。金城篇（`jincheng-analysis.html`）无正文 `.toc` 目录块（导航为顶栏章节条），本脚本不适用，其章节间距随自身原设计。

若量到 74 检查 `.sec-head` 是否多了 `padding-top:2px`；若量到 10 检查 `section` 是否写成了 `margin-bottom:72px`。

### 七、阅读流（规则见 9.2「判断后置」）

01 节里不许出现总结性判断。对 `section#s1` 正文做文本扫描：

```python
# 抽 section#s1 纯文本，搜这些词；命中即疑似错位
bad = ['核心判断','综合结论','我们给它的定位','资产优质','结构脆弱','好资产','估值','IPO','护城河']
```

允许留在 `01` 的「判断性但属事实」的词：口径核对与事实反差描述。

正确形态：

| 位置 | 放什么 |
|---|---|
| `01` 开篇速写 + 4 格 `.kpi-grid` | **客观事实**：成立背景、核心数据与口径说明（不提前下好坏定性） |
| `01` `.callout.key`「一句话定位」 | 只讲「它是什么」、站在产业链哪一层；不讲「它好不好」 |
| `07`/`08` 开篇 `.callout.key`「综合结论」 | 总结性价值判断：好坏、定位、未来关键约束 |
| 评分卡下方 | `p.src-note` + `0~1` 段简短「分数怎么读」+ `.tail-risk`（不堆砌逐维长段复述） |

### 八、手机端固定顶栏目录（带此模块的篇章）

按 9.6「验收」执行（iframe 390×800 逐章滚动，`active` 条目完整可见且居中、首尾贴边、1440 档不滑、headless 下手动派发 `scroll` 与即时落位副本测几何）。

### 九、print

`--print-to-pdf` 生成 PDF，确认：顶栏 `nav`、`← 行业分析` 返回链接、`Contents` 目录块不出现；元信息带的两个分割线正常显示；`.kpi-grid` / `.chain` / `.scen` / `.rk-item` / `.score` / `.tail-risk` / `.sw` / `.readers .r` / `.callout.key` 具备 `break-inside: avoid`。

### 十、正文组件与结构自检（V1.1 新增）

1. **提示块与标签**：`.callout.key` 全篇恰好 4 处（`一句话定位` / `商业模式小结` / `竞争判断` / `综合结论`），且无旧版 `.watch-box` / `.verdict` / `.callout.warn` 残留；`.mark` 仅限 `fact` / `judge` / `risk` 三枚举。
2. **风险清单**：全部采用 `.rk-list > .rk-item` + 纵向 `.rk-head`，条目内部零嵌套 `.callout` / `.note` 框。
3. **综合评价章与评分卡联动**：按 `综合结论 → 评分卡 → 具体评价 → SWOT 一览 → 对不同读者的含义 → 核心跟踪指标（四列表格）` 顺序排布，表下无长 `.tfoot`；改分后复算加权总分与区间、同步进度条 `width` 与分档类（`.mid`/`.low`）及附录口径，且无改稿过程话术残留。
4. **附录与引用闭环**：`<section class="appendix">` 收入 `.toc`，标题为 `附录：口径说明与引用材料`，顺序为「先 `.aside-list` 口径说明，后纯文本不可点击 URL 引用清单」，文末带两行语义化 `<footer>`；正文上标统一为 `<sup><a href="#rN">[N]</a></sup>`（同组无逗号且升序），附录 `<ol class="refs">` 按正文首次出现顺序编排 `id="r1"`–`id="rN"`，与正文 100% 闭环且外部 URL 为纯文本（0 个 `<a>`）。
5. **关键数据卡对齐与量级**：`.kpi` 采用 `justify-content:flex-start` 顶部对齐；量级词（万、亿）留在大号主数字内，纯单位与符号放 `<small>`；`.kpi .n` 在常规视口下保持单行不折行。
6. **表格对齐与列宽**：表格内容（含数值列）默认左对齐、单元格纵向居中；桌面端（`≥901px`）各表列宽分配合理、无相邻列挤压或单元格溢出，窄屏退回 `.tablewrap` 容器内横向滚动。

### 十一、记账

按 6.3「记录更新」与 9.8「记账」执行。

<a id="appC"></a>

## 附录 C 本机验收脚本

脚本位于仓库 `tools/` 目录（远程 Agent 读本文件即可按上文验收细则逐项核对，不依赖脚本）：

| 脚本 | 用法 | 作用 |
|---|---|---|
| `probe.py` | `python3 probe.py <目标.html> [--template <模板.html>]` | 逐档列出设定宽度、实际可用宽度、页面溢出、适用的说明栏和正文目录结果。带 `--template` 时加做 15 个选择器 × 14 个属性的计算样式比对 |
| `gaps.py` | `python3 gaps.py <repo> <模板.html> <目标.html>` | 刊头 12 项垂直间距（差值应全为 0） |
| `secgap.py` | `python3 secgap.py <repo> <篇1.html> <篇2.html> …` | 章节间距（线→h2 盒顶 = 72 / paddingTop 64px / marginBottom 0px） |
| `embed_design_images.py` | `python tools/embed_design_images.py embed` / `verify` / `extract <篇.html> --out <目录>` | 「系统设计」六篇配图 base64 内嵌（sha256 往返校验、幂等）、复核（data URI 数量 / WebP 头 / `src="img/` 残留）与按序导出（见第五节）；纯 Python 标准库，不依赖浏览器 |

`probe.py` 可直接使用本机 Windows 上的 Chrome 或 Edge、macOS 上的 Chrome 或 Chromium，以及 PATH 中的兼容浏览器。使用定宽 iframe 测量，浏览器不会为垂直滚动条预留宽度。通过返回 `0`。缺档、浏览器错误或任一适用验收项失败返回非零，逐档输出原因。已有例外和不适用项会在结果中标明。

`gaps.py` 和 `secgap.py` 按原有方式探测本机 Chrome，常用路径见各自脚本。

**验收注意事项**：

- headless 环境的 `scroll` 事件派发不稳定、`smooth` 动画不推进，以及 390 宽截图须套 iframe，见 9.6「验收」与附录 B 一；页面级溢出判定同附录 B 一。
- 改动若只是**替换静态资源或图标、不改布局尺寸**（如侧栏 SVG 换图），可只做 390 / 1440 截图目视 + 结构确认，不必重跑 16 档；**动了 CSS 布局、字号、内距、导航结构必须重跑 16 档**。

<a id="appD"></a>

## 附录 D 变更记录

- **2026-12-19**：从 `README.md` 拆出全部配置细节新建 `CONFIG.md`；并入「行业分析」HTML 格式规范全文（含完整 CSS 参考与验收细则）；`README.md` 改写为面向访客的简介（初衷 / 内容 / 使用）。
- 本次迁移时顺手统一口径：窄屏溢出验收由旧 README 的 6 档（320~430）统一为全站 16 档（320~1440，见第三节）；补齐「禁止外部字体 CDN」「审核交付」等既有约定。
- **2026-12-19（续）**：`项目复盘` 分区收录首篇《中间户余额调整方案与验证结果说明》（`review/intermediate-account-review.html`，原 v3.8 独立稿）。该篇自带**胶囊式** sticky 顶栏目录（与第五节「品牌 + 文本目录条」不同，保持自身设计），入库只做手机端适配：≤640 收紧胶囊条与字号、章节条精简 ≤5 字、spy 重写为标准 revealChip（bbox 居中 / 首尾 clamp / `idx===cur` 早退 / resize 重新居中）。
- **2026-12-19（三）**：新增「知识库」门户页 `knowledge/index.html`（方案 A）：页头「3 个分区 · 9 篇」→ 创作指数热力图 → 三张分区卡（各显最近 3 条 + 底部 `.card-more`「查看全部 N 篇 →」）→ 跨分区「最近更新」5 条（带 `.cat` 灰色分区徽标）。侧栏「知识库」由分组标题 `.nav-parent` 升级为可点一级条目（`.nav-item.top`，计数 9；门户页自身为 active），其余页面（首页 + analysis/design/review/reports）同步改造；首页「知识库」板块标题改为链接进门户页；`window.CREATION_LOG` 从首页内联抽到 `assets/creation-log.js`，首页与门户页共用；`layout.css` 新增 `.card-more` 与 `.cat` 两个小类（`.nav-parent` 规则保留、当前无页面使用）。验收：门户页与首页 16 档溢出全 0、四目录页 390/1440 溢出 0、热力图 371 格 6 天着色正常（跨分区「最近更新」与 `.cat` 同日「（四）」移除）。
- **2026-12-19（四）**：知识库门户页去掉「最近更新」板块（连同 `layout.css` 的 `.cat` 规则一并删除）；首页手机端顶部栏隐藏知识库分区子链接（`<body class="home">` + `@media (max-width:880px)` 的 `.home .nav-item.child{display:none}`），只留 主页 / 跨境行业动态 / 知识库（「首页」限定于同日「（五）」放开为全站手机端）。
- **2026-12-19（五）**：手机端顶部栏隐藏知识库分区子链接放开为全站所有页面：去掉 `.home` 限定与 `index.html` 的 `<body class="home">`，改为 `@media (max-width:880px)` 的 `.nav-item.child{display:none}`；分区页（analysis/design/review，子项 active）在手机端用 `body:has(.nav-item.child.active) .side-nav .nav-item.top[href*="knowledge"]` 把高亮让给一级「知识库」。
- **2026-12-19（六）**：侧栏三个导航图标重设计并全站替换：主页 → 工作台、跨境行业动态 → 简报页、知识库 → 书架竖排（规格不变：15px / viewBox 24 / 1.7 线宽 / 圆头圆角 / `currentColor`），6 个带侧栏页面各 3 处共 18 处同步更换。
- **2026-12-19（七）**：把本轮沉淀的规则补进本文件——第二节补侧栏图标规格与「6 页各一份须同步替换」、第四节补两种顶栏形态（行业分析 Topbar TOC vs 项目复盘胶囊顶栏，导入文档保留原设计）、第五节补语义提交/临时文件清理/文档分工、第六节补门户页结构固定与 `getBoundingClientRect` 居中坑、第十节补 headless 验收注意事项；顺带修正目录第八节标题与正文不一致；清理任务目录临时文件。
- **2026-12-19（八）**：格式规范验收脚本迁入仓库 `tools/`（`probe.py` / `gaps.py` / `secgap.py`），第十节脚本路径与第一章文件树同步更新。
- **2026-12-19（九）**：「行业分析」表格单元格统一纵向居中：第九节硬规则增至四条（新增第 4 条 `th, td { vertical-align:middle }`，不用 `top`），第二节补「表格：单元格纵向居中」小节；现有五篇（金城原即 `middle`，UseePay / 新国都 / 易宝 / Pagsmile 由 `top` 改为 `middle`，`th` 亦补 `vertical-align:middle`）。
- **2026-12-19（十）**：`design/payment-accounting-design.html`（账务系统篇）手机端阅读优化：≤1080px 隐藏左侧目录、去掉顶栏「目录」按钮与全屏面板逻辑（`.btn-toc` / `.side.open` / `body.toc-open`），改为正文上方默认收起的 `<details class="toc-m">` 折叠目录（`目录 · 21 条 ⌄`，样式对齐对账系统篇）；scroll spy 同步高亮折叠块内目录；第六节补交互约定。
- **2026-12-20（一）**：`design/` 分区收录第 3 篇《支付路由系统设计入门》（`design/payment-routing-design.html`，houbb 2020 原文存档）：8 张内嵌 base64 图解码为 `design/img/routing-fig01~08.webp`（PNG 源无损、JPEG 源质量 92），沿用原独立设计（sticky 顶栏 + 左侧目录 27 条 + ≤1080 折叠目录 + 进度条 + 灯箱），顶栏左侧补「← 系统设计」返回入口、标题补 `scroll-margin-top:76px`；顶栏去掉品牌前的圆形 `.dot` 符号，PC 端（`@media (min-width:681px)`）隐藏 `.brand` 标题只留返回入口、手机端保留标题文字；同步 `design/index.html`、首页、知识库门户与 6 页侧栏计数（系统设计 3、知识库 10）。
- **2026-12-20（二）**：路由篇手机端顶栏标题改为**页面划到下方后淡入**：`.brand` 默认 `opacity:0`、加 `body.title-in` 时淡入，`onScroll` 按刊头 `h1` 的 `getBoundingClientRect().bottom <= 56` 切换（初始在顶部手机端只显示「← 系统设计」，与对账 / 账务篇「滚过刊头才出现标题」一致）；把「系统设计」专区三篇的顶栏规则提炼为第六节「系统设计专区顶栏规范」（结构 / 标题滚动淡入两种写法 / PC 与手机端差异 / 锚点让位 / 打印 / 新增适配步骤 / 验收）。
- **2026-12-20（三）**：`design/` 分区收录第 4 篇《账务系统设计详解》（`design/accounting-system-detail.html`，RookieCyliner 2025-06-19 腾讯云社区长文存档，10 章约 3.6 万字）：116 张内嵌 base64 WebP 原样解码为 `design/img/accounting-detail-fig01~116.webp`（2.8MB，HTML 3.66MB → 142KB）；按第六节「系统设计专区顶栏规范」适配——补「← 系统设计」返回入口、去圆点/offline、标题默认隐藏滚过 `h1` 后 `body.title-in` 淡入（手机端）、PC ≥681px 隐藏标题，按用户要求将右上角字号（A－/A＋）与主题切换按钮连同明暗主题 / 字号记忆功能整块移除（该篇特有，不写入通用规范）；折叠目录点条目改「收起 + 双 rAF + instant scrollIntoView + replaceState」；文末原文 URL 加 `word-break:break-all` 修 320/360 溢出；同步 4 篇目录页、首页、知识库门户（11 篇）与 6 页侧栏计数（知识库 11、系统设计 4）、UPDATES / creation-log / README；另新增第六节「系统设计专区 · 本文点评区块」通用组件（`aside.editor-note`，置于 SOURCE 之后、按篇可选），并在该篇落地。
- **2026-12-20（四）**：区分「系统设计」专区两套标题并全站更新——**原始标题**回归刊头 `<h1>`，SOURCE / 文末出处补「原文标题：《…》」（对账篇 `h1` 还原为《美团配送资金安全治理之对账体系建设》、详解账务篇 `h1` 还原为《账务系统》，路由篇 / 账务入门篇 `h1` 原已一致）；**专区标题**调整为：账务入门篇《图解账务系统设计入门》、对账篇《对账系统设计入门》、路由篇《支付路由系统设计入门》、详解账务篇《账务系统设计详解》，同步各篇 `<title>`、顶栏滚动标题、`.article-foot` 左侧、`design/index.html`、首页与知识库门户条目及 `data-title`、`assets/creation-log.js`、`UPDATES.md`、`README.md`；第六节新增「「系统设计」专区 · 标题规范（原始标题 / 专区标题）」。
- **2026-12-20（五）**：第六节新增「「系统设计」专区 · 文末出处区块（SOURCE 卡片 + 署名条）」与「「系统设计」专区 · 手机端折叠目录样式（路由篇同款）」；对账篇、账务入门篇文末按新规范替换旧 `footer.end` / `footer.foot`（含统计行）为 `.source` + `.article-foot`；两篇手机端目录改为路由篇同款（summary 仅「目录」+ 主色＋/－，无条数与箭头，展开列表样式对齐）；四篇统一；`design/accounting-system-detail.html` 灯箱按站点窄屏方案补齐（≤680px 默认 `.lb-fit` 适配屏宽 → 轻点 `.lb-full` 1:1 原像素 → 触摸拖动平移 → 轻点返回；提示条同步两态；空白 / Esc 关闭）。
- 约定：后续新增标准、踩坑、注意事项，补进本文件对应章节并在本节续记一行。
- **2026-12-20（六）**：第六节新增「「系统设计」专区 · 正文背景色（四篇通用）」——四篇统一 `#faf8f4`，正文直接铺在页面底色上不套白卡，白色只作辅助区块底；对账篇、账务入门篇按此去掉 `article` 白色卡片（背景 / 边框 / 圆角 / 阴影 / 内距），刊头与正文左对齐、正文列宽上限 760 / 800，`.source` 改 `var(--card)`；详解账务 `--bg` 由 `#fbfaf7` 对齐为 `#faf8f4`（含 `--bg-glass`）；入门篇 `--paper` 由 `#fbfaf8` 对齐为 `#faf8f4`（含顶栏与 `.toc-fade` 的 rgba）；《图解账务系统设计入门》删去正文首图「图 1」（`img/accounting-fig01.webp`，文件同时删除）；同步折叠目录 CSS 基准 `.toc-m` 外边距与文末出处变量表。
- **2026-12-20（七）**：「系统设计」专区取消亮/暗双版式——「正文背景色」小节改为单套亮色 `#faf8f4`、明确不做暗色模式；`design/recon-system.html` 删除 `@media (prefers-color-scheme: dark)` 整块暗色变量（含 `--bg` / `--bg-rgb` 等 14 项），`design/payment-accounting-design.html` 删除「深色偏好」整块（`html` 深色变量 + 顶栏 / 引用块 / 图片 / 滚动条 / `.toc-fade` 暗色规则）；文末出处变量表去掉「暗色模式」标注与暗色 `--card` 说明；以后新增/导入文章同样不带暗色块。
- **2026-12-20（八）**：第六节新增「「系统设计」专区 · 侧边目录滚动展开二级（桌面端，四篇通用）」——四篇桌面侧栏统一改为嵌套目录（`ul.toc-list > li.toc-l1 > a + ul.toc-sub > li.toc-l2 > a`）+ `.on` 状态模型：默认只显一级，滚到哪章展开哪组二级（同一时刻仅一组展开），当前在小节时只有二级 `a.on`；首屏尚未滚过标题时只高亮首个一级不展开；手机端折叠面板内二级常显（`.toc-sub{display:block}` 覆盖）；详解账务篇 h3/h4/h5 全部收进所属一级的 `.toc-sub`（`li.lv4/.lv5` 缩进区分）；同步「手机端折叠目录样式」的 HTML 骨架 / CSS 基准（`.toc a.on`、`.toc-l2>a`、`.toc-m .toc-sub`）与交互说明；第六节首条 bullet 的 `active` 表述改为 `.on`。来源：用户提供的 `侧边目录_默认一级_滚动展开二级_设计与实现规范.md`。
- **2026-12-20（九）**：新增「前瞻推演」分区（`foresight/`，排在行业分析之后、暂无文章）：新建 `foresight/index.html`（侧栏 active、h1、`0 篇`、`.empty` 空态）；首页与门户页在「行业分析」后各加一张空分区卡（计数 0）——首页卡只放 `.empty`，门户页卡多一条「查看专区 →」；门户页 `.lede` 改「4 个分区 · 11 篇」；六个既有页面与新建页的侧栏「知识库」下统一改为四子项（行业分析 / 前瞻推演 / 系统设计 / 项目复盘）；README、UPDATES 统计范围同步。**侧栏图标改蓝**：`.nav-item svg` 由灰黑 `#6f7783` 改为 `#4a7dff`，悬停/选中态 `#3370ff`；**侧栏分区子项加小图标**（14px、stroke 1.8、与各分区卡头 `.ico` 同图形，前瞻推演用「棋局落子」图标），`.nav-item.child` 内距 22px / gap 7px 使标签相对一级标签缩进 12px；`.grid` 注释改为四卡两行两列的说明。
- **2026-12-21（十）**：`design/` 分区收录第 5 篇《账务核心设计入门》（`design/accounting-core-design.html`，刚哥 2024-06-25 人人都是产品经理长文存档，7 章 28 节、31 张配图）：31 张内嵌 base64 图（PNG 无损 / JPEG 质量 92）解码为 `design/img/accounting-core-fig01~31.webp`，图共 4.05 MB → 2.39 MB，单页 HTML 5.1 MB → 37 KB；`--paper` `#f7f6f3` → `#faf8f4`，去掉 `hero` 白色底与底边线，新增 sticky 毛玻璃顶栏、侧边目录滚动展开二级（7 组 / 21 个二级，阈值 120）、窄屏折叠目录（路由篇同款）、宽屏灯箱、SOURCE 卡片 + 署名条（替换原 `footer.copyright`）；标题槽位：专区标题《账务核心设计入门》用于 `<title>` / 顶栏 / 署名条，`h1` 与 SOURCE 保留原文标题《支付最后的黑盒，账务核心》。同步首页、知识库门户（12 篇）、系统设计目录页（5 篇）、7 页侧栏计数（知识库 11→12、系统设计 4→5）、`assets/creation-log.js`（12-21 记 1 篇）与 `UPDATES.md`；本文件系统设计各节「四篇」表述统一改为「五篇」并补入第五篇对照组、色板变量、字号阈值与列宽上限（760）。`tools/probe.py` 16 档横向溢出全 0；1440 / 390 档交互逐项通过。
- **2026-12-21（十一）**：新增第六节「「系统设计」专区 · 段后注解「注」（通用组件，按篇添加）」——以《支付路由系统设计入门》`p.note` 为原型定为专区标准（浅蓝底 + 3px 蓝竖条，固定批注蓝不随各篇主色；`note-tag`、`note-figure`、打印与手机端规则一并写死）。`design/accounting-core-design.html` 5.2.3 总账核算段后新增一条「注」（「待查错账（借方）」挂 2004 负债类、「待查错账（贷方）」挂 1004 资产类，科目编码与借贷属性互相冲突），照抄路由篇 CSS 并补 `@media print` 规则。
- **2026-12-21（十二）**：知识库页面分区卡展示上限由「最近 3 条」改为「最多列最近 5 条」：`knowledge/index.html` 行业分析补第 4、5 条（新国都、易宝支付）、系统设计补第 4、5 条（对账系统设计入门、图解账务系统设计入门）；`index.html` 首页分区卡与门户页对齐——每卡同样最多 5 条（行业分析删去第 6 条「跨境支付行业问题清单」，该篇仍可在分区目录页与「查看全部 6 篇 →」看到），四张卡底部统一加 `.card-more`（「查看全部 6 / 5 / 1 篇 →」与空分区的「查看专区 →」）。`CONFIG.md` 第五节更新流程与第六节交互约定同步改为「最多 5 条」。
- **2026-12-21（十三）**：`design/` 分区收录第 6 篇《会计引擎设计入门》（2026-12-22 由「银行核心系统设计入门」更名）（`design/bank-core-design.html`，网易号「财资一家」2019-11-14 长文，作者「小代嘚吧嘚」，原文《银行核心系统之账务：设计思路详述及浅谈会计分录解析》，9 章 28 节、17 张配图）：17 张内嵌 base64 图（PNG 无损 / JPEG 质量 92）解码为 `design/img/bank-core-fig01~17.webp`（669 KB → 542 KB），单页 HTML 916 KB → 40 KB，`img` 补 `width`/`height` 防懒加载布局抖动；`--paper` `#fcfcfa` → `#faf8f4`，正文列宽 760，新增 sticky 毛玻璃顶栏（`← 系统设计` + 标题滚过 320px 淡入，PC / 手机均保留）、桌面侧边目录滚动展开二级（9 组 / 28 个二级，`.on` 模型，阈值 120；静态目录 `activate(nav,list,idx,reached)` 带 `reached` 标记，首屏只高亮不展开）、窄屏折叠目录（路由篇同款，≤1080px）、宽屏灯箱（≤640px 适配屏宽 ⇄ 1:1 原像素 + 拖动）、SOURCE 卡片 + 署名条（替换原 `footer`），保留原稿刊头、章节编号、首行缩进、前言目录框、参考文献、进度条与回到顶部；标题槽位：专区标题《银行核心系统设计入门》用于 `<title>` / 顶栏 / 署名条 / 列表，`h1` 与 SOURCE 保留原文标题。同步首页与知识库门户系统设计卡（各列最近 5 条、计数 5→6、「查看全部 6 篇 →」）、设计目录页（6 篇）、7 页侧栏（知识库 12→13、系统设计 5→6）、`creation-log.js`（12-21 记 2 篇）、`UPDATES.md` 与 `README.md`；本文件系统设计各节「五篇」统一改「六篇」，并补第六篇对照行、色板变量、阈值、列宽与首屏规则。`tools/probe.py` 16 档全过；1440 / 390 档逐项实测通过。
- **2026-12-21（十四）**：「系统设计」专区顶栏**统一六篇一致**——取消 2026-12-20「路由篇 / 详解账务篇 PC 端隐藏标题、只留返回入口」的约定：两篇删除 `@media (min-width:681px){.brand{display:none}}`，恢复为 PC / 手机端同规则（页面在顶部只显示「← 系统设计」，滚过刊头后标题淡入）；第六节「系统设计专区顶栏规范」第 1 条补两套标题类名（`.topbar-title` + `<span>` / `.brand` + `<b>`）、第 2 条按篇列出两种淡入写法、第 3 条改写为「各宽度一致（PC / 手机端同规则），不再按宽度隐藏标题」、第 6 / 7 条（新增适配与验收）同步为 1440 与 390 两档都验标题滚动淡入。1440 / 390 档实测：六篇初始顶栏均只显返回入口、滚动越过 `h1` 后标题淡入；`tools/probe.py` 16 档横向溢出全 0。
- **2026-12-21（十五）**：「行业分析」专区顶栏品牌文案与金城银行解绑——`KCBE / 跨境战略调查` 仅保留在 `analysis/jincheng-analysis.html`（专属，不得扩展到其他文章）；其余四篇顶栏 `.nav-brand` 由 `KCBE / 跨境战略调查` 改为「企业英文名 / 公司分析报告」：`analysis/useepay-analysis.html` → `UseePay / 公司分析报告`、`analysis/pagsmile-analysis.html` → `Pagsmile / 公司分析报告`、`analysis/nexgo-analysis.html` → `NEXGO / 公司分析报告`、`analysis/yeepay-analysis.html` → `YeePay / 公司分析报告`（斜杠 `<em>` 沿用各篇强调色）。CONFIG 第四节「行业分析」五篇说明与第五节「手机端固定顶栏目录」结构示例（改用 `Pagsmile / 公司分析报告`）同步，并新增品牌文案规则：专属文案不串用、其余统一「企业英文名 / 公司分析报告」、无英文名等例外一事一议。校验：四篇 `tools/probe.py` 16 档横向溢出全 0；1440 档顶栏品牌正常显示、目录条不溢出；390 档品牌按规范隐藏、目录条正常。
- **2026-12-21（十六）**：「系统设计」六篇**页面布局统一**——顶栏内层 1240/左右 28/高 56（总 57）、主容器 1240/左右 28/grid `224px minmax(0,1fr)`/gap 48、侧栏 sticky top 56 + 顶部留白 48、正文栏 760/顶部留白 48（1440 下六篇统一：顶栏与容器左缘 x=100、侧栏 x=128 宽 224、正文 x=400 宽 760）；≤1080 单栏居中 `max-width:800px;padding:0 20px`（路由 / 银行核心补居中，详解账务断点 1120→1080）；≤640/680 容器与顶栏内层左右 18、顶栏高 56。新增第六节「『系统设计』专区 · 页面布局统一规范」，「顶栏规范」第 1 条顶栏高改 56、`正文背景色` 列宽改统一 760。校验：六篇 `tools/probe.py` 16 档横向溢出全 0；1440/1081/1080/1024/768/390 几何一致；1440 滚动 2000 后侧栏吸附 top=56、当前目录项可见；390 顶栏总高 57、内距 18、正文 x=18 w=354。
- **2026-12-21（十七）**：「系统设计」专区**「点评」进目录**（无序号）——`design/accounting-system-detail.html`、`design/bank-core-design.html` 的 `aside.editor-note` 补 `id="review"`，桌面侧栏目录与手机折叠目录末尾各加一项「点评」（链接 `#review`，不带 `<i>` / 数字序号，排在全部分章后）；详解篇由 JS 在 `buildToc` 后追加 `data-target="review"` 项并在 `onScroll` 增加「`#review` 到阈值或已滚到底」高亮判断，银行核心篇追加 `.toc-plain` 静态项并补无序号对齐缩进（桌面 40px / 手机 38px）。第六节「本文点评区块」更新位置说明（`id="review"`）并新增「点评入目录」规则；`#review` 补 `scroll-margin-top:76px`（详解）/ 沿用 80px（银行核心）。校验：probe 16 档两篇溢出全 0；1440 / 390 实测目录末项为「点评」、文字与一级项左对齐、滚到底高亮「点评」，滚动中段仍按章高亮。
- **2026-12-22（十八）**：《银行核心系统设计入门》**专区标题更名为「会计引擎设计入门」**——同步 `design/bank-core-design.html` 的 `<title>` / 顶栏 `.topbar-title` / `.article-foot`，`design/index.html`、`index.html`（含 `data-title` 首段）、`knowledge/index.html`（含 `data-title` 首段）、`assets/creation-log.js` 当日 note、`README.md`、`UPDATES.md` 该篇标题与当日小结、CONFIG 第六节对照表；文件名 `bank-core-design.html` 与 404 链接不动，`h1` 原文标题不动；第七节（十三）记录补注旧名。
- **2026-12-22（十九）**：第八节新增「表格单元格垂直居中（知识库通用，2026-12-22 起）」与「表格列宽按内容与美观酌情调整（2026-12-22 起）」两条通用约定——`<table>` 一律 `th, td{vertical-align:middle}`，非表格的并排字段（如风险矩阵卡片左两列）同样垂直居中，长描述列可 `align-self:start`；列宽不写死百分比、逐表按内容与留白微调（避免相邻列拥挤 / 最右列贴边 / 某列换行过多 / 左空右挤）。第九节硬规则第 4 条与第二节「表格：单元格纵向居中」同步引用。`analysis/jincheng-analysis.html` 并入独立修改稿（V2.0 内容：核心判断五→六条与第二曲线推演、延伸风险与观察信号、组织章节收紧等；按第八节去掉页面版本标识）并逐表微调列宽（桌面 ≥901px 生效，手机端保持按内容自动分配）：财务表 4 列 17/18.5/23/41.5 + 读法列左距 26px、费率表 32/15/16/16/21 + 末列右距 82px、信号表 30/33/37 + 第三列左距 24px；01 节事实核对表 `.tbl-fact` 桌面 18.5/37/12/32.5（首行在「被列为」后换行，多出宽度留给末列）、≤900 维持 26/40/12/22；阵营表桌面 15/30/24/auto、≤900 第一列 22%（避免「区域／城商行」折行）；微调 scope 到 `.tbl-fact` / `.tbl-fin` / `.tbl-rate` / `.tbl-signals` / `.tbl-camp`；`.risk-item` 改 `align-items:center` 使左两列垂直居中（`.rd` 仍 `align-self:start`，≤900 单列恢复 `align-items:start`）；双卡标题去「它真正的」的「它」。校验：`tools/probe.py` 16 档横向溢出全 0；1440 / 390 截图对照。

- **2026-12-22（二十）**：第九节新增「评分卡：横条评分组件（评价节统一，2026-12-22 起）」——「行业分析」公司分析报告评价节一律用 `.score` 横条组件（不用文字表 / 字母等级），规定结构、CSS、色系派生规则（轨道 `--line-2`、高分主色 `--accent`、中分主色 `opacity:.45`、低分本篇暖色、综合行 `--accent-l` 底纹）、条长映射（得分÷5）、分档阈值（≥4.0 / 3.0–3.9 / <3.0）、可选权重列 `.has-wt`、综合行统一写区间不写两位小数，以及 1440 / 390 验收项。评分维度、打分规则与特例处理属撰写方法（见 skill `industry-analysis-report`），本文件只管版式形态与色系搭配。

- **2026-12-22（二十一）**：评分卡统一六维与固定权重（战略 15% / 场景护城河 20% / 合规与资质 20% / 盈利可见度 20% / 成长性 10% / 治理与透明度 15%），权重列 `.has-wt` 成为公司分析报告默认形态（列宽 54px / 移动端 48px）；合规特例（易宝、新国都）按归一权重 18.75/25/25/12.5/18.75 并在卡下固定标签「特别说明 · 合规未纳入评分」；PayerMax、UseePay、Pagsmile 三篇回改为六维横条，尾部风险按一因子一归属收为单条 callout。撰写规则（六维定义、打分尺度、特例三件套、一因子一归属）写入 skill `industry-analysis-report` 1.3.0。本次为存量篇目统一，按用户要求**不计入创作指数 / 不更新热力图**（`assets/creation-log.js` 与 `UPDATES.md` 均未改）。

- **2026-12-23（二十二）**：`UPDATES.md` 排版整理（内容零增删）——大表格改为按天分节、每条 `### 时间 · 分区 · 新增/修订 · 文档链接` + 分段摘要：日期标题统一为 `N 篇（A 新增 · B 修订）`，补齐旧条目缺失的新增/修订类型，超长单元格按「入库适配 / 校验 / 同日 HH:MM」分段、`①②③` 条目改列表，12-18 超长当日小结拆条，维护规则与字段说明同步（加「类型」字段、分区补「前瞻推演」）；本文件记账表述由「行」改「条」。

- **2026-12-23（二十三）**：`CONFIG.md` 结构梳理（正文内容零增删，仅调整章节层级、编号与跨节引用）——原「六、交互约定」下平铺的九节「系统设计」专区规范独立为「七、「系统设计」专区规范」（7.1~7.9），后续章节顺延为八～十二；「行业分析」格式规范统一为 10.1~10.10（原一～七与附录「完整 CSS 参考」「验收细则」依次编入，验收细则条目由「四之二 / 四之三 / 五之二 / 五之三 / 五之四」改为连续一～十二）；目录展开到二级；正文内跨节引用更新为新编号（skill `industry-analysis-report` 一处同步）。

- **2026-12-23（二十四）**：两个专区规范章相邻——「「系统设计」专区规范」由第七节移到「行业分析」HTML 格式规范之前，编为第九节（9.1~9.9）；「发布到 GitHub Pages」「报告写作通用约定」前移回七、八；「行业分析」格式规范仍为第十节（10.1~10.10 不动）；目录与正文跨节引用（第七节 7.x → 第九节 9.x）同步。

- **2026-12-23（二十五）**：第十章标题（及目录）由「「行业分析」HTML 格式规范」更名为「「行业分析」专区规范」，与第九章「「系统设计」专区规范」成对。

- **2026-12-23（二十六）**：全文按「站点基础 → 内容维护 → 专区规范 → 工具与记录」重新编排（规则零改动，仅移动与合章）——原七「发布到 GitHub Pages」并入「六、日常更新流程与发布」为 6.7，原日常流程 6 步改为 6.1~6.6 小节；原六「交互约定」调整为第四节、原四「外部文档导入与依赖约束」调整为第五节；原八「报告写作通用约定」调整为第七节；原九/十两个专区章调整为第八/九节（9.x→8.x、10.x→9.x）；原十一「本机验收脚本」、十二「变更记录」调整为第十、十一节；目录按四大板块分组，正文跨节引用同步。

- **2026-12-23（二十七）**：`CONFIG.md` 按「单一出处 + 引用」去重瘦身（规则不变，删除各节重复表述并改为指向出处）：刊头 / 目录固定值只留 9.9 完整 CSS（删 9.3 的元素关键值表、响应式代码块）；表格垂直居中归第七节通用条 + 9.1 硬规则 4（删 9.3 重复小节）；判断后置长列表压成 9.2 一段、扫描法归 9.10 七；9.5 常见坑由 16 条减到 8 条（已在他节成文的字体栈 / 行高 / 间距 / TOC 折行等改为一句索引）；9.7 验收改为指向 9.10、9.8 记账改为指向 6.3；9.10 验收细则压缩（删与 9.4 重复的列数表、与 9.3 重复的字体 / 间距链 / 章节间距理由、与 9.6 重复的顶栏目录验收、与 6.3/9.8 重复的记账段），小节由十二项并为十项；第十节验收注意事项去重；9.9 CSS 注释中的列数推导改为指向 9.4。正文由约 13.45 万字节降到约 12.4 万字节。

- **2026-12-24（二十八）**：确立「单文件 + 按章节取用」——全部内容仍留在 `CONFIG.md` 内，不拆文件。查阅型大部头从正文章节里移出编为附录：原 9.9 完整 CSS → 附录 A、原 9.10 验收细则 → 附录 B（十个小节由 `####` 改为 `###`）、原第十节本机验收脚本 → 附录 C、原第十一节变更记录 → 附录 D；第九章只留 9.1～9.8 规则正文。目录改为「章节 + 包含小节 + 什么时候读」的取用索引表并加锚点直达，正文按四区加板块分界，所有跨节引用同步（9.9/9.10/第十节 → 附录 A/B/C）；变更记录历史条目原文不动。规则内容零增删。

- **2026-12-24（二十九）**：复盘修正——① 附录 B 六 secgap 基准表更新为 2026-12-24 五篇实测值（补 PayerMax 行；旧绝对值随刊头修订已过时），明确验收只看后三列（72 / 64px / 0px），注明金城篇无正文 `.toc` 不适用本脚本；用法补「repo 用绝对路径、文件名不带 analysis/ 前缀」。② 正文 `scripts/*.py` 路径统一为 `tools/*.py`（4 处）。③ 五章「顶栏目录的两种形态」标题改为「顶栏目录形态与导入原则」（实列三条，第三条为导入通用原则）。④ 修复附录化残留失效引用 2 处（「本节末尾」→附录 B / A）；9.6 已落地五篇→六篇（补 PayerMax）、CSS 注释其余四篇→五篇（参数已核实）、叙事句去篇数。⑤ 四五章去重：系统设计窄屏目录条→索引 8.3/8.4、行业分析 Topbar 条→索引 9.6、常驻顶栏让位→8.1 第 4 条、复盘胶囊条加注「暂寄于此」。规则内容除上述事实性修正外零增删。

- **2026-12-25（三十）**：「前瞻推演」分区首篇入库（`foresight/joint-stock-banks-analysis.html`《股份制银行跨境支付：夹层定位与推演》，外部成稿按第五节导入例外保留原设计）：只补 `.doc-back` 返回链接（hero 顶部，print 隐藏）、表格 `vertical-align` 基线 top→middle（第七节通用要求，删原局部 middle 覆盖）、网格裸 `1fr` 全部改 `minmax(0,1fr)`（第三节，17 处）；七页侧栏前瞻推演 0→1、知识库 14→15，首页/门户分区卡加条目、`.empty` 删除、card-more 改「查看全部 1 篇 →」，门户 `.lede` 14→15 篇，foresight 目录页 `.lede` 0→1 篇；README 收录名单、UPDATES、creation-log 同步。校验：`tools/probe.py` 16 档横向溢出全 0（说明栏/TOC 两项为行业分析专属组件，本篇不适用）、标签平衡。

- **2026-12-26（三十一）**：《股份制银行跨境支付：夹层定位与推演》第 07 节按外部修订稿扩写为「落到组织与个人：岗位、招聘与能带走的资产」（A 八类岗位簇表 / B 五类外招人才表 + 能力三层 + 分层差异 / C 四样可带走资产 / D 仪表盘 10 行节奏表），新增 3 张 `t-plan` 表格，结论与 01～06 节未动。同时补齐（三十）声称已改但实际仍残留的两处不合规：`table.t-plan tbody td{vertical-align:top}` 与 `:first-child` 覆盖仍在（已删，全部 `tbody td` 回归 `middle`），3 处裸 `1fr`（`repeat(4,1fr)` / `repeat(2,1fr)` ×2）改 `minmax(0,1fr)`——教训：台账写过的适配仍须对实际文件 grep 复核。校验：`tools/probe.py` 16 档横向溢出全 0；标题与篇数不变（知识库 15 篇）；`UPDATES.md` / `assets/creation-log.js` 记 12-26 修订 1 篇。

- **2026-12-26（三十二）**：《股份制银行跨境支付：夹层定位与推演》同日再修订（外部修订稿整篇替换，17:10 落地；当日第一次修订见（三十一），标题、结论与第 01～03、05、06 节未动）：第 04 节末分层说明由 `.caveat` 改回 `p.stack-note` 并收紧文案；第 07 节小节导语改为「本节为应用篇，前六节为证据与推演……验证窗口（2027—2028 年）对应」；A 岗位簇表改回「岗位簇 / 日常做什么（45%）/ 价值演变（36%）」三列，价值列由「↑ / ↑↑ / → + 推演编号」改回「持续增值 / 最确定增值 / 内部分化 / 窗口期增值」文字结论，清算渠道一格补外部通道合作方（支付机构 / 海外 EMI）的准入与治理，段后 caveat 改回普通段落；B 外招由五类扩为六类（新增「跨境财资与中收经营」），表题「六类外招人才，六个缺口」，分层差异同步（全功能档招第 2、5、6 类，特色深耕档第 6 类先内转、缺口大再外招），两个 caveat 合并改写为「招聘侧的现实与本质」一段正文（补人才双向流动与两类适配风险）；C 四样资产措辞更新（同业名单补合规边界、一个数字补 60% / 80% 双线）并新增 caveat「『能带走』的合规边界」；D 仪表盘小标题改「仪表盘：日常只盯这五件事」，节奏表由 10 行 4 列收为 5 行 3 列，导语补公开代理指标（proxy）口径，「仪表盘的用法」改回普通段落，收尾引文改写；页脚免责声明补「职业」二字。规范复核：无 base64 / 外链字体，`.doc-back` 与 `.tbl-wrap` 保持，裸 `1fr` 0 处、`minmax(0,1fr)` 17 处、`vertical-align` 仅 `middle`（另有行内徽标 `vertical-align:1px`，原版即有）；标题、篇数、入口页均未变；`assets/creation-log.js` 不重复计（同日同篇二次修订，台账在原条目块内续补「同日 17:10 修订」段）；校验 `tools/probe.py` 16 档横向溢出全 0、HTML 标签平衡。

- **2026-12-26（三十三）**：《股份制银行跨境支付：夹层定位与推演》同日第三次修订（17:29，第 01 节结构微调）：四重身份顺序调整——原「身份四 · 制度承接」调为「身份二 · 制度承接」，原「身份二 · 资金载体」顺延为「身份三 · 资金载体」，原「身份三 · 价值层」顺延为「身份四 · 价值层」；`.grid-4` 四张卡片按新编号重排 DOM（清算节点 → 制度承接 → 资金载体 → 价值层），「一句话概括」四个角色列举顺序同步（CIPS 直接参与者、制度型试点的承接者、跨境结算账户服务商、企业综合跨境服务商）；卡片左侧色条为位置色（`.card:nth-child(2/3/4)::before` 青 / 金 / 紫），随新顺序走，不改 CSS；标题、其余章节、入口页未变；`assets/creation-log.js` 不重复计（同日同篇）；校验 `tools/probe.py` 16 档横向溢出全 0、HTML 标签平衡。

- **2026-12-26（三十四）**：《会计引擎设计入门》（`design/bank-core-design.html`）同日修订（按维护者新稿整篇更新，19:08 落地；标题、篇数、入口页未动）：① 三代代号由 A / B / C 改回罗马数字「Ⅰ / Ⅱ / Ⅲ」（01 节术语注、04 节末注、05 节过渡形态注、07 节开篇注，及点评区「引擎的三个位置：Ⅰ → Ⅱ → Ⅲ」、`.evo` 演进图三张 `.evo-tag` 与 `aria-label`、演进图后两段与「四处错位」全部同步）；② 07 节小标题「（3）会计分录配置」→「（3）会计分录的金额设置」（桌面 `#toc` / 手机 `#tocM` / `h3#ch07-7` 三处同步，与「（2）会计分录配置」不再重名，锚点不变）；③ 04 节示例句回改为「存款的计息规则由存款产品定义，实际算息由存款/账务组件完成，而计息产生的利息入账分录则交由核算组件处理；贷款业务同理。」；④ 08 节机构挂账户规则第 3 条后新增 `p.note` 段后注（同方向红字冲销属国内传统银行核心惯例，部分新会计准则实践与外资行、跨境支付体系多用反方向记账并以交易类型区分正常发生与冲正）；⑤ 点评区演进图错字「过人分户账」→「过入分户账」。规范复核：新稿将两处「点评」目录项改为 `<li class="toc-l1"><a href="#review"><i>附</i>…`，与 8.8「点评不带数字序号（不写 `<i>`）、固定用 `toc-l1 toc-plain`」冲突，按 8.8 保留无序号 `toc-plain` 写法（「附」未采用）；其余 CSS 未动，无内嵌 base64 / 外部字体，裸 `1fr` 0 处，HTML 标签平衡；`assets/creation-log.js` 12-26 由 1 篇改计 2 篇（不同篇目各计 1 篇）；校验 `tools/probe.py` 16 档横向溢出全 0。

- **2026-12-26（三十五）**：《会计引擎设计入门》（`design/bank-core-design.html`）同日再修订（按维护者新稿整篇更新，19:47 落地，覆盖 19:08 版（三十四）；正文 01～08 节沿用未再变动，改动集中在点评区 `aside.editor-note`）：① 「一、概念与边界」重写——一句话记法（核心账务管「钱在哪个户」、会计引擎管「这笔事怎么落成借和贷」、总账管「科目上落了多少」）、概念表四行措辞更新（核心账务→账户与余额记账；会计模型→分录配置（科目、方向、金额表达式、辅助项）；通用交易流水→上游系统按约定结构产出的标准化会计事件 / 是业务事件流，不是凭证：不含「借 / 贷 + 科目」；会计日期→是账簿口径，不等于实际交易时刻）、切分标准改为「谁持有余额，谁只做换算」三分句；② 「二、引擎的三个位置」导语改为「三个前提依次被业务撑破」（记账时效、外围系统数量、规则变更频率）；③ 演进图 `.evo` 三张卡片 `evo-note` / 成立前提 / 崩点 / `evo-why` 全部扩写，Ⅲ 代第三条标签改为「新代价」（复杂度转移而非消失……平台自身成新单点，规则堆重后演变为「第二核心」）；④ 新增 `h4.rv-sub`「什么时候该换？现实里不是单行道」小节＋新 `ul` 四条（Ⅱ + Ⅲ 并存 / 跳过 Ⅱ 直上 Ⅲ / 钟摆回缩 / 分布式核心新变体）＋收尾「分界线按变更频率 × 是否跨系统切，不按机构大小切」，删去原总结段；⑤ 「三、回到原文：四处错位」导语与四条重写（一词三名 / 立场漂移 / 把换代崩点写成方案缺点 / 缺时间轴与选型判据）。规范复核：新稿两处「点评」目录项再次改为 `<i>附</i>` 序号项，与 8.8 冲突，仍按 8.8 保留 `toc-l1 toc-plain` 无序号写法（「附」未采用）；新增 `rv-sub` / `.editor-note ul` / `.k.bad` 样式为新稿自带，CSS 未改；无 base64 / 外链字体，裸 `1fr` 0 处，`table.concept` 垂直居中，HTML 标签平衡、46 个 id 无重复、38 个页内锚点可解析；`assets/creation-log.js` 不重复计（同日同篇二次修订，台账在原篇块内续补「同日 19:47 修订」段）；校验 `tools/probe.py` 16 档横向溢出全 0。

- **2026-12-26（三十六）**：《会计引擎设计入门》（`design/bank-core-design.html`）同日第三次修订（19:56，按维护者要求）：桌面 `#toc` 与手机 `#tocM` 的「点评」目录项由 `toc-l1 toc-plain` 无序号写法改为 `<li class="toc-l1"><a href="#review"><i>附</i><span>点评</span></a></li>`——「附」占序号 `<i>` 槽位、与上方 `01`…`09` 同列对齐（复用 `.toc a i` 与 `gap:10px`，不新增 CSS），并删除本篇已无用的 `.toc .toc-plain>a{padding-left:40px}` / `.toc-m .toc-plain>a{padding-left:38px}` 两行缩进规则；实测桌面 `i` 左缘 136.5px / 文字 162.5px、手机 38px / 64px，与数字项逐项一致。规范沉淀：`CONFIG.md` 8.8「点评入目录」补「加『附』」变体（默认无序号，经维护者指定可用 `<i>附</i>`，二选一；本条替代（三十五）中「按 8.8 保留 `toc-plain`、『附』未采用」的处理）；其余同（三十五）。校验 `tools/probe.py` 16 档横向溢出全 0；HTML 标签平衡、46 个 id 无重复、38 个锚点可解析、全篇无 `toc-plain`、裸 `1fr` 0 处。

- **2026-12-26（三十七）**：「系统设计」专区**配图改回 base64 内嵌并删除 `design/img/`**（维护者决定：执行分析报告方案 A + 删除 img；技术维护，不计创作指数）：六篇 205 张 `src="img/*.webp"`（accounting-core 31 / accounting-system-detail 116 / bank-core 17 / payment-accounting 19 / payment-routing 8 / recon 14）全部替换为 `data:image/webp;base64,…`，只换 `src` 属性值，`alt` / `width` / `height` / `loading="lazy"` / 灯箱脚本不动；`design/img/` 205 个 WebP（7,816,094 B）在打包备份（zip 7,808,079 B + sha256 清单，205/205 校验一致）、逐张 sha256 往返校验与 HEAD 引用顺序比对通过后删除。页面合计 418,909 B → 10,835,224 B（约 10.33 MiB），gzip 后 8,078,962 B（7.70 MiB，原约 136 KB），单文件最大 3.67 MB；`bank-core-design.html` 完整保留 19:56 版（`<i>附</i>` 2 处、无 `toc-plain`），17 张、80,319 → 802,478 B。新增 `tools/embed_design_images.py`（`embed` / `verify` / `extract`，纯标准库）；规范改写：第五节「导入前先体检……外置 `img/`」替换为「配图一律 base64 内嵌，仓库不保留 `design/img/`」并写明体积口径与新稿落地五步（`git archive 14e2a75 design/img | tar -x` → 覆盖 → `embed` → `verify` → 删临时目录）、6.1 补新稿落地、6.3 补「技术维护不计创作指数」（`assets/creation-log.js` 不动，UPDATES 只加技术维护条、当日仍计 2 篇）、附录 C 补脚本行、第一章目录树与目录页说明同步；8.7 SOURCE 文案「图片已内嵌，无需联网即可打开」自此与事实一致。顺带修复 HEAD 既有不合规：`payment-routing-design.html` 补 8.7 基准 `.source a{overflow-wrap:anywhere;word-break:break-word}`（原缺，320px 档 SOURCE 长 URL 溢出 27px，内嵌前 HEAD 同测 `ov=27`；补后 `ov=0`）。校验：六篇 `tools/probe.py` 16 档横向溢出全 0；`embed_design_images.py verify` 六篇全 OK（data URI 205、`src="img/` 残留 0、非法 0）；`assets/creation-log.js` 未动。

- **2026-12-26（三十八）**：站点审阅后的技术维护。6.6 和 6.7 分开本地审核、Git 提交与 GitHub 推送，写明账号主页的发布地址。统一网格示例并纠正目录行列数。前瞻篇 17:10 的台账删去与招聘表不符的依据列描述，同步校正招聘说明和仪表盘表格。金城银行报告删去页脚「仅供内部参阅」，与中间户余额复盘一同在文末补分区返回链接。取图基线统一为 `25f8b70`。`tools/probe.py` 补 Windows 支持与实际视口宽度，按全部档位及适用检查给出总评和退出码。38 页 608 档通过，Pagsmile 在 320px 的目录折行按 9.4 处理。本次技术维护不计创作指数。

- **2026-12-27（三十九）**：「行业分析」5 篇公司分析报告（`yeepay-analysis.html` / `nexgo-analysis.html` / `useepay-analysis.html` / `pagsmile-analysis.html` / `payermax-analysis.html`）全面升级至 V1.1 统一规范并同步更新 `CONFIG.md`：① 目录统一为「8 固定 + 0~1 灵活专题槽」（8～9 章、≤16 汉字宽、100% 3 列 × 3 行，附录统一带 `class="appendix"` 入 `.toc` 并更名为 `附录：口径说明与引用材料`；Pagsmile 全量重排为 8 章，PayerMax 风险正交收拢 10→7 条）；② `:root` 令牌统一收口为 `--accent*` 与语义色变量，全量清除裸 `1fr`，`.tagrow .tag` 作用域收口，`h3` 统一无数字编号 + 左侧主色小竖线；③ 正文组件全统一：4 格透明底居中 `.kpi-grid`（极淡三竖线）、三类互不撞脸的提示块体系（`.callout.key` 锁死全篇 4 处且 `.lab` 去圆点去边框 / `.tail-risk` / `.aside` + `.aside-list`）、无边框 3 枚举 `.mark`（`事实`/`判断`/`风险`）、4 步 `.chain`、三情景 `.scen`、改版 A1 左侧轨道风险清单（纵向 `.rk-head` + 条目内禁嵌套框）、综合评价章统一骨架（`综合结论 → 评分卡 → 具体评价 → SWOT 一览 → 对不同读者的含义 → 四列表格核心跟踪指标`，正式废弃 `.watch-box`）、附录先口径后纯文本不可点击 URL 引用 + 两行 `<footer>`；④ 同步收口 `<title>` 年份与 PayerMax `<h1>` 结构，清理 `tools/probe.py` 中原 Pagsmile 320px 目录折行例外；⑤ 同步更新 `CONFIG.md` 第九章（9.1～9.6）及附录 A / B / D。校验：5 篇 `tools/probe.py` 16 档横向溢出、说明栏分档、目录单行与 1440px 计算样式对比全过（0 溢出、0 折行、0 允许例外）。

- **2026-12-27（四十）**：《易宝支付（YeePay）公司分析报告》（`analysis/yeepay-analysis.html`）内容深度修订与口径校准：① 刊头 `.deck` 清除无正文支撑的「每两张机票约有一张」及不可核「数万亿」，04 对比表同步收口为「未披露经审计数据（官网 3–5 万亿口径不一，未采用）」，01 经营史更新为 23 年以上，第三方平台投诉统一标注截至各自统计时点的累计存量口径；引用由 37 条扩至 41 条（替换 `[35]` 百度百科为界面新闻，新增央行 2025-07-02 换证公示 `[38]`、同花顺财经 2026-04 三大航禁售令 `[39]`、易宝官网跨境方案 `[40]`、汇付天下斗拱 PaaS 报道 `[41]`）；② 02 节将组织架构与资源权重并入首节「股权与组织」保三段结构，牌照表升级为新《条例》「储值账户运营Ⅰ类 / 支付交易处理Ⅰ类（七省市限制延续）」映射，重写「国内牌照：长期有效，但已退化为入场券」摒弃「净负面」过度论断，第三小节补全境内外清算底座；③ 打通数字金融高毛利快捷/代扣与渠道治理拉锯闭环、校准航旅提直降代论证链、拆解跨境服贸外溢与跨境电商收款分层可迁移性、04 新增「行业支付 / PaaS（汇付/通联等）」竞对列、05 曲线二补 YOP/多级分账/易发钱与银行 GTB 司库直连竞争、07 同步 SWOT / 求职者岗位建议 / 跟踪指标；④ 清理跨章重复复述与直角引号混用，章节编号 `.sec-num` 字号微调为 `clamp(16px,2vw,18px)`（`letter-spacing:.10em`）。校验：`tools/probe.py` 16 档全过（0 溢出、0 折行、0 例外）、41/41 引用闭环；标题、篇数与入口页未动，`UPDATES.md` 与 `assets/creation-log.js` 记 12-27 修订 1 篇。

- **2026-12-28（四十一）**：《Pagsmile 公司分析报告》（`analysis/pagsmile-analysis.html`）内容深度修订、官方品牌色替换与版式精修，并同步沉淀两项规范回写 `CONFIG.md`：① 内容修订：完成 P0/P1/P2 深度校订、02 节「牌照」与「清算资质」拆分为独立小节、收敛跨章同业竞争重复表述并输出干净正式版；② 视觉与版式：按 Pagsmile 官方图标提取薄荷绿主色 `#01c394`（图形与结构锚点用原色、强调文字用加深安全色 `#007c5e`、浅底 `#e6f9f4`、tag 边框 `#b8ebe0`），优化 04 竞争格局（移除「规模」列误挂的 `.num` 并重配列宽）、05 关键动态（`.event-tbl` 首列不换行）、06 风险汇总（`.risk-tbl` 前三列桌面不换行）及 07 核心跟踪指标四张表格列宽，04 节护城河与边界拆段，07 节「具体评价」采用正反分色小节标（`h4.eval-sub.good / .bad`），统一 08 节 `.appendix` 宽度对齐正文；③ 规范回写 `CONFIG.md`：9.1 硬规则 4 补入「表格防错位约定」（时间列与短枚举列桌面 `white-space:nowrap`、长文本列禁挂 `.num`），9.3 与附录 A 补写章节编号 `.sec-num` 响应式字号（`clamp(16px,2vw,18px)`、`letter-spacing:.10em`），同步 Pagsmile 主题色与 tag 边框色（正反分色与品牌色分层按维护者要求仅单篇落地、不写入通用规范）。校验：`tools/probe.py` 16 档全过（0 溢出、0 折行、0 允许例外、1440px 非颜色计算样式与易宝基准一致）；标题、篇数与入口页未动，`UPDATES.md` 与 `assets/creation-log.js` 记 12-28 修订 1 篇。

- **2026-12-28（四十二）**：「行业分析」五篇公司分析报告通用样式微调与 `CONFIG.md` 同步（纯技术维护，不计创作指数）：① 将章节编号 `.sec-num` 响应式字号（`clamp(16px,2vw,18px)`、`letter-spacing:.10em`）补齐至其余三篇（`nexgo-analysis.html`、`useepay-analysis.html`、`payermax-analysis.html`），五篇全部对齐；② 全部五篇（`yeepay` / `pagsmile` / `nexgo` / `useepay` / `payermax`）风险清单去掉 `.rk-list` 顶部横线与 `.rk-item` 条目间分隔横线，仅以左侧色带轨道与留白自然分段；③ `CONFIG.md` 第 9.3 节与附录 A 同步写入风险清单去横线规范。校验：五篇 `tools/probe.py` 16 档全过（0 溢出、0 折行、0 允许例外）；标题、篇数、入口页与 `assets/creation-log.js` 未动。

- **2026-12-28（四十三）**：「行业分析」五篇公司分析报告正文引号统一清洗为中文弯引号 `“”` 并写入通用写作规范（纯技术维护，不计创作指数）：① 跳过 `<style>`、`<script>`、注释与 HTML 属性，将五篇正文内的直角引号 `「」`（共 195 对）与英文直引号 `"`（共 257 对）统一清洗为中文弯引号 `“”`（易宝 1+61 对、新国都 97+0 对、UseePay 6+191 对、Pagsmile 87+5 对、PayerMax 4+0 对）；② `CONFIG.md` 第七章新增「正文引号统一使用中文弯引号」通用约定。校验：五篇正文 `「」`/`『』`/`"` 全部归零且弯引号 100% 成对闭合，`tools/probe.py` 16 档全过（0 溢出、0 折行、0 允许例外）；标题、篇数、入口页与 `assets/creation-log.js` 未动。

- **2026-12-28（四十四）**：易宝篇（`analysis/yeepay-analysis.html`）四张表列宽与两行表头对齐微调（纯技术维护，不计创作指数）：① 费率 / 竞争 / 风险汇总 / 信号四表加类名 `.tbl-fee` / `.tbl-camp` / `.tbl-risk` / `.tbl-sig` 并配桌面（≥901px）定宽列（20/22/24/34、9/23/26/22/20、24/17/11/48、22/23/35/20），四表首列 `white-space:nowrap`，费率表数值列改左对齐，竞争表 `min-width:880px` 窄屏容器横滑，信号表移除内联宽度；② 两行表头「块内居中 + 整块左对齐」：牌照表与竞争表后三列共 4 处表头括号内容 `<br>` 换行并包 `<span class="hd">`（`inline-block; text-align:center`、`th` 左对齐），第七节列宽条目补入该约定；竞争表「行业支付 / PaaS」去空格；③ 费率表表头「机构净得（扣通道成本后，估）」精简为单行「机构扣通道成本后净得」。校验：`tools/probe.py` 16 档全过（0 溢出、0 折行、0 允许例外）；1440/1024 实测四表首列单行、4 处两行表头块左偏移 0；正文弯引号规范保持（86 对闭合、直角/直引号 0）。标题、篇数、入口页与 `assets/creation-log.js` 未动。

- **2026-12-28（四十五）**：易宝篇竞争表表头续补微调（纯技术维护，不计创作指数，UPDATES 同日 17:10 条目内续补）：① 后三列表头第二行去括号（「汇付/通联等」「拉卡拉/新大陆等」「连连/PingPong」，仍 `<br>` 换行）；② 新增 `table.tbl-camp th:nth-child(n+3) .hd{text-align:left}`，「头部收单」「跨境专营」与下行左缘对齐（块内居中改为左对齐，整块仍贴格子左侧）；牌照表「名称 + 括号补充」型两行表头保持块内居中。第七节两行表头约定补入「按语义选块内对齐：名称+括号补充→居中；类别短词+举例列举→左对齐，列举可不带括号」。校验：`tools/probe.py` 16 档全过（0 溢出）；1440/1024 实测竞争表三处两行左缘坐标逐一相等、块左偏移 0。标题、篇数、入口页与 `assets/creation-log.js` 未动。

- **2026-12-28（四十六）**：《Pagsmile 公司分析报告》（`analysis/pagsmile-analysis.html`）样式底盘全量对齐易宝模板并清理历史死代码（纯技术维护，不计创作指数）：以 `yeepay-analysis.html` 基准样式替换 2026-12-17 初稿遗留的独立旧样式表（全文件由 1,204 行精简至 1,082 行，样式表由 552 行精简至 428 行），统一纸色与中性灰阶、正文段落字号/行高/加粗字重、`h2`/`h3` 排版、表格容器与样式（`.tbl-wrap` → `.tablewrap`、浅灰表头底线、去斑马纹与表注左竖线）、`.scard`/SWOT/`.readers`/评分卡/附录引用及页脚样式，清除 ~150 行历史废弃规则与重复定义；精准保留 Pagsmile 官方薄荷绿品牌色分层（`#01c394` / `#007c5e` / `#e6f9f4`）、专属内容组件（`.tl` / `.mixbar` / `.flywheel` / `sup.ref`）、表格防错位规则（`.event-tbl` / `.risk-tbl`）及 07 节正反分色小节标（`h4.eval-sub.good / .bad`）。校验：`tools/probe.py` 16 档全过（0 溢出、0 折行、0 允许例外、1440px 非颜色计算样式与易宝基准一致）；正文内容、标题、篇数、入口页与 `assets/creation-log.js` 未动。

- **2026-12-28（四十七）**：《Pagsmile 公司分析报告》（`analysis/pagsmile-analysis.html`）a55 弃购事件事实核查与减法重构（`UPDATES.md` 同日 12:40 条目内续补，不重复计篇）：① 事实纠偏与减法重构：核实 2026-03 拟收购 a55 SCD 49% 已于 07 月因标的易主 RB Holding 终止未交割，08-06 获批收购 Microcash（Select Credit）补齐 SCD 牌照，11 月 A55 SCD 吊牌及涉非法博彩洗钱案与 Pagsmile 无关；将 a55 从 01 沿革、02 牌照表（整行删除）、03 产品表、05 转型支点与关键动态表、06 风险 04、07 尾部风险框（整框删除）/评价/SWOT/核心指标②彻底移除，仅在 02 表注留一句澄清、06 风险 05 一句侧证，并在 08 附录口径说明新增⑤统一收口；② 引用全量重排：删除原冗余 06 号引用，补录 Microcash 获批与 A55 吊牌执法背景汇总，全篇 199 处上标与附录 01–46 条重新顺延对齐（0 断链、0 悬空、0 直角引号）。校验：`tools/probe.py` 16 档全过（0 溢出、0 折行、0 允许例外）；标题、篇数、入口页与 `assets/creation-log.js` 未动。

- **2026-12-29（四十八）**：「行业分析」五篇公司分析报告手机端刊头顶栏左对齐与规范同步（纯技术维护，不计创作指数）：① 五篇报告（`analysis/yeepay-analysis.html`、`nexgo-analysis.html`、`useepay-analysis.html`、`pagsmile-analysis.html`、`payermax-analysis.html`）在 `@media(max-width:680px)` 中新增 `.mast-top{flex-direction:column}` 与 `.mast-date{text-align:left}`，消除窄屏折行后「独立研究笔记」右贴日期串边缘悬空的问题，使 `≤680px` 下品牌行、「独立研究笔记」、日期与地点行左缘对齐（`22px`），`≥744px` 保持单行右对齐；② 附录 A `@media(max-width:680px)` 基准规则同步补入上述两行。校验：五篇 `tools/probe.py` 16 档全过（0 溢出、0 折行、0 允许例外、1440px 非颜色计算样式一致）；正文内容、标题、篇数、入口页与 `assets/creation-log.js` 未动。

- **2026-12-30（四十九）**：《优时支付（UseePay）公司分析报告》（`analysis/useepay-analysis.html`）深度修订与品牌橙色板更新、易宝／Pagsmile／股份制银行三篇附录引用重排闭环，以及「行业分析」5 项规范沉淀：① UseePay 篇完成多轮算术与一手源核验、刊头主标题与导语重构、品牌橙色板替换（`--accent:#ff6600` / `--accent-d:#c44900` / `--accent-l:#fff3eb`，`.tag` 边框 `#ffd4b8`）、关键数据卡 `.kpi` 顶对齐与「1万」「10亿」量级放大及第 3 格底部说明精简、全文逻辑收口、评分卡「场景护城河」调至 `3.5`（综合 `3.1` / `2.8–3.4`）及 43 条引用按首次出现重排闭环；② 易宝（41 条 + 补全站内锚点 + 关键数据卡「3亿」放大与 `.kpi` 顶对齐）、Pagsmile（46 条 + 上标统一为易宝基线样式）、股份制银行（20 条，保留原上标样式）三篇完成引用重排与细节微调（纯技术维护，不计创作指数）；③ `CONFIG.md` 沉淀 5 项规范——引用上标与附录锚点统一（`9.2` / `附录 A` / `附录 B 十`）、关键数据卡 `.kpi` 顶对齐与万/亿量级字号规则（`9.3` / `附录 A` / `附录 B 十`）、`--accent*` 对比度分层（`9.5` 第 6 条，主色仍由维护者单独拍板）、评分卡改分四项联动自检（`9.3` / `附录 B 十`）、旧文修订保留初稿日期（第七章），同步更新 UseePay `.tag` 边框色为 `#ffd4b8`。校验：三篇行业分析 `tools/probe.py` 16 档全过（0 溢出、0 折行、0 例外），股份制银行 16 档横向溢出全 0；入口页展示名与日期未动，`UPDATES.md` 与 `assets/creation-log.js` 记 12-30 累计修订 2 篇。
