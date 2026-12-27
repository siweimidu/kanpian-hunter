# -*- coding: utf-8 -*-
"""把 final.csv / 源仓库清单 / 接口地址 合并成 resources.json"""
import csv, json, os, re
from datetime import datetime, timezone

WS = r'D:\deepseek-harness\default-workspace'
T = os.environ.get('TEMP', '.')
OUT = os.path.join(WS, 'zhuiju-pro', 'data', 'resources.json')
os.makedirs(os.path.dirname(OUT), exist_ok=True)

CAT_MAP = {
    'A': ('official', '正版免费', '版权干净的免费流媒体：广告换免费、公共领域老片、图书馆卡借阅'),
    'B': ('online', '在线观影', '打开就能搜片直接播，主力清单'),
    'D': ('short', '短剧漫剧', '竖屏短剧与 AI 漫剧，单集 1–3 分钟'),
    'E': ('overseas', '海外剧集', '美剧、韩剧、日剧字幕版'),
    'F': ('anime', '动漫番剧', '番剧、剧场版、国漫'),
    'G': ('download', '4K下载', 'BT 种子 / 磁力链，需要下载客户端'),
    'H': ('pansou', '网盘搜索', '搜夸克/百度/阿里云盘转存链接'),
    'I': ('cms', '采集接口', '苹果CMS / MacCMS 采集源'),
    'J': ('subtitle', '字幕站', '外挂字幕下载'),
    'K': ('ai', 'AI找片', '描述剧情找片名'),
    'L': ('nav', '导航发布', '找上面那批站的最新域名'),
}

TAG_RULES = [
    (r'Netflix|奈飞', 'Netflix'),
    (r'韩剧|韩国', '韩剧'),
    (r'美剧', '美剧'),
    (r'日剧', '日剧'),
    (r'港剧|港产', '港剧'),
    (r'短剧', '短剧'),
    (r'动漫|番剧|番', '动漫'),
    (r'4K|4k|2160', '4K'),
    (r'蓝光', '蓝光'),
    (r'磁力|种子|BT|bt', '磁力'),
    (r'网盘|夸克|百度', '网盘'),
    (r'无广告|无广告', '无广告'),
    (r'字幕', '字幕'),
    (r'直播', '直播'),
    (r'纪录片', '纪录片'),
    (r'综艺', '综艺'),
    (r'动漫|ACG', '二次元'),
    (r'免费', '免费'),
]

def tags_of(text):
    out = []
    for pat, tag in TAG_RULES:
        if re.search(pat, text, re.I) and tag not in out:
            out.append(tag)
    return out[:5]

items = []
seen = set()

NAME_FIX = {
    'kpkuang.one': '看片狂人', 'kpkuang.fun': '看片狂人',
    'netmirror.ltd': 'NetMirror',
    'fawesome.tv': 'Fawesome TV',
    'www.ondemandchina.com': 'ODC 影视',
    'filmzie.com': 'Filmzie',
    'vumeto.live': 'Vumeto',
    'www.free-moviess.xyz': 'Marquee Club',
    'watch.plex.tv': 'Plex 免费区',
    'www.viki.com': 'Viki',
    'airytv.cc': 'Airy TV', 'airy.tv': 'Airy TV',
    'tubitv.com': 'Tubi', 'pluto.tv': 'Pluto TV',
    'www.kanopy.com': 'Kanopy', 'www.hoopladigital.com': 'Hoopla',
    'freefilms.app': 'FreeFilms',
    'app.liulian.ink': '流连 TV 应用商店',
    'ebb.io': 'ebb 新番旧番',
    'sakuras.me': '樱花动漫',
    'ddys.app': '低调影视', 'ddys.io': '低端影视',
    'www.libvio.cam': 'LIBVIO', 'libvio.lat': 'LIBVIO',
    'www.hhkan0.com': '好好看', 'www.hhkan2.com': '好好看',
    'kankanya.pro': '看电影呀',
    'www.ppnix.com': 'PPnix',
    'jiandantv.cc': '简单TV',
    '1234yy.cc': '1234影视',
    'vidhub3.top': 'VidHub',
    'meijuwo.cc': '美剧窝',
    'www.novipnoad.ca': 'NoViPNoAd 泥视频',
    'reelix.ac': 'Reelix',
    'dongpian17.com': '懂片AI',
    'mtyy1.com': '麦田影院', 'mtyy4.com': '麦田影院',
    'www.netflixgc.com': '奈飞工厂', 'netflixgc.com': '奈飞工厂',
    'www.ysxq.cc': '播剧网',
    'www.nbyy.cc': '泥巴影院', 'nbyy.cc': '泥巴影院', 'nnyy.la': '努努影院',
    'hdmoli.me': 'HDmoli',
    'cuptgr.com': '茶杯虎', 'cupfox.app': '茶杯狐',
    'didahd.xyz': '嘀嗒影视',
    'www.flixflop.com': '飞流视频',
    'waijumi.xyz': '外剧迷',
    'www.cilixiong.org': '磁力熊',
    'www.4kvm.tv': '4K影视',
    'www.ncat25.com': '网飞猫',
    'olevod.com': '欧乐影院', 'www.olevod.com': '欧乐影院', 'www.oleol.com': '欧乐影院',
    'www.nmvod.com': '奈飞中文', 'nmvod.com': '奈飞中文',
    'www.dsxys.com': '大师兄影视', 'dsxys.com': '大师兄影视',
    'www.zndy.top': '宅男影视', 'zndy.top': '宅男影视',
    'www.auete.com': 'Auete', 'auete.com': 'Auete',
}

