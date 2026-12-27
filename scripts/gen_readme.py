#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 data/resources.json 生成 README.md（只列可用资源）"""
import json, os
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'resources.json')
OUT = os.path.join(ROOT, 'README.md')

REPO = 'kanpian-hunter'
OWNER = os.environ.get('GITHUB_REPOSITORY_OWNER', 'yourname')
SITE = os.environ.get('SITE_URL', f'https://{OWNER}.github.io/{REPO}/')

STATUS_ICON = {'up': '🟢', 'slow': '🟡', 'blocked': '🟠', 'down': '🔴'}
STATUS_TEXT = {'up': '在线', 'slow': '响应慢', 'blocked': '需验证', 'down': '失效'}

CAT_ORDER = ['online', 'official', 'anime', 'overseas', 'short', 'download', 'pansou',
             'app', 'tvbox', 'iptv', 'endpoint', 'subtitle', 'ai', 'cms', 'repo', 'nav']
CAT_ANCHOR = {
    'online': '在线观影', 'official': '正版免费', 'anime': '动漫番剧', 'overseas': '海外剧集',
    'short': '短剧漫剧', 'download': '4K与磁力', 'pansou': '网盘搜索', 'app': '影视APP',
    'tvbox': '盒子接口', 'iptv': '直播源', 'endpoint': '直连接口', 'subtitle': '字幕站',
    'ai': 'AI找片', 'cms': '采集与自建', 'repo': '源仓库', 'nav': '导航发布',
}


