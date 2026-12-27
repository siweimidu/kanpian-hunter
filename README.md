<div align="center">

<img src="docs/assets/logo.svg" width="86" height="86" alt="Kanpian Hunter" />

# Kanpian Hunter

### 免费无广告的追剧资源指南

<p>
  <strong>收录范围</strong><br>
  🎬 在线观影 · 动漫番剧 · 海外剧集 · 短剧<br>
  📦 4K 磁力 · 网盘搜索 · 字幕站 · 影视 APP<br>
  📡 TVBox 接口 · IPTV 直播源 · 开源项目与采集源
</p>

<a href="https://siweimidu.github.io/kanpian-hunter/"><img src="https://img.shields.io/badge/网站-在线浏览-C96442?style=for-the-badge" alt="网站" /></a>
<a href="data/resources.json"><img src="https://img.shields.io/badge/资源收录-398-3D3929?style=flat-square" alt="资源数" /></a>
<img src="https://img.shields.io/badge/今日可用-391-788C5D?style=flat-square" alt="存活率" />
<a href="LICENSE"><img src="https://img.shields.io/badge/许可-MIT-6E6D68?style=flat-square" alt="许可" /></a>
<img src="https://img.shields.io/badge/检测-每天一次-C96442?style=flat-square" alt="检测" />

<sub>最近一次全网检测：<strong>2026-12-28 04:29</strong>（北京时间）· 共 398 条收录 · 当前 391 条可用</sub>

</div>

---

## 这份清单和别的不一样在哪

| | 常见影视导航清单 | 本仓库 |
|---|---|---|
| 收录量 | 几十条 | **398 条**（当前 391 条可用），16 个分类 |
| 有效性 | 靠人工不定期维护 | **每天自动巡检**，HTTP 状态 + 响应耗时全部记录在案 |
| 失效处理 | 留在清单里 | 连续失效自动从清单移除，数据里保留历史 |
| 数据形态 | 只有 Markdown | **结构化 JSON**，可被任何程序消费 |
| 覆盖面 | 只有在线站 | 在线站 + 磁力 + 网盘 + 字幕 + APP + TVBox + IPTV + 采集源 |
| 前端 | 无 | **Claude 设计系统的静态站**，可搜索、可筛选、明暗双主题 |

> 状态图例：🟢 在线（3 秒内响应）　🟡 响应慢（3 秒以上）　🟠 需人机验证（浏览器点一下即进）

## 目录

