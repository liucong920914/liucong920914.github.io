/* ============================================================
   个人主页共享脚本：创作指数热力图
   数据在各页面自身的 window.CREATION_LOG 变量中（仅首页有）
   创作指数只统计知识库的更新，行业动态不计入
   ============================================================ */
(function () {
  /* ---------- 创作指数热力图（页面存在 #hm-grid 时渲染） ---------- */
  const grid = document.getElementById('hm-grid');
  if (!grid) return;

  const log = Array.isArray(window.CREATION_LOG) ? window.CREATION_LOG : [];
  const byDate = new Map();
  log.forEach(e => {
    if (!e || !e.date) return;
    const d = byDate.get(e.date) || { count: 0 };
    d.count += e.count || 1;
    byDate.set(e.date, d);
  });

  const pad = n => String(n).padStart(2, '0');
  const fmt = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  const WEEKDAY = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];

  const today = new Date();
  today.setHours(0, 0, 0, 0);
  const start = new Date(today);
  start.setDate(start.getDate() - 364);
  start.setDate(start.getDate() - start.getDay());

  const months = document.getElementById('hm-months');
  const weekStarts = [];
  const monthMarks = [];   // 每个「1 号」落在哪一列
  const frag = document.createDocumentFragment();
  const cur = new Date(start);
  let idx = 0;
  while (cur <= today) {
    if (cur.getDay() === 0) weekStarts.push(new Date(cur));
    const key = fmt(cur);
    const rec = byDate.get(key);
    const cell = document.createElement('span');
    cell.className = 'hm-cell' + (rec ? ' l' + Math.min(5, rec.count) : '');
    cell.title = `${key} ${WEEKDAY[cur.getDay()]}\n更新 ${rec ? rec.count : 0} 篇文档`;
    frag.appendChild(cell);
    if (cur.getDate() === 1) {
      monthMarks.push({ col: Math.floor(idx / 7), year: cur.getFullYear(), month: cur.getMonth() });
    }
    idx++;
    cur.setDate(cur.getDate() + 1);
  }
  grid.appendChild(frag);

  /* 月份标签：以第一个「1 号」和最后一个「1 号」所在列为锚点，
     两者之间的月份在这两列之间等距均分（不按各月实际天数，保证间距一致）。
     边界：窗口偶尔会跨到 13 个月（首尾是同一个月份），此时丢掉最左侧那个
     不完整的月份，保证标签不出现重复的月名。 */
  const W = weekStarts.length;
  const labels = [];
  if (monthMarks.length) {
    let a = monthMarks[0];
    const b = monthMarks[monthMarks.length - 1];
    let n = (b.year * 12 + b.month) - (a.year * 12 + a.month) + 1;
    if (n > 12 && monthMarks.length > 1) {
      a = monthMarks[1];
      n = (b.year * 12 + b.month) - (a.year * 12 + a.month) + 1;
    }
    for (let i = 0; i < n; i++) {
      labels.push({
        col: n === 1 ? a.col : a.col + (b.col - a.col) * i / (n - 1),
        text: ((a.month + i) % 12) + 1 + '月',
      });
    }
  }
  const labelEls = labels.map(l => {
    const sp = months.appendChild(document.createElement('span'));
    sp.textContent = l.text;
    return { el: sp, col: l.col };
  });

  // 格子尺寸自适应卡片宽度（撑满、无空白；窗口过窄时保持最小 9px 并横向滚动兜底）
  const heatBody = grid.closest('.heat-body');
  let cellPx = 12;
  function layoutLabels() {
    const colW = cellPx + 3;   // 列宽 = 格子宽 + gap
    labelEls.forEach(({ el, col }) => {
      const center = col * colW + cellPx / 2;
      const half = el.offsetWidth / 2;
      const left = center - half;
      // 两端的标签贴住边界，避免溢出可视区
      const maxLeft = colW * W - 3 - el.offsetWidth;
      el.style.left = Math.max(0, Math.min(left, maxLeft)) + 'px';
    });
  }
  function fit() {
    const avail = heatBody.clientWidth;
    /* 列宽保留小数：Math.floor 取整会把 (avail - 间隙) / 53 的余量全部丢在右侧，
       大屏下这块余量能到二十几像素，右边缘就空出一条白边。
       不取整时 53 列正好铺满，右沿与图例「活跃」右沿、卡片内边界三者对齐。 */
    cellPx = Math.max(9, Math.min(17, (avail - (W - 1) * 3) / W));
    document.documentElement.style.setProperty('--hm-cell', cellPx + 'px');
    layoutLabels();
    pinToLatest();
  }

  /* 窄屏（53 列放不下、需容器内横滑）时，默认贴到最右端——
     先看到的应当是最近一年的末尾（今天所在的列），而不是一年前的开头。
     宽屏能完整铺满时不产生横向滚动，ScrollLeft 自然为 0，无需干预。 */
  function pinToLatest() {
    const overflow = heatBody.scrollWidth - heatBody.clientWidth;
    if (overflow > 0) heatBody.scrollLeft = overflow;
  }
  fit();
  window.addEventListener('resize', fit);
})();