def esc(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ').strip()


def main():
    with open(DATA, encoding='utf-8') as f:
        data = json.load(f)
    items = [i for i in data['items'] if i.get('status') != 'down']
    total = data.get('total') or len(items)
    usable = len(items)
    stats = data.get('stats') or {}
    by_cat = {}
    for it in items:
        by_cat.setdefault(it['category'], []).append(it)
    for k in by_cat:
        by_cat[k].sort(key=lambda x: ({'up': 0, 'slow': 1, 'blocked': 2}.get(x['status'], 3),
                                      x.get('latency') or 99))
    # 与前端同口径：精选池内按「能否直开 → 实测耗时」排，慢的靠后
    feat = sorted(
        [i for i in items if i.get('featured') and i.get('kind') != 'github'],
        key=lambda x: (0 if x['status'] in ('up', 'blocked') else 1, x.get('latency') or 99),
    )[:32]

    gen = data.get('generated_at', '')
    try:
        dt = datetime.strptime(gen, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
        gen_local = dt.astimezone(timezone(timedelta(hours=8))).strftime('%Y-%m-%d %H:%M')
    except Exception:
        gen_local = gen

    L = []
    A = L.append
    A('<div align="center">')
    A('')
    A('<img src="docs/assets/logo.svg" width="86" height="86" alt="Kanpian Hunter" />')
    A('')
    A('# Kanpian Hunter')
    A('')
    A('### 免费无广告的追剧资源指南')
    A('')
    A('<p>')
    A('  <strong>收录范围</strong><br>')
    A('  🎬 在线观影 · 动漫番剧 · 海外剧集 · 短剧<br>')
    A('  📦 4K 磁力 · 网盘搜索 · 字幕站 · 影视 APP<br>')
    A('  📡 TVBox 接口 · IPTV 直播源 · 开源项目与采集源')
    A('</p>')
    A('')
    A(f'<a href="{SITE}"><img src="https://img.shields.io/badge/网站-在线浏览-C96442?style=for-the-badge" alt="网站" /></a>')
    A(f'<a href="data/resources.json"><img src="https://img.shields.io/badge/资源收录-{total}-3D3929?style=flat-square" alt="资源数" /></a>')
    A(f'<img src="https://img.shields.io/badge/今日可用-{usable}-788C5D?style=flat-square" alt="存活率" />')
    A('<a href="LICENSE"><img src="https://img.shields.io/badge/许可-MIT-6E6D68?style=flat-square" alt="许可" /></a>')
    A('<img src="https://img.shields.io/badge/检测-每天一次-C96442?style=flat-square" alt="检测" />')
    A('')
    A(f'<sub>最近一次全网检测：<strong>{gen_local}</strong>（北京时间）· 共 {total} 条收录 · 当前 {usable} 条可用</sub>')
    A('')
    A('</div>')
    A('')
    A('---')
    A('')
    A('## 这份清单和别的不一样在哪')
    A('')
    A('| | 常见影视导航清单 | 本仓库 |')
    A('|---|---|---|')
    A(f'| 收录量 | 几十条 | **{total} 条**（当前 {usable} 条可用），16 个分类 |')
    A('| 有效性 | 靠人工不定期维护 | **每天自动巡检**，HTTP 状态 + 响应耗时全部记录在案 |')
    A('| 失效处理 | 留在清单里 | 连续失效自动从清单移除，数据里保留历史 |')
    A('| 数据形态 | 只有 Markdown | **结构化 JSON**，可被任何程序消费 |')
    A('| 覆盖面 | 只有在线站 | 在线站 + 磁力 + 网盘 + 字幕 + APP + TVBox + IPTV + 采集源 |')
    A('| 前端 | 无 | **Claude 设计系统的静态站**，可搜索、可筛选、明暗双主题 |')
    A('')
    A('> 状态图例：🟢 在线（3 秒内响应）　🟡 响应慢（3 秒以上）　🟠 需人机验证（浏览器点一下即进）')
    A('')
    A('## 目录')
    A('')
    for key in CAT_ORDER:
        if key in by_cat:
            A(f'- [{CAT_ANCHOR[key]}](#{CAT_ANCHOR[key]})（{len(by_cat[key])}）')
    A('- [检测机制](#检测机制)')
    A('- [参与贡献](#参与贡献)')
    A('- [免责声明](#免责声明)')
    A('')
    A('## 精选')
    A('')
    A('综合画质、片源与实测加载速度挑出来的第一批，不想挑就直接从这里点。')
    A('')
    A('| # | 站点 | 域名 | 说明 | 状态 | 响应 |')
    A('|---:|---|---|---|---|---|')
    for i, it in enumerate(feat, 1):
        host = it['url'].replace('https://', '').rstrip('/')
        lat = f"{it['latency']}s" if it.get('latency') else '—'
        link = f'<a href="{it["url"]}" target="_blank" rel="noopener">{esc(it["name"])}</a>'
        A(f"| {i} | **{link}** | `{host}` | {esc(it['desc'])[:56]} | {STATUS_ICON.get(it['status'], '')} | {lat} |")
    A('')

    for key in CAT_ORDER:
        if key not in by_cat:
            continue
        rows = by_cat[key]
        A(f'## {CAT_ANCHOR[key]}')
        A('')
        A(f'共 **{len(rows)}** 条，按状态与响应速度排序。')
        A('')
        A('| 站点 | 链接 | 说明 | 状态 | 响应 |')
        A('|---|---|---|---|---|')
        for it in rows:
            host = it['url'].replace('https://', '').rstrip('/')
            lat = f"{it['latency']}s" if it.get('latency') else '—'
            desc = esc(it['desc'])[:60]
            if it.get('kind') == 'github':
                desc = f"⭐ {it.get('stars', 0):,} · {desc}"[:64]
            link = f'<a href="{it["url"]}" target="_blank" rel="noopener">{esc(host)}</a>'
            A(f"| {esc(it['name'])} | {link} | {desc} | {STATUS_ICON.get(it['status'], '')} | {lat} |")
        A('')

    A('## 检测机制')
    A('')
    A('```')
    A('每天 00:00（北京时间）· GitHub Actions')
    A('  ├─ scripts/build_data.py   合并数据源，重建 resources.json')
    A('  ├─ scripts/check.py        并发探测每一条资源（24 线程 / 12s 超时）')
    A('  │    ├─ 2xx           → 🟢 在线')
    A('  │    ├─ 2xx 但 >3s    → 🟡 响应慢')
    A('  │    ├─ 401/403/429   → 🟠 需人机验证')
    A('  │    └─ 超时/连接失败 → 失败后走代理重试一轮，仍失败记 🔴')
    A('  ├─ scripts/gen_readme.py   重新生成本文件')
    A('  └─ git commit + push       前端数据同步更新')
    A('```')
    A('')
    A('判定口径写在 `scripts/check.py` 里，改判定规则只需要改这一个文件。')
    A('所有历史状态都能在 git 提交记录里回溯。')
    A('')
    A('## 数据结构')
    A('')
    A('```json')
    A('{')
    A('  "id": "mtyy1.com",')
    A('  "name": "麦田影院",')
    A('  "url": "https://mtyy1.com",')
    A('  "category": "online",')
    A('  "desc": "好看的电影电视剧，海量高清影视免费在线观看",')
    A('  "tags": ["国产剧", "多线路"],')
    A('  "status": "up",')
    A('  "latency": 2.57,')
    A('  "checked_at": "2026-12-27T05:35:00Z"')
    A('}')
    A('```')
    A('')
    A('完整字段见 [`data/resources.json`](data/resources.json)。')
    A('')
    A('## 参与贡献')
    A('')
    A('1. **补充新站**：编辑 `data/extra_sites.json` 加一条，或直接在 Issue 里贴域名。')
    A('2. **报告失效**：开 Issue 选「资源失效」模板，附上域名与你的网络环境。')
    A('3. **改判定规则**：改 `scripts/check.py` 里的状态判定，附上理由。')
    A('4. **改进前端**：`docs/` 是纯静态页面，改完直接提 PR，不用构建。')
    A('')
    A('提交前请确认：不是付费订阅站、不是只放广告的空壳、能实际播放。')
    A('')
    A('## 免责声明')
    A('')
    A('- 本仓库只做资源索引与可用性记录，**不存储、不托管、不转码任何影片**。')
    A('- 所有链接指向第三方站点，内容版权归各自权利人所有。')
    A('- 收录不代表推荐其商业模式；请自行判断并遵守所在地法律。')
    A('- 若权利方认为某条索引不当，开 Issue 或邮件告知，会立即移除。')
    A('')
    A('---')
    A('')
    A('<div align="center">')
    A('<sub>每日自动检测 · 数据公开 · MIT License</sub>')
    A('</div>')

    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L))
    print('README written:', OUT, len(L), 'lines,', len(items), 'items')


if __name__ == '__main__':
    main()