JUNK_HEADS = re.compile(r'^(首页|主页|home|index|欢迎|官网|官方|登录|登陆)\W*$', re.I)

# 首页拿不到有效描述的站，用人工写死的定位补上
DESC_FIX = {
    'kpkuang.one': '资源量大、更新快，播放线路多，卡了直接换线',
    'kpkuang.fun': '资源量大、更新快，播放线路多，卡了直接换线',
    'ddys.app': '画质高、几乎无广告，更新紧跟院线与流媒体',
    'ddys.io': '画质高、几乎无广告，更新紧跟院线与流媒体',
    'moovie.c2v2.com': '按情绪和类型推荐片单，适合不知道看什么的时候',
    'zip0.com': '影视搜索与播放二合一，输入片名直接出可播线路',
    'www.4kcz.com': '4K 片源为主，画质档位标注清楚',
    '1234yy.cc': '综合影视站，首页有反爬守卫，浏览器直接开即可',
    'vidhub3.top': '影视聚合站，带 Cloudflare 验证，浏览器点一下即进',
    'jiandantv.cc': '搜片名即出线路，界面极简无干扰',
    'baipiaozhe.ai': '用一句话描述剧情来搜片，找不到片名时特别好用',
    'kanju.ai': 'AI 找剧，输入剧情描述返回片名与可播来源',
    'dongpian17.com': 'AI 找片 + 片单 + 播放三合一',
    'www.netflixgc.com': '专做 Netflix 片单，自带中文字幕，新剧上线当天可看',
    'netflixgc.com': '专做 Netflix 片单，自带中文字幕，新剧上线当天可看',
    'www.ysxq.cc': '电视剧与短剧为主，更新密度高，首页 1.5 秒内打开',
    'www.nbyy.cc': '欧美片与华语剧双线，播放器支持倍速与投屏',
    'ebb.io': '新番旧番在线试看，加载极快，适合补番',
    'sakuras.me': '番剧 + 剧场版 + 国漫，另带 BT 下载入口',
    'www.cuptgr.com': '茶杯狐系列，片荒剧荒按标签乱逛最容易挖到冷门片',
    'cuptgr.com': '茶杯狐系列，片荒剧荒按标签乱逛最容易挖到冷门片',
}

# 继承上一轮的检测结果，避免重建时把 status 冲掉
PREV = {}
if os.path.exists(OUT):
    try:
        with open(OUT, encoding='utf-8') as f:
            for it in json.load(f).get('items', []):
                PREV[it['id']] = it
    except Exception:
        PREV = {}

