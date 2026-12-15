---
name: x-reader-unified
description: 五合一免登录阅读技能包——读 X 单帖与长文（Article 全文）、展开串文、扒热评（按点赞排序）、博主时间线/资料/媒体/关注、关键词搜 X、趋势与中文热榜，外加 YouTube/B站/公众号等链接的轻量多平台阅读。无 API key、无账号 cookie。Use when the user shares an x.com link, asks for hot comments, a thread, an account's timeline, what X is saying, or drops a YouTube/Bilibili/article link to read. 2026-12-15 实测可用。
---

# x-reader-unified — 五合一阅读合集

统一入口 `scripts/xread.py`（核心 `scripts/xkit_core.py`，MIT 底座 Jonnyhlkw/muse-xkit 扩展版）。每条命令末尾打印 `[xkit] channel=... elapsed=...`，汇报时带实际通道。来源与许可证见 `NOTICE.md`。

```bash
XKIT_SEARXNG_AUTOSTART=0 python3 ~/workspace/custom-skills/x-reader-unified/scripts/xread.py <命令>
```

## 命令与路由

| 用户意图 | 命令 |
|---|---|
| 贴 x.com 链接读正文（含 X 长文全文） | `read <url>` |
| 展开作者串文 | `thread <url>` |
| 评论区 / 热评（高赞在前） | `comments <url> --count 50 --sort likes` |
| 博主最近发了什么 | `scrape <handle> --count 20` |
| 博主资料 / 带图帖 / 关注列表 | `user <handle>` / `media <handle>` / `following <handle>` |
| X 上大家怎么说某话题 | `search "<query>"` |
| 现在什么火 | `trends` / `hot [weibo\|zhihu\|douyin\|...]` |
| 盯关键词热度涨速 | `watch <关键词...>` |
| 一堆链接批量读 | `batch <file>`（一行一个 URL） |
| YouTube/B站/公众号/文章链接 | `web <url>`（轻读，读不到如实 FAIL/PARTIAL） |
| 通道健康 | `status` |

## 通道与边界

- read 回退梯子：FxEmbed v2 → v1 → vxTwitter → 官方 oEmbed → X syndication 公开端点 → 可选自备助手 → 活浏览器兜底。长文 Article 正文随 v2 一并渲染（标题+分段）。
- 热评排序只在已抓取的评论内按点赞排；要更全的热评先加大 `--count/--pages` 再排。
- search 免费链优先（Nitter∥SearXNG→FxEmbed）；Grok x_search 是可选付费池通道，**默认关**，仅 `XKIT_ENABLE_GROK=1` 且本机 Grok CLI 已登录时启用，输出标明所耗池。
- web 多平台是轻读：YouTube 只到元数据（无字幕转写）、B站接口可能被风控（412 如实报错）、公众号/小红书常被登录墙挡——读不到就说读不到，不编造（证据口径学 runesleo/x-reader）。
- 只读公开通道：永不登录 X、不发帖、不导出 cookie；批量守速率、顺序请求、失败落下一路不重试循环。
- 镜像数据只作研究，引用数字须对账（与 muse-xkit 既有规矩一致）；搜索词经第三方镜像，只查公开话题。

## 怎么喊它

「读一下这个帖子」「扒一下热评」「展开这个串文」「看看这个博主最近发了啥」「X 上大家怎么说 X」「这个 B站/公众号链接读一下」——直接贴链接即可。
