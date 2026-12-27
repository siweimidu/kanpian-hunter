#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
每天检测一次资源可用性。
- 只跑 HTTP(S) 站点与直链（GitHub 仓库条目跳过，它们不会挂）
- 判定：up / slow / blocked / down
- 结果写回 data/resources.json，并同步到 docs/data.json 供静态页读取
用法：
    python scripts/check.py            # 全量
    python scripts/check.py --limit 50 # 抽查
环境变量：
    HTTPS_PROXY  可选，有就走代理再测一轮失败项
"""
import json, os, ssl, sys, time, socket, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'resources.json')
DOCS = os.path.join(ROOT, 'docs', 'data.json')

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36')
TIMEOUT = 12
WORKERS = 24
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE


def probe(url, use_proxy=False):
    """返回 (status, latency_sec, http_code)"""
    req = urllib.request.Request(url, headers={
        'User-Agent': UA,
        'Accept': 'text/html,application/xhtml+xml,application/json,*/*',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    }, method='GET')
    opener = urllib.request.build_opener()
    if use_proxy:
        proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('HTTP_PROXY')
        if not proxy:
            return 'down', None, 0
        opener = urllib.request.build_opener(
            urllib.request.ProxyHandler({'http': proxy, 'https': proxy}))
    t0 = time.time()
    try:
        with opener.open(req, timeout=TIMEOUT) as r:
            r.read(2048)
            dt = round(time.time() - t0, 2)
            code = r.status
            return ('up' if dt < 3 else 'slow'), dt, code
    except urllib.error.HTTPError as e:
        dt = round(time.time() - t0, 2)
        if e.code in (401, 403, 405, 429, 503):
            return 'blocked', dt, e.code
        return 'down', dt, e.code
    except (urllib.error.URLError, socket.timeout, ssl.SSLError, ConnectionError):
        return 'down', None, 0
    except Exception:
        return 'down', None, 0


def check(item):
    if item.get('kind') in ('github',):
        return item, None
    url = item['url']
    st, lat, code = probe(url)
    if st == 'down':
        st2, lat2, code2 = probe(url, use_proxy=True)
        if st2 != 'down':
            st, lat, code = st2, lat2, code2
            item['via_proxy'] = True
        else:
            item.pop('via_proxy', None)
    else:
        item.pop('via_proxy', None)
    # 抖动保护：单次失败不直接判死，连续 2 轮失败才降级为 down
    if st == 'down':
        streak = int(item.get('fail_streak') or 0) + 1
        item['fail_streak'] = streak
        if streak < 2 and item.get('status') in ('up', 'slow', 'blocked'):
            item['flaky'] = True
            return item, (item['status'], item.get('latency'), 0)
    else:
        item['fail_streak'] = 0
        item.pop('flaky', None)
    return item, (st, lat, code)


def main():
    limit = None
    for a in sys.argv[1:]:
        if a.startswith('--limit'):
            limit = int(a.split('=')[-1]) if '=' in a else int(sys.argv[sys.argv.index(a) + 1])

    with open(DATA, encoding='utf-8') as f:
        data = json.load(f)
    items = data['items']
    targets = [i for i in items if i.get('kind') not in ('github',)]
    if limit:
        targets = targets[:limit]
    print(f'checking {len(targets)} / {len(items)} resources ...')

    now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    done = 0
    stats = {'up': 0, 'slow': 0, 'blocked': 0, 'down': 0}
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(check, it): it for it in targets}
        for fut in as_completed(futs):
            try:
                item, res = fut.result()
            except Exception:
                continue
            if res:
                st, lat, code = res
                item['status'] = st
                item['latency'] = lat
                item['http_code'] = code
                item['checked_at'] = now
                stats[st] = stats.get(st, 0) + 1
            done += 1
            if done % 40 == 0:
                print(f'  {done}/{len(targets)}  {stats}')

    data['generated_at'] = now
    data['stats'] = statistics(data['items'])
    with open(DATA, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)

    os.makedirs(os.path.dirname(DOCS), exist_ok=True)
    with open(DOCS, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))

    print('stats', data['stats'])
    print('written', DATA, 'and', DOCS)


def statistics(items):
    total = len(items)
    up = sum(1 for i in items if i.get('status') == 'up')
    slow = sum(1 for i in items if i.get('status') == 'slow')
    blocked = sum(1 for i in items if i.get('status') == 'blocked')
    down = sum(1 for i in items if i.get('status') == 'down')
    lats = [i['latency'] for i in items if isinstance(i.get('latency'), (int, float)) and i['latency'] > 0]
    return {
        'total': total,
        'up': up,
        'slow': slow,
        'blocked': blocked,
        'down': down,
        'alive_rate': round((up + slow + blocked) / total * 100, 1) if total else 0,
        'median_latency': round(sorted(lats)[len(lats) // 2], 2) if lats else None,
    }


if __name__ == '__main__':
    main()