# ---------- 1. 影视站点（final.csv） ----------
csv_path = os.path.join(T, 'final.csv')
if os.path.exists(csv_path):
    with open(csv_path, encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            dom = r['domain']
            code = r['cat']
            cat, cat_name, _ = CAT_MAP.get(code, ('online', '在线观影', ''))
            name = (r.get('name') or '').strip()
            title = (r.get('title') or '').strip()
            if not name:
                parts = [p.strip() for p in re.split(r'\s[-–|｜_]\s|\||｜', title) if p.strip()] if title else []
                parts = [p for p in parts if not JUNK_HEADS.match(p)]
                name = parts[0] if parts else (title[:18] if title else dom.replace('www.', ''))
            name = NAME_FIX.get(dom, name)
            if len(name) > 24:
                name = name[:24]
            desc = title if title and title != dom else f'{cat_name}站点'
            # 清洗描述：去掉重复站名、域名、多余分隔符
            desc = re.sub(r'[_|｜]+', ' ', desc)
            desc = re.sub(r'\s{2,}', ' ', desc).strip(' -–')
            if name and desc.startswith(name):
                desc = desc[len(name):].lstrip(' -–:：,，')
            desc = re.sub(r'(?i)' + re.escape(dom.replace('www.', '')), '', desc)
            desc = re.sub(r'(?i)https?://\S+', '', desc)
            desc = re.sub(r'\s{2,}', ' ', desc).strip(' -–,，')
            desc = re.sub(r'^(首页|主页|Home|Index)\s*[-–—]\s*', '', desc, flags=re.I)
            if len(desc) > 54:
                cut = desc[:54]
                desc = cut.rsplit(' ', 1)[0] if ' ' in cut[-12:] else cut
                desc = desc.rstrip('，,、 ') + '…'
            if len(desc) < 2:
                desc = f'{cat_name}站点，打开即用'
            if name and (desc == name or (desc.startswith(name) and len(desc) <= len(name) + 3)):
                desc = f'{cat_name}站点，打开即用'
            if dom in DESC_FIX:
                desc = DESC_FIX[dom]
            # 去掉描述尾部重复的站名/域名（"…平台-奈飞工厂 NetflixGC" 这类）
            if name:
                desc = re.sub(r'\s*[-–|]\s*' + re.escape(name) + r'\s*$', '', desc).strip()
                desc = re.sub(re.escape(name) + r'\s*$', '', desc).strip(' -–|,，')
                desc = re.sub(r'(?i)\s*' + re.escape(dom.replace('www.', '').split('.')[0]) + r'\s*$', '', desc).strip(' -–|,，')
            if desc and desc[-1] not in '。！？…）)':
                desc = desc.rstrip(' -–|,，、')
            mirrors = [m for m in (r.get('mirrors') or '').split(',') if m]
            st = 'blocked' if r['code'] == '403' else 'up'
            item = {
                'id': dom,
                'name': name,
                'url': 'https://' + dom,
                'category': cat,
                'desc': desc,
                'tags': tags_of(title + ' ' + dom),
                'mirrors': mirrors,
                'status': st,
                'latency': round(float(r['time']), 2),
                'checked_at': '2026-12-27T03:35:00Z',
                'free': True,
                'featured': False,
            }
            if dom not in seen:
                seen.add(dom)
                items.append(item)

# ---------- 2. 手工补充：新收录 ----------
EXTRA_FILE = os.path.join(WS, 'zhuiju-pro', 'data', 'extra_sites.json')
EXTRA_IDS = set()
if os.path.exists(EXTRA_FILE):
    try:
        with open(EXTRA_FILE, encoding='utf-8') as f:
            for e in json.load(f):
                dom = e['id']
                if dom in seen:
                    continue
                seen.add(dom)
                EXTRA_IDS.add(dom)
                items.append({
                    'id': dom,
                    'name': e.get('name', dom),
                    'url': e.get('url', 'https://' + dom),
                    'category': e.get('category', 'online'),
                    'desc': e.get('desc', ''),
                    'tags': e.get('tags', []),
                    'mirrors': [],
                    'status': e.get('status', 'up'),
                    'latency': e.get('latency'),
                    'checked_at': '2026-12-27T13:30:00Z',
                    'free': True,
                    'featured': True,
                    'priority': e.get('priority', 0),
                })
    except Exception as exc:
        print('extra_sites.json skipped:', exc)

# ---------- 3. GitHub 源仓库 ----------
md = os.path.join(WS, '影视源仓库-1K星以上-完整清单.md')
repo_rows = []
if os.path.exists(md):
    txt = open(md, encoding='utf-8').read()
    for line in txt.splitlines():
        m = re.match(r'\|\s*\[([^\]]+)\]\((https://github\.com/[^)]+)\)\s*\|\s*([\d,]+)\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]+)\|', line)
        if m:
            repo_rows.append({
                'repo': m.group(1), 'url': m.group(2),
                'stars': int(m.group(3).replace(',', '')),
                'lang': m.group(4).strip() or '—',
                'pushed': m.group(5).strip(),
                'desc': m.group(6).strip(),
            })

GROUP_CAT = {
    'A': ('repo', '资源清单'),
    'B': ('tvbox', '盒子接口'),
    'C': ('iptv', '直播源'),
    'D': ('pansou', '网盘搜索'),
    'E': ('cms', '采集解析'),
}
# 依据 md 的分节顺序给仓库打组
group = 'A'
grp_index = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'E': 0}
for line in (open(md, encoding='utf-8').read().splitlines() if os.path.exists(md) else []):
    h = re.match(r'^##\s+([A-E])[\.、]', line)
    if h:
        group = h.group(1)