- [在线观影](#在线观影)（102）
- [正版免费](#正版免费)（13）
- [动漫番剧](#动漫番剧)（79）
- [海外剧集](#海外剧集)（19）
- [短剧漫剧](#短剧漫剧)（9）
- [4K与磁力](#4K与磁力)（20）
- [网盘搜索](#网盘搜索)（29）
- [影视APP](#影视APP)（1）
- [盒子接口](#盒子接口)（15）
- [直播源](#直播源)（35）
- [直连接口](#直连接口)（23）
- [字幕站](#字幕站)（7）
- [AI找片](#AI找片)（3）
- [采集与自建](#采集与自建)（7）
- [源仓库](#源仓库)（12）
- [导航发布](#导航发布)（17）
- [检测机制](#检测机制)
- [参与贡献](#参与贡献)
- [免责声明](#免责声明)

## 精选

综合画质、片源与实测加载速度挑出来的第一批，不想挑就直接从这里点。

| # | 站点 | 域名 | 说明 | 状态 | 响应 |
|---:|---|---|---|---|---|
| 1 | **<a href="https://kpkuang.one" target="_blank" rel="noopener">看片狂人</a>** | `kpkuang.one` | 资源量大、更新快，播放线路多，卡了直接换线 | 🟢 | 0.08s |
| 2 | **<a href="https://waijumi.xyz" target="_blank" rel="noopener">外剧迷</a>** | `waijumi.xyz` | 高品质追剧随时看 每日更新最新美剧韩剧日剧 | 🟢 | 0.13s |
| 3 | **<a href="https://app.liulian.ink" target="_blank" rel="noopener">流连 TV 应用商店</a>** | `app.liulian.ink` | 影视 / 电视盒子 APK 分发站，按分类下安卓端播放器与影视壳 | 🟢 | 0.13s |
| 4 | **<a href="https://freefilms.app" target="_blank" rel="noopener">FreeFilms</a>** | `freefilms.app` | 免费电影与剧集流媒体，多语言界面，无需注册 | 🟢 | 0.13s |
| 5 | **<a href="https://www.flixflop.com" target="_blank" rel="noopener">飞流视频</a>** | `www.flixflop.com` | 海量、优质、高清视频免费在线观看 | 🟢 | 0.21s |
| 6 | **<a href="https://www.nbyy.cc" target="_blank" rel="noopener">泥巴影院</a>** | `www.nbyy.cc` | 欧美片与华语剧双线，播放器支持倍速与投屏 | 🟢 | 0.24s |
| 7 | **<a href="https://www.ppnix.com" target="_blank" rel="noopener">PPnix</a>** | `www.ppnix.com` | 在线观看电影与电视剧，界面简洁 | 🟢 | 0.26s |
| 8 | **<a href="https://www.netflixgc.com" target="_blank" rel="noopener">奈飞工厂</a>** | `www.netflixgc.com` | 专做 Netflix 片单，自带中文字幕，新剧上线当天可看 | 🟢 | 0.27s |
| 9 | **<a href="https://www.libvio.cam" target="_blank" rel="noopener">LIBVIO</a>** | `www.libvio.cam` | 蓝光/4K 资源站，画质档位分得细；主域 libvio.lat，另有 .app/.pw 入口 | 🟢 | 0.35s |
| 10 | **<a href="https://kanju.ai" target="_blank" rel="noopener">看剧AI</a>** | `kanju.ai` | AI 找剧，输入剧情描述返回片名与可播来源 | 🟠 | 0.35s |
| 11 | **<a href="https://reelix.ac" target="_blank" rel="noopener">Reelix</a>** | `reelix.ac` | 电影 + 剧集 + 动漫一站式，多语言界面，字幕质量不错 | 🟢 | 0.36s |
| 12 | **<a href="https://jiandantv.cc" target="_blank" rel="noopener">简单TV</a>** | `jiandantv.cc` | 搜片名即出线路，界面极简无干扰 | 🟢 | 0.38s |
| 13 | **<a href="https://netmirror.ltd" target="_blank" rel="noopener">NetMirror</a>** | `netmirror.ltd` | Watch Free Movies & TV Series in HD (Official) | 🟢 | 0.41s |
| 14 | **<a href="https://didahd.xyz" target="_blank" rel="noopener">嘀嗒影视</a>** | `didahd.xyz` | 追剧神器 | 🟢 | 0.6s |
| 15 | **<a href="https://kankanya.pro" target="_blank" rel="noopener">看电影呀</a>** | `kankanya.pro` | 影视在线站，首页带人机验证，通过后直接搜片 | 🟢 | 0.62s |
| 16 | **<a href="https://ddys.app" target="_blank" rel="noopener">低调影视</a>** | `ddys.app` | 画质高、几乎无广告，更新紧跟院线与流媒体 | 🟢 | 0.65s |
| 17 | **<a href="https://dongpian17.com" target="_blank" rel="noopener">懂片AI</a>** | `dongpian17.com` | AI 找片 + 片单 + 播放三合一 | 🟠 | 0.73s |
| 18 | **<a href="https://baipiaozhe.ai" target="_blank" rel="noopener">搜剧AI</a>** | `baipiaozhe.ai` | 用一句话描述剧情来搜片，找不到片名时特别好用 | 🟠 | 0.76s |
| 19 | **<a href="https://mtyy1.com" target="_blank" rel="noopener">麦田影院</a>** | `mtyy1.com` | 好看的电影电视剧,海量高清影视免费在线观看 | 🟢 | 0.79s |
| 20 | **<a href="https://hdmoli.me" target="_blank" rel="noopener">HDmoli</a>** | `hdmoli.me` | 高清电影天堂 | 🟢 | 0.83s |
| 21 | **<a href="https://nnyy.la" target="_blank" rel="noopener">努努影院</a>** | `nnyy.la` | 免费在线影院，高清影视无广告观看 | 🟢 | 0.85s |
| 22 | **<a href="https://cuptgr.com" target="_blank" rel="noopener">茶杯虎</a>** | `cuptgr.com` | 茶杯狐系列，片荒剧荒按标签乱逛最容易挖到冷门片 | 🟢 | 0.86s |
| 23 | **<a href="https://www.hhkan0.com" target="_blank" rel="noopener">好好看</a>** | `www.hhkan0.com` | Netflix 新剧与韩国电影，更新快 | 🟢 | 0.87s |
| 24 | **<a href="https://ebb.io" target="_blank" rel="noopener">ebb 新番旧番</a>** | `ebb.io` | 新番旧番在线试看，加载极快，适合补番 | 🟢 | 1.07s |
| 25 | **<a href="https://sakuras.me" target="_blank" rel="noopener">樱花动漫</a>** | `sakuras.me` | 番剧 + 剧场版 + 国漫，另带 BT 下载入口 | 🟢 | 1.6s |
| 26 | **<a href="https://www.ysxq.cc" target="_blank" rel="noopener">播剧网</a>** | `www.ysxq.cc` | 电视剧与短剧为主，更新密度高，首页 1.5 秒内打开 | 🟡 | 6.1s |
| 27 | **<a href="https://www.dmxq.fun" target="_blank" rel="noopener">大米星球</a>** | `www.dmxq.fun` | 奈飞 Netflix 免费看，每天更新欧美日韩剧与最新韩国电影 | 🟡 | 6.14s |

## 在线观影

共 **102** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| Home | <a href="https://filmrise.com" target="_blank" rel="noopener">filmrise.com</a> | 在线观影站点，打开即用 | 🟢 | 0.06s |
| 洛雪TV · 影视推荐 | <a href="https://tv.lxyy.club" target="_blank" rel="noopener">tv.lxyy.club</a> | 在线观影站点，打开即用 | 🟢 | 0.07s |
| 看片狂人 | <a href="https://kpkuang.one" target="_blank" rel="noopener">kpkuang.one</a> | 资源量大、更新快，播放线路多，卡了直接换线 | 🟢 | 0.08s |
| Watch Free Documentaries | <a href="https://documentaryheaven.com" target="_blank" rel="noopener">documentaryheaven.com</a> | Online Documentary Heaven | 🟢 | 0.09s |
| 万幕影院- 免费高清电影与电视剧在线观看 | <a href="https://www.wmlia.com" target="_blank" rel="noopener">www.wmlia.com</a> | 无广告流畅追剧 | 🟢 | 0.1s |
| 选择类似电影和电视节目的最佳推荐服务 | <a href="https://leisidianying.com" target="_blank" rel="noopener">leisidianying.com</a> | 在线观影站点，打开即用 | 🟢 | 0.1s |
| Best free movie sites (2 | <a href="https://bestfreemovies.org" target="_blank" rel="noopener">bestfreemovies.org</a> | 026) Best Free Movies | 🟢 | 0.11s |
| 易看影院- 最新电影电视剧免费观看-高清无广告在 | <a href="https://www.ece8.com" target="_blank" rel="noopener">www.ece8.com</a> | 线影视 | 🟢 | 0.11s |
| Lai影院 | <a href="https://www.laisd.com" target="_blank" rel="noopener">www.laisd.com</a> | 海量高清视频免费在线观看 | 🟢 | 0.13s |
| Just a moment... | <a href="https://ucvod.com" target="_blank" rel="noopener">ucvod.com</a> | 在线观影站点，打开即用 | 🟢 | 0.13s |
| Top Documentary Films | <a href="https://topdocumentaryfilms.com" target="_blank" rel="noopener">topdocumentaryfilms.com</a> | Watch Free Documentaries Online | 🟢 | 0.2s |
| 飞流视频 | <a href="https://www.flixflop.com" target="_blank" rel="noopener">www.flixflop.com</a> | 海量、优质、高清视频免费在线观看 | 🟢 | 0.21s |
| 在线影视搜索与播放 | <a href="https://zip0.com" target="_blank" rel="noopener">zip0.com</a> | 影视搜索与播放二合一，输入片名直接出可播线路 | 🟢 | 0.21s |
| 优视频 | <a href="https://www.uvod.tv" target="_blank" rel="noopener">www.uvod.tv</a> | UVOD - 首页 | 🟢 | 0.22s |
| 小宝追剧 · 官方下载 | <a href="https://xiaobaozhuiju.com" target="_blank" rel="noopener">xiaobaozhuiju.com</a> | 在线观影站点，打开即用 | 🟢 | 0.22s |
| 低端影视 | <a href="https://ddys.io" target="_blank" rel="noopener">ddys.io</a> | 画质高、几乎无广告，更新紧跟院线与流媒体 | 🟢 | 0.23s |
| 发现TV | <a href="https://faxiantv.cc" target="_blank" rel="noopener">faxiantv.cc</a> | 免费在线影视搜索与观看平台 | 🟢 | 0.24s |
| 酷客影院_最新电影电视剧手机免费在线观看 | <a href="https://tv6.cc" target="_blank" rel="noopener">tv6.cc</a> | 酷客影院 最新电影电视剧手机免费在线观看 | 🟢 | 0.25s |
| Short of the Week | <a href="https://www.shortoftheweek.com" target="_blank" rel="noopener">www.shortoftheweek.com</a> | The Best Short Films | 🟢 | 0.26s |
| PPnix | <a href="https://www.ppnix.com" target="_blank" rel="noopener">www.ppnix.com</a> | 在线观看电影与电视剧，界面简洁 | 🟢 | 0.26s |
| 最新免费电影_热门电影在线观看_豆花电影网 | <a href="https://dhvideo.cc" target="_blank" rel="noopener">dhvideo.cc</a> | 最新免费电影 热门电影在线观看 豆花电影网 | 🟢 | 0.27s |
| FongMi | <a href="https://tv.xn--yhqu5zs87a.top" target="_blank" rel="noopener">tv.xn--yhqu5zs87a.top</a> | 影视APP - 下载 | 🟢 | 0.28s |
| 爱看电影 | <a href="https://aikdy.com" target="_blank" rel="noopener">aikdy.com</a> | 2025年最新电影电视剧免费在线看 | 🟢 | 0.3s |
| 多多影视 | <a href="https://dduotv01.top" target="_blank" rel="noopener">dduotv01.top</a> | 在线观影站点，打开即用 | 🟢 | 0.31s |
| Just a moment | <a href="https://folkstreams.net" target="_blank" rel="noopener">folkstreams.net</a> | 在线观影站点，打开即用 | 🟢 | 0.31s |
| LIBVIO | <a href="https://www.libvio.cam" target="_blank" rel="noopener">www.libvio.cam</a> | 蓝光/4K 资源站，画质档位分得细；主域 libvio.lat，另有 .app/.pw 入口 | 🟢 | 0.35s |
| Reelix | <a href="https://reelix.ac" target="_blank" rel="noopener">reelix.ac</a> | 电影 + 剧集 + 动漫一站式，多语言界面，字幕质量不错 | 🟢 | 0.36s |
| 简单TV | <a href="https://jiandantv.cc" target="_blank" rel="noopener">jiandantv.cc</a> | 搜片名即出线路，界面极简无干扰 | 🟢 | 0.38s |
| 电影FM · 观影日记 | <a href="https://dianying.fm" target="_blank" rel="noopener">dianying.fm</a> | 在线观影站点，打开即用 | 🟢 | 0.38s |
| 威视TV-海量高清在线影视库 | <a href="https://weishitv.xyz" target="_blank" rel="noopener">weishitv.xyz</a> | 在线观影站点，打开即用 | 🟢 | 0.39s |
| 飘雪电影在线看直播免费高清 | <a href="https://zbk123.com" target="_blank" rel="noopener">zbk123.com</a> | 最新热播剧集综艺电影免费观看平台 | 🟢 | 0.39s |
| 爱迪影视 | <a href="https://aidi.pro" target="_blank" rel="noopener">aidi.pro</a> | 在线观影站点，打开即用 | 🟢 | 0.39s |
| Just a moment... | <a href="https://www.aniwatch.top" target="_blank" rel="noopener">www.aniwatch.top</a> | 在线观影站点，打开即用 | 🟢 | 0.43s |
| 巅峰剧单 · 最佳电视剧集典藏 | <a href="https://best.i8k.tv" target="_blank" rel="noopener">best.i8k.tv</a> | 在线观影站点，打开即用 | 🟢 | 0.45s |
| 爱看剧 | <a href="https://www.ikanju.cc" target="_blank" rel="noopener">www.ikanju.cc</a> | 新鲜热播电视剧 高评分电影推荐 | 🟢 | 0.45s |
| Download latest DivX/Xvi | <a href="https://www.moviesubtitles.org" target="_blank" rel="noopener">www.moviesubtitles.org</a> | d movies subtitles | 🟢 | 0.49s |
| 团长资源 | <a href="https://t-rex.tzfile.com" target="_blank" rel="noopener">t-rex.tzfile.com</a> | 影视聚集地 | 🟢 | 0.52s |
| 凡客TV | <a href="https://fktv.me" target="_blank" rel="noopener">fktv.me</a> | 凡客影视 - 海量高清视频免费在线影院 | 🟢 | 0.54s |
| 欧乐影院 | <a href="https://www.olevod.com" target="_blank" rel="noopener">www.olevod.com</a> | 在线观影站点，打开即用 | 🟢 | 0.56s |
| 大师兄影视 | <a href="https://dsxys.com" target="_blank" rel="noopener">dsxys.com</a> | 官方网站 | 🟢 | 0.57s |
| 嘀嗒影视 | <a href="https://didahd.xyz" target="_blank" rel="noopener">didahd.xyz</a> | 追剧神器 | 🟢 | 0.6s |
| hkmovie.cn | <a href="https://www.hkmovie.cn" target="_blank" rel="noopener">www.hkmovie.cn</a> | 在线观影站点 | 🟢 | 0.62s |
| 看电影呀 | <a href="https://kankanya.pro" target="_blank" rel="noopener">kankanya.pro</a> | 影视在线站，首页带人机验证，通过后直接搜片 | 🟢 | 0.62s |
| Moovie 影牛 | <a href="https://moovie.c2v2.com" target="_blank" rel="noopener">moovie.c2v2.com</a> | 按情绪和类型推荐片单，适合不知道看什么的时候 | 🟢 | 0.63s |
| 低调影视 | <a href="https://ddys.app" target="_blank" rel="noopener">ddys.app</a> | 画质高、几乎无广告，更新紧跟院线与流媒体 | 🟢 | 0.65s |
| 爱努努绿色电影 | <a href="https://video.ainunu.com" target="_blank" rel="noopener">video.ainunu.com</a> | 在线观影站点，打开即用 | 🟢 | 0.71s |
| 爱迪影视 | <a href="https://adys.me" target="_blank" rel="noopener">adys.me</a> | 在线观影站点，打开即用 | 🟢 | 0.72s |
| 看戏网-最新电影免费观看-电视剧排行榜-看戏影视 | <a href="https://www.kxyes.com" target="_blank" rel="noopener">www.kxyes.com</a> | 在线观影站点，打开即用 | 🟢 | 0.74s |
| 宅男影视 | <a href="https://zndy.top" target="_blank" rel="noopener">zndy.top</a> | 极简版 | 🟢 | 0.74s |
| 爱迪影视 | <a href="https://adys.pro" target="_blank" rel="noopener">adys.pro</a> | 在线观影站点，打开即用 | 🟢 | 0.75s |
| 麦田影院 | <a href="https://mtyy1.com" target="_blank" rel="noopener">mtyy1.com</a> | 好看的电影电视剧,海量高清影视免费在线观看 | 🟢 | 0.79s |
| 片库 | <a href="https://4k01.pianku.online" target="_blank" rel="noopener">4k01.pianku.online</a> | 在线观影站点，打开即用 | 🟢 | 0.8s |
| 4K在线 | <a href="https://bbibi.cc" target="_blank" rel="noopener">bbibi.cc</a> | 在线观影站点，打开即用 | 🟢 | 0.82s |
| 免费电视台直播在线观看_天上电视台_tiansh | <a href="https://tianshang.cc" target="_blank" rel="noopener">tianshang.cc</a> | 免费电视台直播在线观看 天上电视台 | 🟢 | 0.83s |
| HDmoli | <a href="https://hdmoli.me" target="_blank" rel="noopener">hdmoli.me</a> | 高清电影天堂 | 🟢 | 0.83s |
| 努努影院 | <a href="https://nnyy.la" target="_blank" rel="noopener">nnyy.la</a> | 免费在线影院，高清影视无广告观看 | 🟢 | 0.85s |
| 4K在线 | <a href="https://www.bbibi.cc" target="_blank" rel="noopener">www.bbibi.cc</a> | 在线观影站点，打开即用 | 🟢 | 0.85s |
| 茶杯虎 | <a href="https://cuptgr.com" target="_blank" rel="noopener">cuptgr.com</a> | 茶杯狐系列，片荒剧荒按标签乱逛最容易挖到冷门片 | 🟢 | 0.86s |
| 4K在线 | <a href="https://www.bbibb.top" target="_blank" rel="noopener">www.bbibb.top</a> | 在线观影站点，打开即用 | 🟢 | 0.86s |
| 网飞猫_最新Netflix新剧_韩国电影免费在线 | <a href="https://www.ncat21.com" target="_blank" rel="noopener">www.ncat21.com</a> | 网飞猫 最新Netflix新剧 韩国电影免费在线观看 | 🟢 | 0.87s |
| Public Domain & Cult Mov | <a href="https://freemoviescinema.com" target="_blank" rel="noopener">freemoviescinema.com</a> | ies Archive - Free Movies Cinema | 🟢 | 0.87s |
| 好好看 | <a href="https://www.hhkan0.com" target="_blank" rel="noopener">www.hhkan0.com</a> | Netflix 新剧与韩国电影，更新快 | 🟢 | 0.87s |
| 深影译站 | <a href="https://sysub.com" target="_blank" rel="noopener">sysub.com</a> | 与您共享全球影视经典 | 🟢 | 0.88s |
| 好片严选 · 1080P高清无广告在线影院 | <a href="https://haopianwang.com" target="_blank" rel="noopener">haopianwang.com</a> | 豆瓣与IMDb高分电影电视剧在线观看/線上看 | 🟢 | 0.88s |
| 好好看 | <a href="https://www.hhkan2.com" target="_blank" rel="noopener">www.hhkan2.com</a> | 最新Netflix新剧 韩国电影免费在线观看 | 🟢 | 0.89s |
| 91毒舌电影_最新Netflix新剧_韩国电影免 | <a href="https://www.duse0.com" target="_blank" rel="noopener">www.duse0.com</a> | 91毒舌电影 最新Netflix新剧 韩国电影免费在线观看 | 🟢 | 0.9s |
| 可可影视_最新Netflix新剧_韩国电影免费在 | <a href="https://www.keke1.app" target="_blank" rel="noopener">www.keke1.app</a> | 可可影视 最新Netflix新剧 韩国电影免费在线观看 | 🟢 | 0.91s |
| 1234影视 | <a href="https://1234yy.cc" target="_blank" rel="noopener">1234yy.cc</a> | 综合影视站，首页有反爬守卫，浏览器直接开即可 | 🟢 | 0.91s |
| 6v电影_免费电影_高清电影__最新电视剧下载（ | <a href="https://www.6v520.com" target="_blank" rel="noopener">www.6v520.com</a> | 6v电影 免费电影 高清电影 最新电视剧下载（旧版66影视） | 🟢 | 0.91s |
| Hole系列 — HoleFly · Strea | <a href="https://www.holesfly.xyz" target="_blank" rel="noopener">www.holesfly.xyz</a> | mHole · HoleSafe | 🟢 | 0.94s |
| 大黄鸭影院APP | <a href="https://dahuangya.cc" target="_blank" rel="noopener">dahuangya.cc</a> | 官方下载 全网影视免费看 | 🟢 | 0.96s |
| 爱电影_免费在线播放_高清全集_电影网站_在线视 | <a href="https://kuhh4jo.com" target="_blank" rel="noopener">kuhh4jo.com</a> | 爱电影 免费在线播放 高清全集 电影网站 在线视频 | 🟢 | 0.99s |
| 毒舌电影_最新Netflix新剧_韩国电影免费在 | <a href="https://www.dushe9.app" target="_blank" rel="noopener">www.dushe9.app</a> | 毒舌电影 最新Netflix新剧 韩国电影免费在线观看 | 🟢 | 0.99s |
| CactusTV · 免费高清影视在线观看 | <a href="https://cctv.bi8bo.cyou" target="_blank" rel="noopener">cctv.bi8bo.cyou</a> | 在线观影站点，打开即用 | 🟢 | 1.02s |
| 皮皮虾资源 | <a href="https://ppxzy.top" target="_blank" rel="noopener">ppxzy.top</a> | 愿所有影视都能与你不期而遇 | 🟢 | 1.07s |
| 哩哩影视 | <a href="https://www.9tvs.com" target="_blank" rel="noopener">www.9tvs.com</a> | 影视在线观看 | 🟢 | 1.1s |
| 4kzn.com | <a href="https://4kzn.com" target="_blank" rel="noopener">4kzn.com</a> | 在线观影站点 | 🟢 | 1.18s |
| 南瓜电影——会员订阅制精品影视APP | <a href="https://www.vcinema.cn" target="_blank" rel="noopener">www.vcinema.cn</a> | 在线观影站点，打开即用 | 🟢 | 1.2s |
| 金牌影院_免费在线播放_高清全集_电影网站_在线 | <a href="https://vv3nwjk.com" target="_blank" rel="noopener">vv3nwjk.com</a> | 金牌影院 免费在线播放 高清全集 电影网站 在线视频 | 🟢 | 1.29s |
| 注视影视 | <a href="https://gazes.store" target="_blank" rel="noopener">gazes.store</a> | 免费在线观影 | 🟢 | 1.31s |
| 悟空视频 | <a href="https://www.wukongshipin.com" target="_blank" rel="noopener">www.wukongshipin.com</a> | 免费在线影视搜索平台，海量高清资源每日更新 | 🟢 | 1.32s |
| ZRF.ME 影视 | <a href="https://ys.zrfme.com" target="_blank" rel="noopener">ys.zrfme.com</a> | 在线观影站点，打开即用 | 🟢 | 1.86s |
| 极光影视_免费在线播放_高清全集_电影网站_在线 | <a href="https://hellociqryx6e.com" target="_blank" rel="noopener">hellociqryx6e.com</a> | 极光影视 免费在线播放 高清全集 电影网站 在线视频 | 🟢 | 2.58s |
| 界影视_免费在线播放_高清全集_电影网站_在线视 | <a href="https://www.hkybqufgh.com" target="_blank" rel="noopener">www.hkybqufgh.com</a> | 界影视 免费在线播放 高清全集 电影网站 在线视频 | 🟡 | 3.31s |
| bestmovies.fun | <a href="https://bestmovies.fun" target="_blank" rel="noopener">bestmovies.fun</a> | 在线观影站点 | 🟡 | 3.82s |
| 大米星球 | <a href="https://www.dmxq.fun" target="_blank" rel="noopener">www.dmxq.fun</a> | 奈飞 Netflix 免费看，每天更新欧美日韩剧与最新韩国电影 | 🟡 | 6.14s |
| 不卡顿影视 | <a href="https://www.yingshiso.top" target="_blank" rel="noopener">www.yingshiso.top</a> | 在线观影站点，打开即用 | 🟡 | 7.21s |
| Attention Required! | <a href="https://4kfabuye.top" target="_blank" rel="noopener">4kfabuye.top</a> | Cloudflare | 🟠 | 0.07s |
| 7movies.la | <a href="https://7movies.la" target="_blank" rel="noopener">7movies.la</a> | 在线观影站点 | 🟠 | 0.07s |
| VidHub | <a href="https://vidhub3.top" target="_blank" rel="noopener">vidhub3.top</a> | 影视聚合站，带 Cloudflare 验证，浏览器点一下即进 | 🟠 | 0.08s |
| Movieffm電影線上看 | <a href="https://www.mvffm.net" target="_blank" rel="noopener">www.mvffm.net</a> | 首頁 | 🟠 | 0.09s |
| Just a moment... | <a href="https://www.wo4k.com" target="_blank" rel="noopener">www.wo4k.com</a> | 在线观影站点，打开即用 | 🟠 | 0.1s |
| Just a moment... | <a href="https://momovod.app" target="_blank" rel="noopener">momovod.app</a> | 在线观影站点，打开即用 | 🟠 | 0.1s |
| Just a moment... | <a href="https://tmvod.com" target="_blank" rel="noopener">tmvod.com</a> | 在线观影站点，打开即用 | 🟠 | 0.11s |
| cz4k.com | <a href="https://www.cz4k.com" target="_blank" rel="noopener">www.cz4k.com</a> | 在线观影站点 | 🟠 | 0.31s |
| czzymovie.com | <a href="https://www.czzymovie.com" target="_blank" rel="noopener">www.czzymovie.com</a> | 在线观影站点 | 🟠 | 0.54s |
| appmovie.art | <a href="https://www.appmovie.art" target="_blank" rel="noopener">www.appmovie.art</a> | 在线观影站点 | 🟠 | 0.64s |
| 4kcz.com | <a href="https://www.4kcz.com" target="_blank" rel="noopener">www.4kcz.com</a> | 4K 片源为主，画质档位标注清楚 | 🟠 | 0.7s |
| 4kcz.com | <a href="https://4kcz.com" target="_blank" rel="noopener">4kcz.com</a> | 在线观影站点 | 🟠 | 0.78s |
| 埋堆堆-埋堆堆港剧网-粤语港剧电视剧社区平台 | <a href="https://www.mddcloud.com.cn" target="_blank" rel="noopener">www.mddcloud.com.cn</a> | 在线观影站点，打开即用 | 🟠 | 0.99s |
| NoViPNoAd 泥视频 | <a href="https://www.novipnoad.ca" target="_blank" rel="noopener">www.novipnoad.ca</a> | 无广告影视站，剧集与电影，带 Cloudflare 验证 | 🟠 | 1.17s |
| 蝶卡影视网_最新电影_热播电视剧_高清影视在线观 | <a href="https://diekawang.com" target="_blank" rel="noopener">diekawang.com</a> | 蝶卡影视网 最新电影 热播电视剧 高清影视在线观看 | 🟠 | 1.69s |

## 正版免费

共 **13** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| Marquee Club | <a href="https://www.free-moviess.xyz" target="_blank" rel="noopener">www.free-moviess.xyz</a> | 正版免费站点 | 🟢 | 0.09s |
| Fawesome TV | <a href="https://fawesome.tv" target="_blank" rel="noopener">fawesome.tv</a> | Watch Free Movies & TV Shows Online Free Streaming… | 🟢 | 0.12s |
| FreeFilms | <a href="https://freefilms.app" target="_blank" rel="noopener">freefilms.app</a> | 免费电影与剧集流媒体，多语言界面，无需注册 | 🟢 | 0.13s |
| ODC 影视 | <a href="https://www.ondemandchina.com" target="_blank" rel="noopener">www.ondemandchina.com</a> | ODC影视 OnDemandChina - 在线视频网站 - 海外正版高清在线观看 | 🟢 | 0.14s |
| Viki | <a href="https://www.viki.com" target="_blank" rel="noopener">www.viki.com</a> | Watch K-Dramas, Korean Shows & Chinese Dramas Rakuten… | 🟢 | 0.14s |
| Chinese TV | <a href="https://www.tvchinese.net" target="_blank" rel="noopener">www.tvchinese.net</a> | watch China TV channel, CCTV live free online in the… | 🟢 | 0.28s |
| NetMirror | <a href="https://netmirror.ltd" target="_blank" rel="noopener">netmirror.ltd</a> | Watch Free Movies & TV Series in HD (Official) | 🟢 | 0.41s |
| Shout! TV | <a href="https://watch.shout-tv.com" target="_blank" rel="noopener">watch.shout-tv.com</a> | 正版免费站点，打开即用 | 🟢 | 0.43s |
| Vumeto | <a href="https://vumeto.live" target="_blank" rel="noopener">vumeto.live</a> | — Anime, Movies & TV Shows | 🟢 | 0.43s |
| Plex 免费区 | <a href="https://watch.plex.tv" target="_blank" rel="noopener">watch.plex.tv</a> | Watch Movies and TV Shows Free Online - Plex | 🟢 | 0.64s |
| Filmzie | <a href="https://filmzie.com" target="_blank" rel="noopener">filmzie.com</a> | quality movie & TV shows free streaming. | 🟢 | 0.73s |
| Internet Archive: Digita | <a href="https://archive.org" target="_blank" rel="noopener">archive.org</a> | l Library of Free & Borrowable Texts, Movies, Music &… | 🟢 | 0.82s |
| efilm.online | <a href="https://efilm.online" target="_blank" rel="noopener">efilm.online</a> | 正版免费站点 | 🟢 | 0.94s |

## 动漫番剧

共 **79** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| Kazumi 官网 | <a href="https://kazumi.app" target="_blank" rel="noopener">kazumi.app</a> | 跨平台番剧采集与在线观看应用 | 🟢 | 0.09s |
| 2026/10 Fall New Anime | <a href="https://bgm.wiki" target="_blank" rel="noopener">bgm.wiki</a> | Bangumi 番組維基 | 🟢 | 0.09s |
| Anime Skip | <a href="https://anime-skip.com" target="_blank" rel="noopener">anime-skip.com</a> | 动漫番剧站点，打开即用 | 🟢 | 0.09s |
| AniBT · 动画字幕组与新番分享平台 | <a href="https://anibt.net" target="_blank" rel="noopener">anibt.net</a> | 动漫番剧站点，打开即用 | 🟢 | 0.11s |
| SSRFun动漫 | <a href="https://www.ssrfun.com" target="_blank" rel="noopener">www.ssrfun.com</a> | 最新番剧更新与高清免费在线观看 超级漫 | 🟢 | 0.11s |
| Animeko 官网 | <a href="https://animeko.org" target="_blank" rel="noopener">animeko.org</a> | 开源的一站式弹幕追番平台 | 🟢 | 0.15s |
| 动漫MIKU | <a href="https://dmmiku.com" target="_blank" rel="noopener">dmmiku.com</a> | 动漫番剧站点，打开即用 | 🟢 | 0.15s |
| VIZ | <a href="https://www.viz.com" target="_blank" rel="noopener">www.viz.com</a> | The Best in Manga, Anime & Global Entertainment | 🟢 | 0.15s |
| 萌巡导航 | <a href="https://www.moexun.net" target="_blank" rel="noopener">www.moexun.net</a> | ACG二次元导航 动漫漫画游戏网址导航 | 🟢 | 0.15s |
| 天使动漫论坛 | <a href="https://www.tsdm39.com" target="_blank" rel="noopener">www.tsdm39.com</a> | 梦开始的地方 一个能轻松聊天结识同好的温馨小论坛 Angel Beats TSDM字幕组 天使动漫网 -… | 🟢 | 0.19s |
| Security check | <a href="https://www.animenewsnetwork.com" target="_blank" rel="noopener">www.animenewsnetwork.com</a> | Anime News Network | 🟢 | 0.2s |
| 天使动漫 | <a href="https://tsdm.cc" target="_blank" rel="noopener">tsdm.cc</a> | 梦开始的地方 | 🟢 | 0.21s |
| 专注动漫的门户网站 | <a href="https://yhdmoe.com" target="_blank" rel="noopener">yhdmoe.com</a> | 樱花动漫 | 🟢 | 0.23s |
| Safebooru | <a href="https://safebooru.org" target="_blank" rel="noopener">safebooru.org</a> | Anime picture search engine! | 🟢 | 0.25s |
| 饭团动漫 | <a href="https://fantuantv.com" target="_blank" rel="noopener">fantuantv.com</a> | ACG饭团 | 🟢 | 0.27s |
| 奈飞工厂 | <a href="https://www.netflixgc.com" target="_blank" rel="noopener">www.netflixgc.com</a> | 专做 Netflix 片单，自带中文字幕，新剧上线当天可看 | 🟢 | 0.27s |
| 免费动漫,好看的动漫,泡面番 | <a href="https://www.pinxinfan.com" target="_blank" rel="noopener">www.pinxinfan.com</a> | 品新番动漫网 | 🟢 | 0.27s |
| 西瓜卡通-最新动漫卡通免费看 | <a href="https://www.agekk.com" target="_blank" rel="noopener">www.agekk.com</a> | 动漫番剧站点，打开即用 | 🟢 | 0.28s |
| MyAnimeList.net | <a href="https://myanimelist.net" target="_blank" rel="noopener">myanimelist.net</a> | Anime and Manga Database and Community | 🟢 | 0.29s |
| 有赞电视-免费提供最新最全影剧动漫的视频资料网站 | <a href="https://uzan.tv" target="_blank" rel="noopener">uzan.tv</a> | 动漫番剧站点，打开即用 | 🟢 | 0.31s |
| Omofun动漫-一个专注的免费动漫网站 | <a href="https://www.omofuna.com" target="_blank" rel="noopener">www.omofuna.com</a> | 动漫番剧站点，打开即用 | 🟢 | 0.31s |
| 233动漫-樱花动漫在线观看_AGE天使动漫下载 | <a href="https://www.233dm.com" target="_blank" rel="noopener">www.233dm.com</a> | 233动漫-樱花动漫在线观看 AGE天使动漫下载 | 🟢 | 0.32s |
| 次元狗动漫 | <a href="https://www.ciyuangou.net" target="_blank" rel="noopener">www.ciyuangou.net</a> | ACG分享交流社区 | 🟢 | 0.32s |
| 西瓜影视 | <a href="https://www.kanmovie.com" target="_blank" rel="noopener">www.kanmovie.com</a> | 最新电影、电视剧、动漫、综艺在线观看 | 🟢 | 0.32s |
| 二次元虫洞_动漫 游戏下载 新番动漫音乐 完结动 | <a href="https://www.2cycd.com" target="_blank" rel="noopener">www.2cycd.com</a> | 二次元虫洞 动漫 游戏下载 新番动漫音乐 完结动漫 - www. | 🟢 | 0.33s |
| OmoFun动漫-一个免费的动漫分享门户 | <a href="https://www.omofuns.com" target="_blank" rel="noopener">www.omofuns.com</a> | 动漫番剧站点，打开即用 | 🟢 | 0.33s |
| 4K动漫-4K在线观看动漫网站 | <a href="https://cn.agekkkk.com" target="_blank" rel="noopener">cn.agekkkk.com</a> | 动漫番剧站点，打开即用 | 🟢 | 0.33s |
| MX动漫-最新最全动漫免费在线观看 | <a href="https://www.mxfuns.com" target="_blank" rel="noopener">www.mxfuns.com</a> | 动漫番剧站点，打开即用 | 🟢 | 0.34s |
| 简单动漫 | <a href="https://www.36dm.org" target="_blank" rel="noopener">www.36dm.org</a> | 动漫番剧站点，打开即用 | 🟢 | 0.35s |
| Mag次元-M站免费分享高清动漫 | <a href="https://www.maghh.com" target="_blank" rel="noopener">www.maghh.com</a> | 动漫番剧站点，打开即用 | 🟢 | 0.35s |
| 漫岛动漫 | <a href="https://www.mandao.me" target="_blank" rel="noopener">www.mandao.me</a> | 日本新番动漫，好看的动漫大全聚合网站 | 🟢 | 0.36s |
| 66 大片网_免费电影在线观看_最新动漫高清手机 | <a href="https://www.77dpw.vip" target="_blank" rel="noopener">www.77dpw.vip</a> | 66 大片网 免费电影在线观看 最新动漫高清手机在线看 | 🟢 | 0.37s |
| 番茄动漫 二次元的异世界之旅 | <a href="https://www.fqdm.cc" target="_blank" rel="noopener">www.fqdm.cc</a> | 动漫番剧站点，打开即用 | 🟢 | 0.38s |
| Anime pictures and wallp | <a href="https://anime-pictures.net" target="_blank" rel="noopener">anime-pictures.net</a> | apers | 🟢 | 0.38s |
| 超高清画质的动漫网站 | <a href="https://www.2rk.cc" target="_blank" rel="noopener">www.2rk.cc</a> | 二矿动漫 | 🟢 | 0.38s |
| 动画数据 | <a href="https://anime-data.com" target="_blank" rel="noopener">anime-data.com</a> | Anime Data | 🟢 | 0.41s |
| AkiAnime-最新动漫尽在Aki | <a href="https://www.akianime.cc" target="_blank" rel="noopener">www.akianime.cc</a> | 动漫番剧站点，打开即用 | 🟢 | 0.44s |
| 2026最新电影_热门电视剧_精品动漫_好看综艺 | <a href="https://aeete.com" target="_blank" rel="noopener">aeete.com</a> | 2026最新电影 热门电视剧 精品动漫 好看综艺 - Auete影视网 | 🟢 | 0.45s |
| 饭团动漫 新番在线-免费在线看动漫-免费看番 | <a href="https://zzmplus.com" target="_blank" rel="noopener">zzmplus.com</a> | 动漫番剧站点，打开即用 | 🟢 | 0.5s |
| 多乐影院 | <a href="https://www.drys.top" target="_blank" rel="noopener">www.drys.top</a> | 电影、电视剧、动漫、综艺在线观看 | 🟢 | 0.52s |
| Anime1.cc 動畫線上看 | <a href="https://anime1.cc" target="_blank" rel="noopener">anime1.cc</a> | 上千部動漫免費線上看！ | 🟢 | 0.58s |
| 樱花动漫-专注动漫的门户官方网站 | <a href="https://www.yinhuadm.net" target="_blank" rel="noopener">www.yinhuadm.net</a> | 动漫番剧站点，打开即用 | 🟢 | 0.64s |
| 花子动漫 | <a href="https://www.huazidm.com" target="_blank" rel="noopener">www.huazidm.com</a> | 新番在线观看 | 🟢 | 0.66s |
| 动漫嗨，最嗨的动漫网站 | <a href="https://dongmanhi.com" target="_blank" rel="noopener">dongmanhi.com</a> | 动漫番剧站点，打开即用 | 🟢 | 0.72s |
| AnimeTrace-以图识番-在线AI识番引擎 | <a href="https://ai.animedb.cn" target="_blank" rel="noopener">ai.animedb.cn</a> | 日漫识别 动漫查询 动漫基因库 | 🟢 | 0.8s |
| 喜欢动漫快乐追番(‾◡◝)~ | <a href="https://hmgdm.com" target="_blank" rel="noopener">hmgdm.com</a> | 哈密瓜动漫 | 🟢 | 0.89s |
| 七色番动漫视频网 | <a href="https://7sefun.top" target="_blank" rel="noopener">7sefun.top</a> | (つェ⊂) | 🟢 | 0.93s |
| 次元城动画 发布页 | <a href="https://www.cycity.pro" target="_blank" rel="noopener">www.cycity.pro</a> | 动漫番剧站点，打开即用 | 🟢 | 0.94s |
| 当鸟动漫(原樱花动漫) | <a href="https://www.dangniao.app" target="_blank" rel="noopener">www.dangniao.app</a> | 专注动漫的门户网站 | 🟢 | 0.94s |
| 动漫花园资源网-动漫花园镜像站~動漫花園資源網 | <a href="https://dongmanhuayuan.com" target="_blank" rel="noopener">dongmanhuayuan.com</a> | 動漫愛好者的自由交流平台 | 🟢 | 0.95s |
| 爱漫展 | <a href="https://www.aimanzhan.com" target="_blank" rel="noopener">www.aimanzhan.com</a> | 漫展 动漫展 漫展网 | 🟢 | 1.02s |
| 次元小镇 | <a href="https://dimtown.com" target="_blank" rel="noopener">dimtown.com</a> | 动漫爱好者分享社区ヽ(✿゜▽゜)ノ | 🟢 | 1.03s |
| AnimeGoClub · Rundle Str | <a href="https://animegoclub.com" target="_blank" rel="noopener">animegoclub.com</a> | eetが暮れる。東京が灯る。 | 🟢 | 1.04s |
| 卡通站-国语动漫 | <a href="https://antoc.cn" target="_blank" rel="noopener">antoc.cn</a> | 国语动画 AKKDH动漫 | 🟢 | 1.05s |
| 二次元网址导航，聚番剧、动漫、漫画、动画、游戏、 | <a href="https://kz87.com" target="_blank" rel="noopener">kz87.com</a> | 小说的一站式二次元平台 | 🟢 | 1.06s |
| ebb 新番旧番 | <a href="https://ebb.io" target="_blank" rel="noopener">ebb.io</a> | 新番旧番在线试看，加载极快，适合补番 | 🟢 | 1.07s |
| 日漫番剧推荐与新番排期 | <a href="https://www.mutedm.com" target="_blank" rel="noopener">www.mutedm.com</a> | MuteFun动漫 | 🟢 | 1.08s |
| 酷米-最新最好看的动画片大全 | <a href="https://kumi.cn" target="_blank" rel="noopener">kumi.cn</a> | 动漫番剧站点，打开即用 | 🟢 | 1.09s |
| 番组百科 | <a href="https://www.anibk.com" target="_blank" rel="noopener">www.anibk.com</a> | 动漫科 - 动漫收藏&整理 | 🟢 | 1.1s |
| AniFun 一起发现动漫与ACG的乐趣 | <a href="https://anifun.cn" target="_blank" rel="noopener">anifun.cn</a> | 动漫番剧站点，打开即用 | 🟢 | 1.11s |
| アニメ新番組 一覧 「2027年 冬(1月～)」 | <a href="https://www.kansou.me" target="_blank" rel="noopener">www.kansou.me</a> | 动漫番剧站点，打开即用 | 🟢 | 1.12s |
| 星音动漫网 与你畅聊二次元世界 | <a href="https://www.xydm.net" target="_blank" rel="noopener">www.xydm.net</a> | Powered by Discuz! | 🟢 | 1.16s |
| 哆啦新番社 | <a href="https://www.dora-video.cn" target="_blank" rel="noopener">www.dora-video.cn</a> | 视频站 - 哆啦A梦新番 - 哆啦a梦新番2025 - ドラえもん | 🟢 | 1.2s |
| 动漫巴士-最新好看的动漫免费在线观看 | <a href="https://dm84.tv" target="_blank" rel="noopener">dm84.tv</a> | 动漫番剧站点，打开即用 | 🟢 | 1.3s |
| 二次元综合导航 | <a href="https://ecynav.com" target="_blank" rel="noopener">ecynav.com</a> | 动漫游戏漫画精选站点 | 🟢 | 1.33s |
| 樱之空动漫基地・skr.cc或dmjd.com❀ | <a href="https://www.skr1.cc" target="_blank" rel="noopener">www.skr1.cc</a> | 樱花之空中舞一夜−动漫在线播放网站 | 🟢 | 1.38s |
| HDmoli | <a href="https://www.hdmoli.com" target="_blank" rel="noopener">www.hdmoli.com</a> | 高清电影、剧集与动画资源下载 | 🟢 | 1.44s |
| 樱花动漫 | <a href="https://sakuras.me" target="_blank" rel="noopener">sakuras.me</a> | 番剧 + 剧场版 + 国漫，另带 BT 下载入口 | 🟢 | 1.6s |
| Zerochan HQ Anime Imageb | <a href="https://www.zerochan.net" target="_blank" rel="noopener">www.zerochan.net</a> | oard | 🟢 | 2.38s |
| 动漫下载 | <a href="https://share.xfsub.org" target="_blank" rel="noopener">share.xfsub.org</a> | BT下载 动画 漫画 片源 游戏 - 旋风动漫 | 🟢 | 2.99s |
| TvTFun · 发现你的下一部番剧 | <a href="https://tvtfun.net" target="_blank" rel="noopener">tvtfun.net</a> | 动漫番剧站点，打开即用 | 🟡 | 3.37s |
| 在线追剧看片平台_电影剧集动漫综艺实时更新 | <a href="https://www.juchangtv.cc" target="_blank" rel="noopener">www.juchangtv.cc</a> | 在线追剧看片平台 电影剧集动漫综艺实时更新 - 剧场tv | 🟡 | 4.94s |
| 动漫窝 | <a href="https://dmwo.one" target="_blank" rel="noopener">dmwo.one</a> | 免费在线动漫,最新超清动漫全集 | 🟠 | 0.07s |
| Just a moment... | <a href="https://www.anime-planet.com" target="_blank" rel="noopener">www.anime-planet.com</a> | 动漫番剧站点，打开即用 | 🟠 | 0.08s |
| 免費動漫网 | <a href="https://qkan8.com" target="_blank" rel="noopener">qkan8.com</a> | 去看吧 耽美動漫 高清動漫 无修动漫 完整版免费在线播放 | 🟠 | 0.11s |
| Animoe动漫 | <a href="https://animoe.org" target="_blank" rel="noopener">animoe.org</a> | 动漫番剧站点，打开即用 | 🟠 | 0.13s |
| 粤漫之家 | <a href="https://ymvid.com" target="_blank" rel="noopener">ymvid.com</a> | 粤语动漫资源站 粤配动画电影 粤语卡通动画片 | 🟠 | 0.26s |
| AGE动漫 | <a href="https://www.agedm.io" target="_blank" rel="noopener">www.agedm.io</a> | 在线动漫观看 | 🟠 | 0.47s |
| 次元城动画 | <a href="https://www.cycani.org" target="_blank" rel="noopener">www.cycani.org</a> | 在这里，探索全新追番体验 | 🟠 | 0.9s |

## 海外剧集

共 **19** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| 美剧2046发布页 | <a href="https://mj2046.com" target="_blank" rel="noopener">mj2046.com</a> | 最新美剧地址 美剧在线观看 防失联永久域名 | 🟢 | 0.09s |
| 影夕视频-最新电影电视剧综艺动漫免费在线观看_热 | <a href="https://yingxivod.com" target="_blank" rel="noopener">yingxivod.com</a> | 影夕视频-最新电影电视剧综艺动漫免费在线观看 热门国产剧港台剧欧美剧高清影视大全 | 🟢 | 0.1s |
| 外剧迷 | <a href="https://waijumi.xyz" target="_blank" rel="noopener">waijumi.xyz</a> | 高品质追剧随时看 每日更新最新美剧韩剧日剧 | 🟢 | 0.13s |
| 欧乐影院 | <a href="https://www.oleol.com" target="_blank" rel="noopener">www.oleol.com</a> | 海外华人在线影院 高清电影电视剧动漫免费在线观看 | 🟢 | 0.17s |
| 泥巴影院 | <a href="https://www.nbyy.cc" target="_blank" rel="noopener">www.nbyy.cc</a> | 欧美片与华语剧双线，播放器支持倍速与投屏 | 🟢 | 0.24s |
| K-Drama Vault — Hidden K | <a href="https://kdrama-vault.surge.sh" target="_blank" rel="noopener">kdrama-vault.surge.sh</a> | Drama Sites | 🟢 | 0.28s |
| 追新番 | <a href="https://www.fanxinzhui.com" target="_blank" rel="noopener">www.fanxinzhui.com</a> | 日剧与影视资源站 | 🟢 | 0.35s |
| 游子视频-北美华人海外在线观看-youzisp. | <a href="https://youzisp.tv" target="_blank" rel="noopener">youzisp.tv</a> | com | 🟢 | 0.44s |
| 泥巴影院 | <a href="https://nbyy.tv" target="_blank" rel="noopener">nbyy.tv</a> | 海外华人在线影院，高清影视即点即播无广告无VIP | 🟢 | 0.53s |
| 韩剧网 | <a href="https://hanjudada.com" target="_blank" rel="noopener">hanjudada.com</a> | 韩剧TV-韩国电视剧-最新韩剧在线观看 - 韩剧达达 | 🟢 | 0.57s |
| 4k影视 | <a href="https://4kvm.tv" target="_blank" rel="noopener">4kvm.tv</a> | 4k影视是一个综合性的网站,不断更新电影、影视推荐、精美图片、最新美剧、热门电影等,带给你不一样的网络观影冲… | 🟢 | 0.67s |
| 两个BT影视 | <a href="https://www.bttwoo.com" target="_blank" rel="noopener">www.bttwoo.com</a> | 两个BT免费为网友提交BT种子下载，免费电影资源下载，以及各种高清电影在线观看,最全的最新电视剧，最近上映热… | 🟢 | 0.74s |
| 影视导航大全 | <a href="https://yingshi.hezidh.com" target="_blank" rel="noopener">yingshi.hezidh.com</a> | 免费高清电影/电视剧/海外剧集在线观看入口导航 | 🟢 | 0.89s |
| 蛋蛋魔法影视-免费福利影院-艾旦影视-海外影院- | <a href="https://ddmf.net" target="_blank" rel="noopener">ddmf.net</a> | 海外华人影视-国外在线免费影院-海外福利影院 | 🟢 | 0.93s |
| BT世界网_高清电影美剧BT种子迅雷下载网站，迅 | <a href="https://www.btsj6.com" target="_blank" rel="noopener">www.btsj6.com</a> | BT世界网 高清电影美剧BT种子迅雷下载网站，迅雷下载磁力天堂 | 🟢 | 1.48s |
| 哇哈waha.cc-哇哈电影_高清电影_韩剧_美 | <a href="https://www.waha.cc" target="_blank" rel="noopener">www.waha.cc</a> | 哇哈-哇哈电影 高清电影 韩剧 美剧 资源下载 | 🟢 | 1.57s |
| CHAOSPACE | <a href="https://www.chaospace.xyz" target="_blank" rel="noopener">www.chaospace.xyz</a> | 蓝光影视 热门美剧 字幕分享 最好用的影视资源站 | 🟢 | 1.87s |
| 美剧粉_美剧下载,4k,1080p美剧,720p | <a href="https://www.mjf2020.com" target="_blank" rel="noopener">www.mjf2020.com</a> | 美剧粉 美剧下载,4k,1080p美剧,720p高清BT迅雷种子下载 | 🟡 | 4.36s |
| 美剧窝 | <a href="https://meijuwo.cc" target="_blank" rel="noopener">meijuwo.cc</a> | 美剧字幕版站点，带 Cloudflare 验证 | 🟠 | 0.08s |

## 短剧漫剧

共 **9** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| 欧乐影院Pro | <a href="https://www.oleov.com" target="_blank" rel="noopener">www.oleov.com</a> | 最新电影电视剧动漫综艺短剧免费在线观看 | 🟢 | 0.07s |
| UU影视（爱壹帆国际版）— 免费高清影视App下 | <a href="https://uulook.top" target="_blank" rel="noopener">uulook.top</a> | 载 电影·剧集·短剧在线看 | 🟢 | 0.14s |
| 1分钟搞定【免费】【在线观看】【4K】【原盘】【 | <a href="https://www.languangdy.com" target="_blank" rel="noopener">www.languangdy.com</a> | 高清电影】和全网电视剧/短剧-中国蓝光网丨蓝光电影网 蓝光影院 高清电影网 高清电影 蓝光原盘… | 🟢 | 0.15s |
| PandFlix | <a href="https://pandflix.com" target="_blank" rel="noopener">pandflix.com</a> | 免费在线观看电影电视剧动漫综艺短剧 | 🟢 | 0.3s |
| 新视觉影院 | <a href="https://www.sypfjy.com" target="_blank" rel="noopener">www.sypfjy.com</a> | 热门短剧影视大全 热门电影电视剧在线观看 | 🟢 | 0.68s |
| 影视森林 | <a href="https://imtlink.com" target="_blank" rel="noopener">imtlink.com</a> | 全网短剧大全 热门电影电视剧在线观看 | 🟢 | 0.87s |
| 黑夜影院 | <a href="https://darkvod.com" target="_blank" rel="noopener">darkvod.com</a> | 电影、电视剧、短剧在线观看 | 🟢 | 0.88s |
| 稀饭影视 XIFANYS | <a href="https://xifanys.com" target="_blank" rel="noopener">xifanys.com</a> | 免费在线观看高清电影、电视剧、短剧和动漫 | 🟡 | 3.5s |
| 播剧网 | <a href="https://www.ysxq.cc" target="_blank" rel="noopener">www.ysxq.cc</a> | 电视剧与短剧为主，更新密度高，首页 1.5 秒内打开 | 🟡 | 6.1s |

## 4K与磁力

共 **20** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| 最好的高清2160P 4K电影下载网站 | <a href="https://mini4k.io" target="_blank" rel="noopener">mini4k.io</a> | MINI4K迷客电影 | 🟢 | 0.08s |
| 磁力狗最新网址，收藏我回家不迷路 | <a href="https://xn--tfr036ez7d.xyz" target="_blank" rel="noopener">xn--tfr036ez7d.xyz</a> | 4K下载站点，打开即用 | 🟢 | 0.27s |
| 电影港_高清电影下载_720p高清_1080p高 | <a href="https://www.dygangs.net" target="_blank" rel="noopener">www.dygangs.net</a> | 电影港 高清电影下载 720p高清 1080p高清 | 🟢 | 0.28s |
| 磁力熊 | <a href="https://cilixiong.org" target="_blank" rel="noopener">cilixiong.org</a> | 豆瓣高分电影1080P磁力下载 | 🟢 | 0.31s |
| 饭团影视 | <a href="https://fantuansjz.com" target="_blank" rel="noopener">fantuansjz.com</a> | 在线看蓝光电影追剧就上饭团影院网页版 | 🟢 | 0.31s |
| 磁力柠檬 | <a href="https://lemonun.top" target="_blank" rel="noopener">lemonun.top</a> | 最懂你的磁力链接搜索引擎 | 🟢 | 0.34s |
| 悠悠MP4-MP4电影下载-uump4 | <a href="https://www.uump4.cc" target="_blank" rel="noopener">www.uump4.cc</a> | 4K下载站点，打开即用 | 🟢 | 0.4s |
| 爱盼 | <a href="https://aipan.me" target="_blank" rel="noopener">aipan.me</a> | 4K夸克网盘/光鸭云盘/磁力资源免费分享 | 🟢 | 0.69s |
| BT影视_4k高清电影BT下载_蓝光迅雷电影下载 | <a href="https://www.btbtla.com" target="_blank" rel="noopener">www.btbtla.com</a> | BT影视 4k高清电影BT下载 蓝光迅雷电影下载 最新电视剧下载 | 🟢 | 0.74s |
| BT下载工具大全 | <a href="https://btxiazai.litxdh.com" target="_blank" rel="noopener">btxiazai.litxdh.com</a> | qBittorrent/uTorrent/BitComet等磁力下载器与磁力搜索入口导航 | 🟢 | 0.85s |
| 磁力BT下载工具导航大全 | <a href="https://cilisousuodaohang.litxdh.com" target="_blank" rel="noopener">cilisousuodaohang.litxdh.com</a> | 磁力搜索引擎/BT种子下载/BT下载器入口导航 | 🟢 | 0.86s |
| 新版6v电影（旧版66影视）- 专注免费电影下载 | <a href="https://www.xb6v.com" target="_blank" rel="noopener">www.xb6v.com</a> | 4K下载站点，打开即用 | 🟢 | 0.9s |
| KK网盘 | <a href="https://www.kkpans.com" target="_blank" rel="noopener">www.kkpans.com</a> | KK网盘资源分享 4K磁力与夸克百度光鸭迅雷UC网盘资源每日更新 | 🟢 | 0.92s |
| 海绵宝宝 | <a href="https://www.xl720.com" target="_blank" rel="noopener">www.xl720.com</a> | 搜索结果 – 最新720P、1080P高清迅雷电影下载网站 | 🟢 | 1.09s |
| 高清电影下载/最新电影BD/HD中英双字首发站- | <a href="https://www.dytt8899.com" target="_blank" rel="noopener">www.dytt8899.com</a> | 电影天堂 | 🟢 | 1.15s |
| 4K影视小站 | <a href="https://www.easyoo.cn" target="_blank" rel="noopener">www.easyoo.cn</a> | 4K蓝光原盘/HDR杜比视界高清下载 | 🟢 | 1.17s |
| 4K观影 | <a href="https://gy4k.top" target="_blank" rel="noopener">gy4k.top</a> | 4k电影网盘磁力免费下载 | 🟢 | 1.22s |
| 电影港网 | <a href="https://www.dyg22.com" target="_blank" rel="noopener">www.dyg22.com</a> | 无水印4K高清电影电视剧BT种子资源分享网站 | 🟢 | 1.49s |
| 爱搜-网盘资源搜索-一站式网盘资源搜索下载，阿里 | <a href="https://www.esoua.com" target="_blank" rel="noopener">www.esoua.com</a> | 夸克百度迅雷UC全聚合 | 🟡 | 4.17s |
| 比特大雄_BT电影天堂_最新720P、1080P | <a href="https://www.btdx8.net" target="_blank" rel="noopener">www.btdx8.net</a> | 比特大雄 BT电影天堂 最新720P、1080P高清电影BT种子免注册下载网站 | 🟡 | 4.72s |

## 网盘搜索

共 **29** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| 搜漫_一站式漫画搜索引擎 | <a href="https://www.soman.com" target="_blank" rel="noopener">www.soman.com</a> | 搜漫 一站式漫画搜索引擎 | 🟢 | 0.22s |
| SOTVLA 全网免费影视搜索引擎【官网】 · | <a href="https://sotvla.cc" target="_blank" rel="noopener">sotvla.cc</a> | 首页 | 🟢 | 0.29s |
| 未知搜索 | <a href="https://projext.run" target="_blank" rel="noopener">projext.run</a> | 聚合搜索全网影视资源，在线播放，无广告，秒加载 | 🟢 | 0.37s |
| 大盘搜，网盘资源搜索 | <a href="https://dapanso.com" target="_blank" rel="noopener">dapanso.com</a> | 网盘搜索站点，打开即用 | 🟢 | 0.41s |
| Jiumo Search 鸠摩搜索 | <a href="https://www.jiumodiary.com" target="_blank" rel="noopener">www.jiumodiary.com</a> | 文档搜索引擎 | 🟢 | 0.41s |
| 橘子盘搜-好用的影视资源搜索引擎 | <a href="https://www.nmme.xyz" target="_blank" rel="noopener">www.nmme.xyz</a> | 网盘搜索站点，打开即用 | 🟢 | 0.7s |
| 优聚搜v4 | <a href="https://jujuso.com" target="_blank" rel="noopener">jujuso.com</a> | 夸克网盘、百度网盘搜索 | 🟢 | 0.78s |
| 阿里云盘资源搜索引擎 | <a href="https://aliso.cc" target="_blank" rel="noopener">aliso.cc</a> | 阿里搜 | 🟢 | 0.8s |
| KK网盘搜 | <a href="https://kkso.net" target="_blank" rel="noopener">kkso.net</a> | 100万人在用的夸克网盘资源搜索，资源多丨更新快丨无广告丨永久免费（） | 🟢 | 0.84s |
| 奇乐搜 | <a href="https://www.qileso.com" target="_blank" rel="noopener">www.qileso.com</a> | 奇乐搜 - 免费在线网盘资源搜索引擎 | 🟢 | 0.84s |
| 全网视频搜索引擎 | <a href="https://so.migei.com" target="_blank" rel="noopener">so.migei.com</a> | 网盘搜索站点，打开即用 | 🟢 | 0.92s |
| 谷哥搜 | <a href="https://gugeso.com" target="_blank" rel="noopener">gugeso.com</a> | 免费无广告的网盘资源搜索引擎 | 🟢 | 0.98s |
| 网盘搜索,就上盘搜搜 | <a href="https://pansoso.com" target="_blank" rel="noopener">pansoso.com</a> | 好用的百度云搜索引擎 | 🟢 | 1.05s |
| 千帆搜索 | <a href="https://pan.qianfan.app" target="_blank" rel="noopener">pan.qianfan.app</a> | 资源超丰富的聚合网盘搜索引擎！ | 🟢 | 1.05s |
| 许搜 | <a href="https://xusou.cn" target="_blank" rel="noopener">xusou.cn</a> | 全网影视资源 - 网盘资源搜索神器 | 🟢 | 1.08s |
| 坚果云官网 | <a href="https://www.jianguoyun.com" target="_blank" rel="noopener">www.jianguoyun.com</a> | 网盘 云盘 云服务 团队协作软件 同步盘 | 🟢 | 1.25s |
| 玉白盘 | <a href="https://www.yubaipan.com" target="_blank" rel="noopener">www.yubaipan.com</a> | 网盘搜索引擎 | 🟢 | 1.25s |
| 万网搜 | <a href="https://wanwangso.com" target="_blank" rel="noopener">wanwangso.com</a> | 资源搜索聚合神器 | 🟢 | 1.26s |
| 云盘4K-综合网盘搜索 | <a href="https://www.codelicence.cn" target="_blank" rel="noopener">www.codelicence.cn</a> | 网盘搜索站点，打开即用 | 🟢 | 1.3s |
| 小马盘 | <a href="https://www.xiaomapan.com" target="_blank" rel="noopener">www.xiaomapan.com</a> | 网盘搜索引擎 | 🟢 | 1.42s |
| 资源星球网盘站-汇集全网精品云盘资源，助力优秀的 | <a href="https://zyxq.xyz" target="_blank" rel="noopener">zyxq.xyz</a> | 终身学习者！ | 🟢 | 1.43s |
| 小飞机网盘 | <a href="https://www.feijipan.com" target="_blank" rel="noopener">www.feijipan.com</a> | 网盘搜索站点，打开即用 | 🟢 | 1.6s |
| 33台词 | <a href="https://33.agilestudio.cn" target="_blank" rel="noopener">33.agilestudio.cn</a> | 电影台词搜索引擎 | 🟢 | 1.69s |
| 秒搜-强大的网盘搜索引擎 | <a href="https://miaosou.fun" target="_blank" rel="noopener">miaosou.fun</a> | 百度 阿里 夸克 | 🟢 | 1.71s |
| 易搜-强大的网盘搜索引擎 | <a href="https://yiso.fun" target="_blank" rel="noopener">yiso.fun</a> | 网盘搜索站点，打开即用 | 🟢 | 1.76s |
| pansou | <a href="https://github.com/fish2018/pansou" target="_blank" rel="noopener">github.com/fish2018/pansou</a> | ⭐ 15,713 · 网盘搜索 API，聚合夸克 / 阿里 / 百度 / 迅雷等分享链接 | 🟢 | — |
| CloudSaver | <a href="https://github.com/jiangrui1994/CloudSaver" target="_blank" rel="noopener">github.com/jiangrui1994/CloudSaver</a> | ⭐ 9,549 · 网盘资源搜索 + 一键转存，影视资源频道的聚合前端 | 🟢 | — |
| panhub.shenzjd.com | <a href="https://github.com/wu529778790/panhub.shenzjd.com" target="_blank" rel="noopener">github.com/wu529778790/panhub.shenzjd.com</a> | ⭐ 1,983 · PanHub 网盘聚合搜索，一个搜索框跨多盘 | 🟢 | — |
| 好家当-最新网盘资源下载 | <a href="https://www.hjdang.com" target="_blank" rel="noopener">www.hjdang.com</a> | 网盘搜索站点，打开即用 | 🟡 | 3.69s |

## 影视APP

共 **1** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| 流连 TV 应用商店 | <a href="https://app.liulian.ink" target="_blank" rel="noopener">app.liulian.ink</a> | 影视 / 电视盒子 APK 分发站，按分类下安卓端播放器与影视壳 | 🟢 | 0.13s |

## 盒子接口

共 **15** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| TVBoxOSC | <a href="https://github.com/j4Uq/TVBoxOSC" target="_blank" rel="noopener">github.com/j4Uq/TVBoxOSC</a> | ⭐ 18,900 · TVBox 空壳分发主仓（仓库仅剩 README，接口已外链） | 🟢 | — |
| tvbox | <a href="https://github.com/qist/tvbox" target="_blank" rel="noopener">github.com/qist/tvbox</a> | ⭐ 14,204 · OK影视 / TVBox 配置文件，根目录多份 JSON 直取 | 🟢 | — |
| bug | <a href="https://github.com/liu673cn/bug" target="_blank" rel="noopener">github.com/liu673cn/bug</a> | ⭐ 10,279 · TVbox 空壳 + `sub/` 下多套 JSON 模板与 xpath 模板 | 🟢 | — |
| gao | <a href="https://github.com/gaotianliuyun/gao" target="_blank" rel="noopener">github.com/gaotianliuyun/gao</a> | ⭐ 8,536 · FongMi / TVBox 配置，含 `list.m3u`，老牌稳定仓 | 🟢 | — |
| TVBox | <a href="https://github.com/2hacc/TVBox" target="_blank" rel="noopener">github.com/2hacc/TVBox</a> | ⭐ 5,981 · 主打「更新快、访问快」的单接口 `oktv.json` | 🟢 | — |
| LunaTV-config | <a href="https://github.com/hafrey1/LunaTV-config" target="_blank" rel="noopener">github.com/hafrey1/LunaTV-config</a> | ⭐ 4,750 · **每日自动检测 API 状态**，MoonTV / LunaTV 源配置 + CF CORS 中转 | 🟢 | — |
| tvbox | <a href="https://github.com/noimank/tvbox" target="_blank" rel="noopener">github.com/noimank/tvbox</a> | ⭐ 4,171 · 自用多仓源 `tvboxmuti.json`，含 IPTV 直播 | 🟢 | — |
| files | <a href="https://github.com/cyao2q/files" target="_blank" rel="noopener">github.com/cyao2q/files</a> | ⭐ 3,228 · 空壳 + `ok.json` / `m.json` / `xs.json` 多套接口 | 🟢 | — |
| TVBOX- | <a href="https://github.com/xianyuyimu/TVBOX-" target="_blank" rel="noopener">github.com/xianyuyimu/TVBOX-</a> | ⭐ 3,127 · 一木源自用 / 多线路 / 多仓 JSON + 直播源 txt | 🟢 | — |
| Tvbox-QingNing | <a href="https://github.com/Zhou-Li-Bin/Tvbox-QingNing" target="_blank" rel="noopener">github.com/Zhou-Li-Bin/Tvbox-QingNing</a> | ⭐ 2,443 · 永久更新的 TVBox / 影视仓接口与直播源，单仓多仓齐备 | 🟢 | — |
| TVBox | <a href="https://github.com/scovis/TVBox" target="_blank" rel="noopener">github.com/scovis/TVBox</a> | ⭐ 1,967 · 「一个仓库全搞定」的无广告 TVBox 源 | 🟢 | — |
| TVBox-zyjk | <a href="https://github.com/Dong-learn9/TVBox-zyjk" target="_blank" rel="noopener">github.com/Dong-learn9/TVBox-zyjk</a> | ⭐ 1,567 · 自用接口集合（tvbox / 18 / hk / js / py 多份） | 🟢 | — |
| tvbox | <a href="https://github.com/jinenge/tvbox" target="_blank" rel="noopener">github.com/jinenge/tvbox</a> | ⭐ 1,299 · 影视仓内置源，随时更新，复制即用 | 🟢 | — |
| TVBox_live | <a href="https://github.com/Supprise0901/TVBox_live" target="_blank" rel="noopener">github.com/Supprise0901/TVBox_live</a> | ⭐ 1,083 · 直播源检索 + 测速 + 优选，产出 `live.txt` / `warehouse.txt` | 🟢 | — |
| Tomorrow | <a href="https://github.com/tushen6/Tomorrow" target="_blank" rel="noopener">github.com/tushen6/Tomorrow</a> | ⭐ 2,360 · OK影视 / TVBox / 影视仓三合一配置，`tvbox.json` + `caiji.json` 双套 | 🟢 | — |

## 直播源

共 **35** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| iptv | <a href="https://github.com/iptv-org/iptv" target="_blank" rel="noopener">github.com/iptv-org/iptv</a> | ⭐ 147,688 · 全球公开 IPTV 频道集合，事实标准，按国家 / 分类切 m3u | 🟢 | — |
| Tvlist-awesome-m3u-m3u8 | <a href="https://github.com/imDazui/Tvlist-awesome-m3u-m3u8" target="_blank" rel="noopener">github.com/imDazui/Tvlist-awesome-m3u-m3u8</a> | ⭐ 30,715 · 中文直播源资源汇总，IPTV / M3U 大全 | 🟢 | — |
| live | <a href="https://github.com/fanmingming/live" target="_blank" rel="noopener">github.com/fanmingming/live</a> | ⭐ 29,240 · 可直连访问的电视 / 广播源 + 完整台标库（live.fanmingming.com） | 🟢 | — |
| iptv-api | <a href="https://github.com/Guovin/iptv-api" target="_blank" rel="noopener">github.com/Guovin/iptv-api</a> | ⭐ 26,773 · **自动采集 → 校验 → 测速 → 生成**，输出 M3U/TXT/API，可 Docker 定时跑 | 🟢 | — |
| IPTV | <a href="https://github.com/Free-TV/IPTV" target="_blank" rel="noopener">github.com/Free-TV/IPTV</a> | ⭐ 22,865 · 免费电视频道 M3U，按国家分 `playlists/` | 🟢 | — |
| iptv | <a href="https://github.com/vbskycn/iptv" target="_blank" rel="noopener">github.com/vbskycn/iptv</a> | ⭐ 11,687 · 最新可用直播源，IPv4/IPv6 双栈，成品直接下载 | 🟢 | — |
| m3u | <a href="https://github.com/YanG-1989/m3u" target="_blank" rel="noopener">github.com/YanG-1989/m3u</a> | ⭐ 11,555 · `Gather.m3u` / `Migu.m3u` 精简聚合源 | 🟢 | — |
| IPTV | <a href="https://github.com/joevess/IPTV" target="_blank" rel="noopener">github.com/joevess/IPTV</a> | ⭐ 10,271 · 抓取并自动整合多站直播源，按分辨率择取（产物已清空，只剩脚本，作抓取方案参考） | 🟢 | — |
| iptv-sources | <a href="https://github.com/HerbertHe/iptv-sources" target="_blank" rel="noopener">github.com/HerbertHe/iptv-sources</a> | ⭐ 9,124 · 自动更新源集合，站点 m3u.ibert.me | 🟢 | — |
| IPTV | <a href="https://github.com/ngo5/IPTV" target="_blank" rel="noopener">github.com/ngo5/IPTV</a> | ⭐ 6,447 · IPv4/IPv6 TVBox 电视直播 + 点播源收集 | 🟢 | — |
| myIPTV | <a href="https://github.com/suxuang/myIPTV" target="_blank" rel="noopener">github.com/suxuang/myIPTV</a> | ⭐ 5,187 · 典藏版高清源，卫视全覆盖，带台标与节目预告 | 🟢 | — |
| IPTV | <a href="https://github.com/dongyubin/IPTV" target="_blank" rel="noopener">github.com/dongyubin/IPTV</a> | ⭐ 4,821 · 体育 / F1 / APTV 专用源，每月更新 | 🟢 | — |
| IPTV | <a href="https://github.com/Meroser/IPTV" target="_blank" rel="noopener">github.com/Meroser/IPTV</a> | ⭐ 4,152 · 深度定制源列表，完美 EPG + 高清台标 | 🟢 | — |
| epg | <a href="https://github.com/iptv-org/epg" target="_blank" rel="noopener">github.com/iptv-org/epg</a> | ⭐ 3,635 · EPG 抓取工具，产出 XMLTV 节目单 | 🟢 | — |
| iptv | <a href="https://github.com/akiralereal/iptv" target="_blank" rel="noopener">github.com/akiralereal/iptv</a> | ⭐ 3,609 · 自托管源管理与分发，开箱 800+ 可播频道（央视频 / 咪咕 / 卫视） | 🟢 | — |
| Collect-IPTV | <a href="https://github.com/zilong7728/Collect-IPTV" target="_blank" rel="noopener">github.com/zilong7728/Collect-IPTV</a> | ⭐ 2,959 · 多来源采集汇总，每日更新 | 🟢 | — |
| live | <a href="https://github.com/wwb521/live" target="_blank" rel="noopener">github.com/wwb521/live</a> | ⭐ 2,931 · 高质量电视直播源，长期免费更新 | 🟢 | — |
| iptv-m3u-maker | <a href="https://github.com/EvilCult/iptv-m3u-maker" target="_blank" rel="noopener">github.com/EvilCult/iptv-m3u-maker</a> | ⭐ 2,902 · 国内 + 国外电视台 m3u，收集汇总 + 本地源脚本 | 🟢 | — |
| MyIPTV | <a href="https://github.com/SPX372928/MyIPTV" target="_blank" rel="noopener">github.com/SPX372928/MyIPTV</a> | ⭐ 2,710 · 标准协议移动直播源 | 🟢 | — |
| Beijing-IPTV | <a href="https://github.com/qwerttvv/Beijing-IPTV" target="_blank" rel="noopener">github.com/qwerttvv/Beijing-IPTV</a> | ⭐ 2,339 · 北京联通 / 移动 IPTV 频道列表，运营商级稳定 | 🟢 | — |
| CHINA-IPTV | <a href="https://github.com/xisohi/CHINA-IPTV" target="_blank" rel="noopener">github.com/xisohi/CHINA-IPTV</a> | ⭐ 2,316 · 运营商 IPTV 抓取教程 + 成品源 | 🟢 | — |
| ChinaIPTV | <a href="https://github.com/hujingguang/ChinaIPTV" target="_blank" rel="noopener">github.com/hujingguang/ChinaIPTV</a> | ⭐ 2,209 · CNTV m3u，实时更新长期有效 | 🟢 | — |
| IPTV | <a href="https://github.com/yuanzl77/IPTV" target="_blank" rel="noopener">github.com/yuanzl77/IPTV</a> | ⭐ 2,161 · **每天自动更新**，IPv4/IPv6 双栈，自定义频道，无广告 | 🟢 | — |
| tv | <a href="https://github.com/ssili126/tv" target="_blank" rel="noopener">github.com/ssili126/tv</a> | ⭐ 2,078 · 自动收集酒店电视源，**自动测试播放速度**，每日更新 | 🟢 | — |
| iptv | <a href="https://github.com/zbefine/iptv" target="_blank" rel="noopener">github.com/zbefine/iptv</a> | ⭐ 2,073 · IPTV 频道 / 影视 / 电视源（老仓，作备源） | 🟢 | — |
| collect-txt | <a href="https://github.com/kimwang1978/collect-txt" target="_blank" rel="noopener">github.com/kimwang1978/collect-txt</a> | ⭐ 1,998 · 源自动整理，txt → 标准化输出 | 🟢 | — |
| Live | <a href="https://github.com/YueChan/Live" target="_blank" rel="noopener">github.com/YueChan/Live</a> | ⭐ 1,650 · 互联网高清直播源收集 | 🟢 | — |
| iptv-sources | <a href="https://github.com/best-fan/iptv-sources" target="_blank" rel="noopener">github.com/best-fan/iptv-sources</a> | ⭐ 1,228 · 每日检测更新的 TV m3u，主打长期有效 | 🟢 | — |
| iptv-tool | <a href="https://github.com/taksssss/iptv-tool" target="_blank" rel="noopener">github.com/taksssss/iptv-tool</a> | ⭐ 1,181 · IPTV 工具箱：EPG 管理 + 源管理 + 台标，兼容 DIYP / 百川 | 🟢 | — |
| epg | <a href="https://github.com/supzhang/epg" target="_blank" rel="noopener">github.com/supzhang/epg</a> | ⭐ 1,023 · 多来源节目单抓取，生成 TVXML + 对外接口 | 🟢 | — |
| Livelist | <a href="https://github.com/Rivens7/Livelist" target="_blank" rel="noopener">github.com/Rivens7/Livelist</a> | ⭐ 1,010 · IPv6 直播源同步与常看列表 | 🟢 | — |
| awesome-iptv | <a href="https://github.com/DangJin/awesome-iptv" target="_blank" rel="noopener">github.com/DangJin/awesome-iptv</a> | ⭐ 1,238 · 可用网络电视频道（IPTV）项目的汇总清单，按项目质量排序 | 🟢 | — |
| Chinese-IPTV | <a href="https://github.com/BurningC4/Chinese-IPTV" target="_blank" rel="noopener">github.com/BurningC4/Chinese-IPTV</a> | ⭐ 1,661 · 中文 CCTV / 卫视 IPv4 频道列表 | 🟢 | — |
| Iptv-Brasil-2027 | <a href="https://github.com/Ramys/Iptv-Brasil-2027" target="_blank" rel="noopener">github.com/Ramys/Iptv-Brasil-2027</a> | ⭐ 1,549 · 巴西频道 / 电影 / 剧集 IPTV 列表，非中文区的可用样板 | 🟢 | — |
| ChinaTelecom-GuangdongIPTV-RTP-List | <a href="https://github.com/Tzwcard/ChinaTelecom-GuangdongIPTV-RTP-List" target="_blank" rel="noopener">github.com/Tzwcard/ChinaTelecom-GuangdongIPTV-RTP-List</a> | ⭐ 1,102 · 广州电信广东 IPTV 列表（IGMP/RTP 组播地址），运营商级 | 🟢 | — |

## 直连接口

共 **23** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| 0827.json | <a href="https://raw.githubusercontent.com/gaotianliuyun/gao/master/0827.json" target="_blank" rel="noopener">raw.githubusercontent.com/gaotianliuyun/gao/master/0827.json</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.02s |
| Gather.m3u | <a href="https://raw.githubusercontent.com/YanG-1989/m3u/main/Gather.m3u" target="_blank" rel="noopener">raw.githubusercontent.com/YanG-1989/m3u/main/Gather.m3u</a> | 直播源 m3u 直链，喂给 IPTV 播放器 | 🟢 | 0.02s |
| playlist.m3u8 | <a href="https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8" target="_blank" rel="noopener">raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8</a> | 直播源 m3u 直链，喂给 IPTV 播放器 | 🟢 | 0.02s |
| result.m3u | <a href="https://raw.githubusercontent.com/Guovin/iptv-api/gd/output/result.m3u" target="_blank" rel="noopener">raw.githubusercontent.com/Guovin/iptv-api/gd/output/result.m3u</a> | 直播源 m3u 直链，喂给 IPTV 播放器 | 🟢 | 0.03s |
| iptv4.m3u | <a href="https://raw.githubusercontent.com/vbskycn/iptv/master/tv/iptv4.m3u" target="_blank" rel="noopener">raw.githubusercontent.com/vbskycn/iptv/master/tv/iptv4.m3u</a> | 直播源 m3u 直链，喂给 IPTV 播放器 | 🟢 | 0.03s |
| ipv4.m3u | <a href="https://raw.githubusercontent.com/suxuang/myIPTV/main/ipv4.m3u" target="_blank" rel="noopener">raw.githubusercontent.com/suxuang/myIPTV/main/ipv4.m3u</a> | 直播源 m3u 直链，喂给 IPTV 播放器 | 🟢 | 0.03s |
| LunaTV-config.json | <a href="https://raw.githubusercontent.com/hafrey1/LunaTV-config/main/LunaTV-config.json" target="_blank" rel="noopener">raw.githubusercontent.com/hafrey1/LunaTV-config/main/LunaTV-config.json</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.06s |
| tvboxmuti.json | <a href="https://raw.githubusercontent.com/noimank/tvbox/main/tvboxmuti.json" target="_blank" rel="noopener">raw.githubusercontent.com/noimank/tvbox/main/tvboxmuti.json</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.06s |
| ok.json | <a href="https://raw.githubusercontent.com/cyao2q/files/master/ok.json" target="_blank" rel="noopener">raw.githubusercontent.com/cyao2q/files/master/ok.json</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.06s |
| %E5%A4%9A%E4%BB%93.json | <a href="https://raw.githubusercontent.com/xianyuyimu/TVBOX-/main/TVBox/%E5%A4%9A%E4%BB%93.json" target="_blank" rel="noopener">raw.githubusercontent.com/xianyuyimu/TVBOX-/main/TVBox/%E5%A4%9A%E4%BB%93.json</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.06s |
| R18.json | <a href="https://raw.githubusercontent.com/scovis/TVBox/main/R18.json" target="_blank" rel="noopener">raw.githubusercontent.com/scovis/TVBox/main/R18.json</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.06s |
| live.txt | <a href="https://raw.githubusercontent.com/Supprise0901/TVBox_live/main/live.txt" target="_blank" rel="noopener">raw.githubusercontent.com/Supprise0901/TVBox_live/main/live.txt</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.06s |
| tvbox.json | <a href="https://raw.githubusercontent.com/tushen6/Tomorrow/master/tvbox.json" target="_blank" rel="noopener">raw.githubusercontent.com/tushen6/Tomorrow/master/tvbox.json</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.06s |
| list.m3u | <a href="https://raw.githubusercontent.com/gaotianliuyun/gao/master/list.m3u" target="_blank" rel="noopener">raw.githubusercontent.com/gaotianliuyun/gao/master/list.m3u</a> | 直播源 m3u 直链，喂给 IPTV 播放器 | 🟢 | 0.07s |
| oktv.json | <a href="https://raw.githubusercontent.com/2hacc/TVBox/main/oktv.json" target="_blank" rel="noopener">raw.githubusercontent.com/2hacc/TVBox/main/oktv.json</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.07s |
| tvbox.json | <a href="https://raw.githubusercontent.com/Dong-learn9/TVBox-zyjk/main/tvbox.json" target="_blank" rel="noopener">raw.githubusercontent.com/Dong-learn9/TVBox-zyjk/main/tvbox.json</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.07s |
| tvbox.json | <a href="https://raw.githubusercontent.com/jinenge/tvbox/main/tvbox.json" target="_blank" rel="noopener">raw.githubusercontent.com/jinenge/tvbox/main/tvbox.json</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.08s |
| result.txt | <a href="https://raw.githubusercontent.com/Guovin/iptv-api/gd/output/result.txt" target="_blank" rel="noopener">raw.githubusercontent.com/Guovin/iptv-api/gd/output/result.txt</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.08s |
| 0827.json | <a href="https://raw.githubusercontent.com/qist/tvbox/master/0827.json" target="_blank" rel="noopener">raw.githubusercontent.com/qist/tvbox/master/0827.json</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.09s |
| warehouse.txt | <a href="https://raw.githubusercontent.com/Supprise0901/TVBox_live/main/warehouse.txt" target="_blank" rel="noopener">raw.githubusercontent.com/Supprise0901/TVBox_live/main/warehouse.txt</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.1s |
| fmml_ipv6.txt | <a href="https://m3u.ibert.me/txt/fmml_ipv6.txt" target="_blank" rel="noopener">m3u.ibert.me/txt/fmml_ipv6.txt</a> | TVBox / 影视仓 接口 JSON，粘进空壳「配置地址」 | 🟢 | 0.1s |
| index.m3u | <a href="https://iptv-org.github.io/iptv/index.m3u" target="_blank" rel="noopener">iptv-org.github.io/iptv/index.m3u</a> | 直播源 m3u 直链，喂给 IPTV 播放器 | 🟢 | 0.13s |
| ipv6.m3u | <a href="https://live.fanmingming.com/tv/m3u/ipv6.m3u" target="_blank" rel="noopener">live.fanmingming.com/tv/m3u/ipv6.m3u</a> | 直播源 m3u 直链，喂给 IPTV 播放器 | 🟢 | 0.13s |

## 字幕站

共 **7** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| 诸神字幕组 | <a href="https://subs.kamigami.org" target="_blank" rel="noopener">subs.kamigami.org</a> | 做最好的中日双语字幕 | 🟢 | 0.42s |
| 织梦字幕组发布站 | <a href="https://www.zmsub.top" target="_blank" rel="noopener">www.zmsub.top</a> | 字幕站站点，打开即用 | 🟢 | 0.44s |
| 神叨字幕组 | <a href="https://www.shenbibi.com" target="_blank" rel="noopener">www.shenbibi.com</a> | 字幕站站点，打开即用 | 🟢 | 0.46s |
| 讯飞同传-会议同传-专业AI同声传译设备-实时字 | <a href="https://tongchuan.iflyrec.com" target="_blank" rel="noopener">tongchuan.iflyrec.com</a> | 幕翻译软件 | 🟢 | 0.55s |
| 一站式视频翻译-AI配音-多语种字幕生成 | <a href="https://yizhi.iflyrec.com" target="_blank" rel="noopener">yizhi.iflyrec.com</a> | 讯飞译制 | 🟢 | 1.07s |
| 字幕工具箱 | <a href="https://zm.i8k.tv" target="_blank" rel="noopener">zm.i8k.tv</a> | 免费的在线字幕工具集合 | 🟢 | 1.43s |
| NEW字幕组 | <a href="https://nz99.xyz" target="_blank" rel="noopener">nz99.xyz</a> | 字幕站站点，打开即用 | 🟢 | 2.27s |

## AI找片

共 **3** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| 看剧AI | <a href="https://kanju.ai" target="_blank" rel="noopener">kanju.ai</a> | AI 找剧，输入剧情描述返回片名与可播来源 | 🟠 | 0.35s |
| 懂片AI | <a href="https://dongpian17.com" target="_blank" rel="noopener">dongpian17.com</a> | AI 找片 + 片单 + 播放三合一 | 🟠 | 0.73s |
| 搜剧AI | <a href="https://baipiaozhe.ai" target="_blank" rel="noopener">baipiaozhe.ai</a> | 用一句话描述剧情来搜片，找不到片名时特别好用 | 🟠 | 0.76s |

## 采集与自建

共 **7** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| 影视资源站大全_最新影视采集站m3u8接口/苹果 | <a href="https://www.ziyuanzu.com" target="_blank" rel="noopener">www.ziyuanzu.com</a> | 影视资源站大全 最新影视采集站m3u8接口/苹果CMS视频源测速网 - 资源组 | 🟢 | 0.45s |
| 新极品资源站 | <a href="https://jipinvip.com" target="_blank" rel="noopener">jipinvip.com</a> | 免费影视资源采集API，支持MacCMS/苹果CMS | 🟢 | 0.57s |
| 秒看电影_最新高清影视在线观看_免费电影资源网 | <a href="https://miaokan.cc" target="_blank" rel="noopener">miaokan.cc</a> | 秒看电影 最新高清影视在线观看 免费电影资源网 | 🟢 | 1.19s |
| video_vip | <a href="https://github.com/88lin/video_vip" target="_blank" rel="noopener">github.com/88lin/video_vip</a> | ⭐ 7,582 · 集成多个第三方解析接口，解锁主流视频站会员限制 | 🟢 | — |
| h-player-v2 | <a href="https://github.com/ZyqGitHub1/h-player-v2" target="_blank" rel="noopener">github.com/ZyqGitHub1/h-player-v2</a> | ⭐ 3,112 · 资源采集站在线播放器，自带采集接口对接（老仓） | 🟢 | — |
| maccms10 | <a href="https://github.com/magicblack/maccms10" target="_blank" rel="noopener">github.com/magicblack/maccms10</a> | ⭐ 2,952 · 苹果 CMS v10，绝大多数采集源站的底层程序 | 🟢 | — |
| GoFilm | <a href="https://github.com/ProudMuBai/GoFilm" target="_blank" rel="noopener">github.com/ProudMuBai/GoFilm</a> | ⭐ 2,531 · 多播放源自动采集在线影视网站，Go + Vue 全栈 | 🟢 | — |

## 源仓库

共 **12** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| TVAPP | <a href="https://github.com/youhunwl/TVAPP" target="_blank" rel="noopener">github.com/youhunwl/TVAPP</a> | ⭐ 32,129 · 全网 Android TV 盒子应用合集，含影视仓 / TVBox 壳接口配置源，自动更新 | 🟢 | — |
| awesome-zhuiju-free | <a href="https://github.com/laoma528/awesome-zhuiju-free" target="_blank" rel="noopener">github.com/laoma528/awesome-zhuiju-free</a> | ⭐ 19,472 · 你给的那个仓库本身：在线影视 / APP / 网盘 / 磁力 / 字幕 / TVBox 接口，每日检测资源 | 🟢 | — |
| YYeTsBot | <a href="https://github.com/tgbot-collection/YYeTsBot" target="_blank" rel="noopener">github.com/tgbot-collection/YYeTsBot</a> | ⭐ 16,382 · 人人影视全量资源 + 网友网盘分享，机器人 + 网站双通道 | 🟢 | — |
| awesome-iptv | <a href="https://github.com/iptv-org/awesome-iptv" target="_blank" rel="noopener">github.com/iptv-org/awesome-iptv</a> | ⭐ 13,094 · IPTV 生态的权威 awesome：播放器、源、工具、EPG 全分类索引 | 🟢 | — |
| tvapk | <a href="https://github.com/Archmage83/tvapk" target="_blank" rel="noopener">github.com/Archmage83/tvapk</a> | ⭐ 6,557 · 各大 AndroidTV APK 收集（可看 VIP 与境外台），社区贡献制 | 🟢 | — |
| Anranawsl | <a href="https://github.com/anran-world/Anranawsl" target="_blank" rel="noopener">github.com/anran-world/Anranawsl</a> | ⭐ 2,463 · 各平台会员 / 网盘 SVIP 类资源入口的清单化整理 | 🟢 | — |
| BT-btt | <a href="https://github.com/u3c3/BT-btt" target="_blank" rel="noopener">github.com/u3c3/BT-btt</a> | ⭐ 1,965 · 磁力站域名更新索引，专治磁力站频繁换域名 | 🟢 | — |
| aliyunpanshare | <a href="https://github.com/acoooder/aliyunpanshare" target="_blank" rel="noopener">github.com/acoooder/aliyunpanshare</a> | ⭐ 1,787 · 百度 / 夸克 / 阿里云盘影视资源，每日发布新剧、综艺、电影 | 🟢 | — |
| AnimeGarden | <a href="https://github.com/yjl9903/AnimeGarden" target="_blank" rel="noopener">github.com/yjl9903/AnimeGarden</a> | ⭐ 1,451 · 動漫花園镜像站，动画 BT 资源聚合 + 开放 API | 🟢 | — |
| xiangse | <a href="https://github.com/xiaohucode/xiangse" target="_blank" rel="noopener">github.com/xiaohucode/xiangse</a> | ⭐ 1,362 · 香色闺阁视频源（已归档，仅作源格式参考） | 🟢 | — |
| source | <a href="https://github.com/ZGQ-inc/source" target="_blank" rel="noopener">github.com/ZGQ-inc/source</a> | ⭐ 1,319 · 个人搜集的书源 / 图源 / 订阅源 / 直播源大型整合包 | 🟢 | — |
| stremio-addons-list | <a href="https://github.com/stremio-community/stremio-addons-list" target="_blank" rel="noopener">github.com/stremio-community/stremio-addons-list</a> | ⭐ 1,156 · Stremio 社区插件清单——每个 addon 就是一个影视源（已归档，清单仍可用） | 🟢 | — |

## 导航发布

共 **17** 条，按状态与响应速度排序。

| 站点 | 链接 | 说明 | 状态 | 响应 |
|---|---|---|---|---|
| 影视导航-好用的影视网站导航 | <a href="https://www.bmmyy.com" target="_blank" rel="noopener">www.bmmyy.com</a> | 导航发布站点，打开即用 | 🟢 | 0.14s |
| 西瓜影院导航【官网】 | <a href="https://xiguadh.com" target="_blank" rel="noopener">xiguadh.com</a> | 导航发布站点，打开即用 | 🟢 | 0.28s |
| 4k影视 · 官方入口 | <a href="https://4kvm.site" target="_blank" rel="noopener">4kvm.site</a> | 导航发布站点，打开即用 | 🟢 | 0.31s |
| 看大片导航 | <a href="https://kan.kdp.cc" target="_blank" rel="noopener">kan.kdp.cc</a> | 电影网址大全，全新的网址收藏方式。 | 🟢 | 0.37s |
| 一流影视导航 | <a href="https://16ys.top" target="_blank" rel="noopener">16ys.top</a> | 高清影视网站导航，尽在 | 🟢 | 0.48s |
| 最新电影电视剧免费影视网-好片大全 | <a href="https://www.pianyes.com" target="_blank" rel="noopener">www.pianyes.com</a> | 导航发布站点，打开即用 | 🟢 | 0.74s |
| 安逸影视导航 | <a href="https://anee.cc" target="_blank" rel="noopener">anee.cc</a> | 有安逸相伴 追剧更安逸 | 🟢 | 0.75s |
| 壁纸导航大全 | <a href="https://bizhi.2rdh.com" target="_blank" rel="noopener">bizhi.2rdh.com</a> | 免费4K高清壁纸/手机电脑壁纸入口导航 | 🟢 | 0.86s |
| FreeOK追剧也很卷_影视大全 | <a href="https://jsard.com" target="_blank" rel="noopener">jsard.com</a> | FreeOK追剧也很卷 影视大全 热门电影电视剧在线观看 | 🟢 | 0.88s |
| 6v电影（旧版66影视）地址发布页 | <a href="https://www.6v123.com" target="_blank" rel="noopener">www.6v123.com</a> | 导航发布站点，打开即用 | 🟢 | 0.89s |
| 追剧么指南 | <a href="https://zhuiju.me" target="_blank" rel="noopener">zhuiju.me</a> | 导航发布站点，打开即用 | 🟢 | 0.96s |
| 有意思电影导航 | <a href="https://www.yysdy.com" target="_blank" rel="noopener">www.yysdy.com</a> | 电影网址大全，全新的网址收藏方式。 | 🟢 | 0.99s |
| ToM玩导航 | <a href="https://www.tomwan.com" target="_blank" rel="noopener">www.tomwan.com</a> | 影视工具资源大全 - 高效网址导航平台 | 🟢 | 1.09s |
| 以一当十影视导航 | <a href="https://www.yydsok.com" target="_blank" rel="noopener">www.yydsok.com</a> | 一个能当十个用，让追剧找电影最简单化 | 🟢 | 1.11s |
| 最新电视剧电影_免费在线电影,电视剧大全在线观看 | <a href="https://www.kankanwu.com" target="_blank" rel="noopener">www.kankanwu.com</a> | 最新电视剧电影 免费在线电影,电视剧大全在线观看 - 看看屋手机版 | 🟢 | 1.17s |
| 手机壁纸大全_高清4K手机壁纸、桌面壁纸、壁纸专 | <a href="https://www.3gbizhi.com" target="_blank" rel="noopener">www.3gbizhi.com</a> | 手机壁纸大全 高清4K手机壁纸、桌面壁纸、壁纸专题精选-3G壁纸 | 🟢 | 1.77s |
| 4a影视导航-- 白嫖资源 | <a href="https://www.4adh.com" target="_blank" rel="noopener">www.4adh.com</a> | 不找了 - 这里更多优质资源！ | 🟢 | 1.85s |

## 检测机制

```
每天 00:00（北京时间）· GitHub Actions
  ├─ scripts/build_data.py   合并数据源，重建 resources.json
  ├─ scripts/check.py        并发探测每一条资源（24 线程 / 12s 超时）
  │    ├─ 2xx           → 🟢 在线
  │    ├─ 2xx 但 >3s    → 🟡 响应慢
  │    ├─ 401/403/429   → 🟠 需人机验证
  │    └─ 超时/连接失败 → 失败后走代理重试一轮，仍失败记 🔴
  ├─ scripts/gen_readme.py   重新生成本文件
  └─ git commit + push       前端数据同步更新
```

判定口径写在 `scripts/check.py` 里，改判定规则只需要改这一个文件。
所有历史状态都能在 git 提交记录里回溯。

## 数据结构

```json
{
  "id": "mtyy1.com",
  "name": "麦田影院",
  "url": "https://mtyy1.com",
  "category": "online",
  "desc": "好看的电影电视剧，海量高清影视免费在线观看",
  "tags": ["国产剧", "多线路"],
  "status": "up",
  "latency": 2.57,
  "checked_at": "2026-12-27T05:35:00Z"
}
```

完整字段见 [`data/resources.json`](data/resources.json)。

## 参与贡献

1. **补充新站**：编辑 `data/extra_sites.json` 加一条，或直接在 Issue 里贴域名。
2. **报告失效**：开 Issue 选「资源失效」模板，附上域名与你的网络环境。
3. **改判定规则**：改 `scripts/check.py` 里的状态判定，附上理由。
4. **改进前端**：`docs/` 是纯静态页面，改完直接提 PR，不用构建。

提交前请确认：不是付费订阅站、不是只放广告的空壳、能实际播放。

## 免责声明

- 本仓库只做资源索引与可用性记录，**不存储、不托管、不转码任何影片**。
- 所有链接指向第三方站点，内容版权归各自权利人所有。
- 收录不代表推荐其商业模式；请自行判断并遵守所在地法律。
- 若权利方认为某条索引不当，开 Issue 或邮件告知，会立即移除。

---

<div align="center">
<sub>每日自动检测 · 数据公开 · MIT License</sub>
</div>