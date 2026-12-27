/* Awesome Zhuiju Pro — 交互层
   原生 JS，无依赖。动效统一走 transform / opacity，避免触发布局。 */
(() => {
  'use strict';

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const staticMode = reduce || new URLSearchParams(location.search).has('static');
  if (staticMode) document.documentElement.classList.add('no-motion');

  const state = {
    data: null,
    items: [],
    cat: 'all',
    q: '',
    page: 0,
    pageSize: 36,
    featured: [],
  };

  const els = {
    grid: $('#grid'),
    moreWrap: $('#moreWrap'),
    moreBtn: $('#moreBtn'),
    chips: $('#chips'),
    q: $('#q'),
    qCount: $('#qCount'),
    searchBox: $('#searchBox'),
    featuredGrid: $('#featuredGrid'),
    featCount: $('#featCount'),
    totalCount: $('#totalCount'),
    stats: $('#stats'),
    lastCheck: $('#lastCheck'),
    genAt: $('#genAt'),
    nav: $('#nav'),
    toolbar: $('#toolbar'),
    progress: $('#progressBar'),
    spotlight: $('#spotlight'),
    curtain: $('#curtain'),
  };

  // up 与 blocked 都算「能直开」：blocked 只是 Cloudflare 点一下，
  // 不该因为这一点被压到慢站后面
  const STATUS_RANK = { up: 0, blocked: 0, slow: 1, down: 2 };
  const STATUS_LABEL = { up: '在线', slow: '响应慢', blocked: '点开即用', down: '不支持' };

  /* ---------------- 标题逐字拆分（桌面端） ---------------- */
  function splitChars() {
    if (staticMode || innerWidth < 861) return;
    let n = 0;
    const walk = (node) => {
      [...node.childNodes].forEach((child) => {
        if (child.nodeType === 3) {
          const frag = document.createDocumentFragment();
          [...child.textContent].forEach((ch) => {
            const s = document.createElement('span');
            s.className = 'char';
            s.textContent = ch === ' ' ? '\u00a0' : ch;
            s.style.setProperty('--i', n++);
            frag.appendChild(s);
          });
          child.replaceWith(frag);
        } else if (child.nodeType === 1) {
          walk(child);
        }
      });
    };
    $$('.hero h1 .line > span').forEach((line) => walk(line));
    document.documentElement.classList.add('has-split');
  }

  /* ---------------- 数字滚动 ---------------- */
  function countUp(el, target, suffix = '', dur = 1400) {
    const dec = Number(el.dataset.decimals || 0);
    const fmt = (v) => (dec ? v.toFixed(dec) : Math.round(v)) + suffix;
    if (staticMode) { el.textContent = fmt(target); return; }
    const start = performance.now();
    const from = 0;
    const ease = (t) => 1 - Math.pow(1 - t, 3);
    (function tick(now) {
      const p = Math.min(1, (now - start) / dur);
      el.textContent = fmt(from + (target - from) * ease(p));
      if (p < 1) requestAnimationFrame(tick);
    })(performance.now());
  }

  /* ---------------- 揭示观察器 ---------------- */
  const revealIO = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const el = e.target;
      const d = Number(el.dataset.d || 0);
      if (d) {
        el.style.transitionDelay = d + 'ms';
        setTimeout(() => { el.style.transitionDelay = ''; }, d + 950);
      }
      el.classList.add('is-in');
      revealIO.unobserve(el);
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });

  function watchReveals(root = document) {
    $$('.reveal:not(.is-in)', root).forEach((el) => revealIO.observe(el));
  }

  /* ---------------- 卡片内容 ---------------- */
  function hostOf(url) {
    try { return new URL(url).host.replace(/^www\./, ''); } catch { return url; }
  }

  function statusDot(s) {
    return `<i class="status-dot ${s}" data-tip="${STATUS_LABEL[s] || s}"></i>`;
  }

  function latencyHTML(it) {
    if (it.kind === 'github') {
      return it.stars ? `<span class="lat">${(it.stars / 1000).toFixed(1)}k ★</span>` : '';
    }
    if (typeof it.latency !== 'number' || !it.latency) return '';
    const fast = it.latency < 2 ? ' fast' : '';
    return `<span class="lat${fast}">${it.latency.toFixed(2)}s</span>`;
  }

  function cardHTML(it, i = 0) {
    const tags = (it.tags || []).slice(0, 3)
      .map((t) => `<span class="tag">${escapeHTML(t)}</span>`).join('');
    const desc = it.desc ? escapeHTML(it.desc) : '';
    return `
      <a class="card reveal" data-d="${(i % 12) * 38}" href="${it.url}" target="_blank" rel="noopener noreferrer">
        <div class="card-top">
          ${statusDot(it.status)}
          <div style="min-width:0;flex:1">
            <h4 title="${escapeHTML(it.name)}">${escapeHTML(it.name)}</h4>
            <div class="host">${escapeHTML(hostOf(it.url))}</div>
          </div>
        </div>
        <p class="desc">${desc}</p>
        <div class="card-bottom">
          <div class="tags">${tags}</div>
          ${latencyHTML(it)}
        </div>
      </a>`;
  }

  function featHTML(it, i) {
    const rank = String(i + 1).padStart(2, '0');
    return `
      <a class="feat reveal" href="${it.url}" target="_blank" rel="noopener noreferrer">
        <div class="feat-rank">${rank}<small>${STATUS_LABEL[it.status] || ''}</small></div>
        <div class="feat-body">
          <h3>${escapeHTML(it.name)}</h3>
          <p>${escapeHTML(it.desc || '')}</p>
          <div class="feat-meta">
            ${statusDot(it.status)}
            <span>${escapeHTML(hostOf(it.url))}</span>
            ${latencyHTML(it)}
            <span class="arrow"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M7 17L17 7M9 7h8v8"/></svg></span>
          </div>
        </div>
      </a>`;
  }

  function escapeHTML(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  /* ---------------- 排序 ---------------- */
  function sortItems(list) {
    return [...list].sort((a, b) => {
      const sa = STATUS_RANK[a.status] ?? 4;
      const sb = STATUS_RANK[b.status] ?? 4;
      if (sa !== sb) return sa - sb;
      const la = typeof a.latency === 'number' && a.latency ? a.latency : 99;
      const lb = typeof b.latency === 'number' && b.latency ? b.latency : 99;
      return la - lb;
    });
  }

  /* ---------------- 筛选 ---------------- */
  function filtered() {
    const q = state.q.trim().toLowerCase();
    return state.items.filter((it) => {
      if (state.cat !== 'all' && it.category !== state.cat) return false;
      if (!q) return true;
      const hay = (it.name + ' ' + it.url + ' ' + (it.desc || '') + ' ' + (it.tags || []).join(' ')).toLowerCase();
      return hay.includes(q);
    });
  }

  /* ---------------- 渲染 ---------------- */
  function renderChips() {
    const counts = {};
    state.items.forEach((it) => { counts[it.category] = (counts[it.category] || 0) + 1; });
    const cats = state.data.categories || [];
    let html = `<button class="chip is-active" data-cat="all">全部<span class="n">${state.items.length}</span></button>`;
    cats.forEach((c) => {
      const n = counts[c.key] || 0;
      if (!n) return;
      html += `<button class="chip" data-cat="${c.key}">${escapeHTML(c.label)}<span class="n">${n}</span></button>`;
    });
    els.chips.innerHTML = html;
  }

  function renderFeatured() {
    const pool = state.items.filter((it) => it.kind !== 'github' && it.status !== 'down');
    // 精选池 = 人工认可的好站；里面严格按实测速度排，慢的自动靠后
    const curated = pool.filter((it) => it.featured);
    state.featured = sortItems(curated.length >= 12 ? curated : pool).slice(0, 32);
    els.featuredGrid.innerHTML = state.featured.map(featHTML).join('');
    els.featCount.textContent = state.featured.length + ' 个';
    watchReveals(els.featuredGrid);
  }

  function renderLive() {
    const list = $('#liveList');
    if (!list) return;
    const pool = state.items
      .filter((i) => i.status === 'up'
        && typeof i.latency === 'number' && i.latency > 0
        && !['endpoint', 'tvbox', 'iptv'].includes(i.category))
      .sort((a, b) => (b.featured ? 1 : 0) - (a.featured ? 1 : 0) || a.latency - b.latency)
      .slice(0, 5);
    list.innerHTML = pool.map((it, i) => `
      <div class="live-row" style="--i:${i}">
        <i class="status-dot ${it.status}"></i>
        <span class="host">${escapeHTML(hostOf(it.url))}</span>
        <span class="ms${it.latency < 1 ? ' good' : ''}">${it.latency.toFixed(2)}s</span>
      </div>`).join('');
    const t = $('#liveTime');
    if (t) t.textContent = humanTime(state.data.generated_at);
    const tot = $('#liveTotal');
    if (tot) {
      const total = typeof state.data.total === 'number' ? state.data.total : state.items.length;
      tot.textContent = `${state.items.length} / ${total} 可用`;
    }
  }

  function renderGrid(reset = true) {
    const list = filtered();
    if (reset) state.page = 0;
    const shown = list.slice(0, (state.page + 1) * state.pageSize);
    const paint = () => {
      els.grid.innerHTML = shown.map((it, i) => cardHTML(it, i)).join('');
      els.totalCount.textContent = list.length + ' 个';
      els.moreWrap.style.display = shown.length < list.length ? 'flex' : 'none';
      els.moreBtn.textContent = `加载更多（还有 ${list.length - shown.length} 个）`;
      showEmpty(!list.length);
      watchReveals(els.grid);
    };
    // 筛选/搜索时给网格一个极短的离场，避免内容「瞬间换脸」
    if (reset && els.grid.children.length && !staticMode) {
      els.grid.classList.add('is-swapping');
      setTimeout(() => {
        paint();
        els.grid.classList.remove('is-swapping');
      }, 130);
    } else {
      paint();
    }
  }

  function showEmpty(on) {
    let box = $('#emptyBox');
    if (on) {
      if (!box) {
        box = document.createElement('div');
        box.id = 'emptyBox';
        box.className = 'empty';
        box.innerHTML = '<strong>没有匹配的资源</strong>换个关键词，或点「全部」回到完整清单。';
        els.grid.after(box);
      }
    } else if (box) {
      box.remove();
    }
  }

  /* ---------------- 搜索 ---------------- */
  let qTimer = null;
  els.q.addEventListener('input', () => {
    const v = els.q.value;
    els.searchBox.classList.toggle('has-value', !!v.trim());
    clearTimeout(qTimer);
    qTimer = setTimeout(() => {
      state.q = v;
      const n = filtered().length;
      els.qCount.textContent = n;
      renderGrid(true);
    }, 130);
  });

  /* ---------------- 分类 ---------------- */
  els.chips.addEventListener('click', (e) => {
    const btn = e.target.closest('.chip');
    if (!btn) return;
    $$('.chip', els.chips).forEach((c) => c.classList.toggle('is-active', c === btn));
    state.cat = btn.dataset.cat;
    renderGrid(true);
    const top = els.toolbar.getBoundingClientRect().top + scrollY - 62;
    if (scrollY > top) scrollTo({ top, behavior: reduce ? 'auto' : 'smooth' });
  });

  /* ---------------- 加载更多 ---------------- */
  els.moreBtn.addEventListener('click', () => {
    state.page += 1;
    const list = filtered();
    const shown = list.slice(0, (state.page + 1) * state.pageSize);
    const before = els.grid.children.length;
    els.grid.innerHTML = shown.map((it, i) => cardHTML(it, i)).join('');
    els.moreWrap.style.display = shown.length < list.length ? 'flex' : 'none';
    els.moreBtn.textContent = `加载更多（还有 ${list.length - shown.length} 个）`;
    watchReveals(els.grid);
    void before;
  });

  /* ---------------- 顶部跳转 ---------------- */
  $$('[data-jump]').forEach((a) => {
    a.addEventListener('click', () => {
      const cat = a.dataset.jump;
      const chip = $(`.chip[data-cat="${cat}"]`, els.chips);
      if (chip) chip.click();
    });
  });

  /* ---------------- 滚动进度 / 导航 / 工具条 ---------------- */
  let ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      const h = document.documentElement;
      const y = h.scrollTop || scrollY;
      const max = h.scrollHeight - h.clientHeight;
      const p = max > 0 ? (y / max) * 100 : 0;
      els.progress.style.setProperty('--p', p + '%');
      els.nav.classList.toggle('is-stuck', y > 40);
      const tb = els.toolbar.getBoundingClientRect();
      els.toolbar.classList.toggle('is-stuck', tb.top <= 62);
      if (!staticMode) {
        // 视差：光晕下移、标题上移淡出，制造纵深
        const aurora = document.querySelector('.aurora');
        if (aurora) aurora.style.translate = `0 ${Math.min(y * 0.16, 220)}px`;
        const heroMain = document.querySelector('.hero-main');
        if (heroMain && y < 900) {
          heroMain.style.translate = `0 ${y * -0.055}px`;
          heroMain.style.opacity = String(Math.max(0, 1 - y / 720));
        }
      }
      ticking = false;
    });
  }
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---------------- 光标柔光 + 卡片倾斜 ---------------- */
  if (!reduce && matchMedia('(pointer:fine)').matches) {
    document.body.classList.add('has-pointer');
    let sx = innerWidth / 2, sy = innerHeight / 2, cx = sx, cy = sy;
    addEventListener('pointermove', (e) => { sx = e.clientX; sy = e.clientY; }, { passive: true });
    (function loop() {
      cx += (sx - cx) * 0.09;
      cy += (sy - cy) * 0.09;
      els.spotlight.style.transform = `translate3d(${cx - 260}px, ${cy - 260}px, 0)`;
      requestAnimationFrame(loop);
    })();

    // 卡片内高光跟随 + 轻微倾斜
    document.addEventListener('pointermove', (e) => {
      const card = e.target.closest('.card, .feat');
      if (!card) return;
      const r = card.getBoundingClientRect();
      const mx = ((e.clientX - r.left) / r.width) * 100;
      const my = ((e.clientY - r.top) / r.height) * 100;
      card.style.setProperty('--mx', mx + '%');
      card.style.setProperty('--my', my + '%');
      if (card.classList.contains('feat')) {
        const rx = (my - 50) / 50 * -2.4;
        const ry = (mx - 50) / 50 * 2.4;
        card.style.transform = `perspective(900px) rotateX(${rx}deg) rotateY(${ry}deg) translateY(-3px)`;
      } else {
        // 普通卡片：磁吸——朝光标方向轻微位移
        card.style.translate = `${((mx - 50) * 0.035).toFixed(2)}px ${((my - 50) * 0.045).toFixed(2)}px`;
      }
    }, { passive: true });
    document.addEventListener('pointerleave', (e) => {
      const card = e.target.closest && e.target.closest('.feat');
      if (card) card.style.transform = '';
    }, true);
    document.addEventListener('pointerout', (e) => {
      const card = e.target.closest && e.target.closest('.feat');
      if (card && !card.contains(e.relatedTarget)) card.style.transform = '';
    }, true);
    document.addEventListener('pointerout', (e) => {
      const card = e.target.closest && e.target.closest('.card');
      if (card && !card.contains(e.relatedTarget)) card.style.translate = '';
    }, true);
  }

  /* ---------------- 主题 ---------------- */
  const THEME_KEY = 'zhuiju-theme';
  function setTheme(t) {
    document.documentElement.dataset.theme = t;
    document.documentElement.classList.toggle('dark', t === 'dark');
    document.querySelector('meta[name="theme-color"]')
      ?.setAttribute('content', t === 'dark' ? '#262624' : '#faf9f5');
    try { localStorage.setItem(THEME_KEY, t); } catch {}
  }
  (function initTheme() {
    const forced = new URLSearchParams(location.search).get('theme');
    if (forced === 'dark' || forced === 'light') { setTheme(forced); return; }
    let t = null;
    try { t = localStorage.getItem(THEME_KEY); } catch {}
    // 品牌默认亮色（Claude 纸感）；仅在用户手动切换后记忆
    if (!t) t = 'light';
    setTheme(t);
  })();
  $('#themeBtn').addEventListener('click', () => {
    setTheme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark');
  });

  /* ---------------- 启动 ---------------- */
  function humanTime(iso) {
    if (!iso) return '此前';
    const d = new Date(iso);
    const diff = (Date.now() - d.getTime()) / 1000;
    if (diff < 120) return '刚刚';
    if (diff < 3600) return Math.floor(diff / 60) + ' 分钟前';
    if (diff < 86400) return Math.floor(diff / 3600) + ' 小时前';
    return `${d.getMonth() + 1} 月 ${d.getDate()} 日`;
  }

  async function boot() {
    try {
      const res = await fetch('data.json', { cache: 'no-cache' });
      if (!res.ok) throw new Error('data.json ' + res.status);
      const data = await res.json();
      state.data = data;
      // 只保留可用（down 的直接不展示，符合"只放可用的"）
      state.items = (data.items || []).filter((it) => it.status !== 'down');
    } catch (err) {
      els.curtain.querySelector('span').textContent = '数据加载失败，请刷新';
      console.error(err);
      return;
    }

    const stats = state.data.stats || {};
    // 统计数字
    const nums = $$('.stat-num', els.stats);
    const total = typeof state.data.total === 'number' ? state.data.total : state.items.length;
    const usable = state.items.length;
    if (nums[0]) { nums[0].dataset.count = total; }
    if (nums[1]) { nums[1].dataset.count = usable; }
    if (nums[2]) { nums[2].dataset.count = (state.data.categories || []).filter(c => state.items.some(i => i.category === c.key)).length || 16; }
    if (nums[3]) { nums[3].dataset.count = stats.median_latency ?? 3; }

    els.lastCheck.textContent = humanTime(state.data.generated_at);
    els.genAt.textContent = '数据更新于 ' + humanTime(state.data.generated_at);

    renderChips();
    renderFeatured();
    renderLive();
    renderGrid(true);
    watchReveals();

    requestAnimationFrame(() => {
      $('#hero').classList.add('is-in');
      nums.forEach((el) => {
        const target = parseFloat(el.dataset.count) || 0;
        countUp(el, target, el.dataset.suffix || '');
      });
    });

    setTimeout(() => els.curtain.classList.add('is-done'), reduce ? 60 : 420);

    // 兜底：无滚动输入或 observer 未触发时，2.6s 后强制显示已渲染内容
    setTimeout(() => {
      $$('.reveal:not(.is-in)').forEach((el) => el.classList.add('is-in'));
    }, 2600);
  }

  splitChars();
  boot();
})();