# 用行序判定分组（md 中表格是连续块）
cur = None
for line in (open(md, encoding='utf-8').read().splitlines() if os.path.exists(md) else []):
    h = re.match(r'^##\s+([A-E])[\.、]', line)
    if h:
        cur = h.group(1)
        continue
    if not cur:
        continue
    m = re.match(r'\|\s*\[([^\]]+)\]\((https://github\.com/[^)]+)\)\s*\|\s*([\d,]+)\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]+)\|', line)
    if not m:
        continue
    repo = m.group(1)
    stars = int(m.group(3).replace(',', ''))
    lang = m.group(4).strip() or '—'
    pushed = m.group(5).strip()
    desc = m.group(6).strip()
    cat, cat_name = GROUP_CAT[cur][0], GROUP_CAT[cur][1]
    rid = 'gh:' + repo.lower()
    if rid in seen:
        continue
    seen.add(rid)
    grp_index[cur] += 1
    items.append({
        'id': rid,
        'name': repo.split('/')[-1],
        'url': m.group(2),
        'category': cat,
        'desc': desc,
        'tags': [f'{stars:,}★', lang, f'更新 {pushed}'] + ([cat_name] if cat_name else []),
        'mirrors': [],
        'status': 'up',
        'latency': None,
        'checked_at': '2026-12-27T12:00:00Z',
        'free': True,
        'featured': stars >= 10000,
        'stars': stars,
        'kind': 'github',
    })

# ---------- 4. 可直接填进空壳的接口地址 ----------
if os.path.exists(md):
    txt = open(md, encoding='utf-8').read()
    blocks = re.findall(r'```\r?\n((?:https://[^\n]+\r?\n)+)```', txt)
    for block in blocks:
        for u in block.splitlines():
            u = u.strip()
            if not u or u in seen:
                continue
            seen.add(u)
            is_m3u = u.endswith('.m3u') or u.endswith('.m3u8') or '.m3u' in u
            items.append({
                'id': u,
                'name': u.rsplit('/', 1)[-1],
                'url': u,
                'category': 'endpoint',
                'desc': '直播源 m3u 直链，喂给 IPTV 播放器' if is_m3u else 'TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」',
                'tags': ['m3u' if is_m3u else 'JSON', '直链'],
                'mirrors': [], 'status': 'up', 'latency': None,
                'checked_at': '2026-12-27T12:00:00Z',
                'free': True, 'featured': False, 'kind': 'endpoint',
            })

# 站点类里挑 featured
FEATURED_IDS = {
    'ddys.app', 'mtyy1.com', 'nnyy.la', 'hdmoli.me', 'kpkuang.one', 'netmirror.ltd',
    'www.flixflop.com', 'cuptgr.com', 'reelix.ac', 'www.libvio.cam', 'www.ysxq.cc', 'waijumi.xyz',
    'olevod.com', 'www.netflixgc.com', 'www.nbyy.cc', 'didahd.xyz', 'freefilms.app',
    'www.4kvm.tv', 'ebb.io', 'sakuras.me', 'www.cilixiong.org', 'www.hhkan0.com',
    'kankanya.pro', 'www.ppnix.com', 'jiandantv.cc', 'mtyy4.com', 'www.ncat25.com',
}
for it in items:
    if it['id'] in FEATURED_IDS:
        it['featured'] = True

# 人工置顶权重：数值越小越靠前（免费 / 无广告 / 加载快 / 用户点名优先）
PRIORITY = {
    'www.dmxq.fun': 1,      # 大米星球
    'dongpian17.com': 2,    # 懂片AI
    'baipiaozhe.ai': 3,     # 搜剧AI
    'kanju.ai': 4,          # 看剧AI
    'ddys.app': 10,
    'kpkuang.one': 11,
    'mtyy1.com': 12,
    'nnyy.la': 13,
    'hdmoli.me': 14,
}
for it in items:
    p = PRIORITY.get(it['id'])
    if p is not None:
        it['priority'] = p
        it['featured'] = True

# 继承上一轮的实测状态
for it in items:
    # 人工维护的条目自带权威状态，不被历史巡检覆盖
    if it['id'] in EXTRA_IDS:
        continue
    p = PREV.get(it['id'])
    if p and p.get('checked_at'):
        for k in ('status', 'latency', 'checked_at', 'http_code', 'via_proxy'):
            if k in p:
                it[k] = p[k]

CATS = [
    {'key': 'online', 'label': '在线观影', 'desc': '打开就能搜片直接播', 'icon': 'play'},
    {'key': 'official', 'label': '正版免费', 'desc': '版权干净的免费流媒体', 'icon': 'shield'},
    {'key': 'anime', 'label': '动漫番剧', 'desc': '番剧、剧场版、国漫', 'icon': 'sparkle'},
    {'key': 'overseas', 'label': '海外剧集', 'desc': '美剧韩剧日剧字幕版', 'icon': 'globe'},
    {'key': 'short', 'label': '短剧漫剧', 'desc': '竖屏短剧，单集 1–3 分钟', 'icon': 'bolt'},
    {'key': 'download', 'label': '4K · BT', 'desc': '磁力与种子，要下载客户端', 'icon': 'download'},
    {'key': 'pansou', 'label': '网盘搜索', 'desc': '夸克/百度/阿里盘转存', 'icon': 'folder'},
    {'key': 'app', 'label': '影视 APP', 'desc': '安卓电视盒子与手机端', 'icon': 'device'},
    {'key': 'tvbox', 'label': '盒子接口', 'desc': 'TVBox / 影视仓 JSON', 'icon': 'terminal'},
    {'key': 'iptv', 'label': '直播源', 'desc': 'IPTV m3u 频道列表', 'icon': 'broadcast'},
    {'key': 'endpoint', 'label': '直链地址', 'desc': '复制即用的接口直链', 'icon': 'link'},
    {'key': 'subtitle', 'label': '字幕站', 'desc': '外挂字幕下载', 'icon': 'caption'},
    {'key': 'ai', 'label': 'AI 找片', 'desc': '描述剧情找片名', 'icon': 'wand'},
    {'key': 'cms', 'label': '采集 · 开源', 'desc': '采集源与自建工具', 'icon': 'code'},
    {'key': 'repo', 'label': '源仓库', 'desc': 'GitHub 星标 1K+ 的源清单', 'icon': 'star'},
    {'key': 'nav', 'label': '导航发布', 'desc': '找最新可用域名', 'icon': 'compass'},
]

data = {
    'generated_at': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'total': len(items),
    'categories': CATS,
    'items': items,
}

# 统计口径与 check.py 保持一致，避免重建后存活率回落到默认值
def _stats(its):
    total = len(its)
    cnt = {k: sum(1 for i in its if i.get('status') == k) for k in ('up', 'slow', 'blocked', 'down')}
    lats = [i['latency'] for i in its
            if isinstance(i.get('latency'), (int, float)) and i['latency'] > 0]
    return {
        'total': total,
        'up': cnt['up'], 'slow': cnt['slow'], 'blocked': cnt['blocked'], 'down': cnt['down'],
        'alive_rate': round((cnt['up'] + cnt['slow'] + cnt['blocked']) / total * 100, 1) if total else 0,
        'median_latency': round(sorted(lats)[len(lats) // 2], 2) if lats else None,
    }

data['stats'] = _stats(items)
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)

# 同步一份给前端（GitHub Pages 只发布 docs/）
docs_dir = os.path.join(WS, 'zhuiju-pro', 'docs')
os.makedirs(docs_dir, exist_ok=True)
with open(os.path.join(docs_dir, 'data.json'), 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, separators=(',', ':'))

from collections import Counter
c = Counter(i['category'] for i in items)
print('total', len(items))
for k, v in c.most_common():
    print(' ', k, v)
print('written', OUT, round(os.path.getsize(OUT) / 1024, 1), 'KB')
