# 来源与许可证清单（NOTICE）

本合集 2026-12-15 整合，方法学自以下开源项目，代码为本包自写/在 MIT 底座上扩展，未搬运限制许可证代码：

| 项目 | 星数* | 最近更新* | License | 本包吸收了什么 |
|---|---|---|---|---|
| Jonnyhlkw/muse-xkit（底座） | — | 2026-12-11 实测装入 | MIT | 核心引擎：read/comments/scrape/search/trends/hot/watch/status 八命令与回退链，复制为 `scripts/xkit_core.py` 并扩展，LICENSE 原样保留 |
| escape9th/x-post-reader | 268 | 2026-10-18 | MIT | 第一优先级：热评（comments --sort likes）、串文（thread）、时间线/media/following/user/batch 的接口选型（FxEmbed /2/*） |
| nyanshiba/muse-tan | 544 | 2026-12-07 | MIT | X Article 长文全文（article blocks 渲染）、syndication 公开端点兜底、串文与引用分开呈现的口径 |
| kazzzzzak/fxtwitter-post-reader | 0 | 2026-12-05 | 无 License | 只学方法零代码：FxTwitter→vxTwitter→oEmbed 三重兜底梯子 |
| runesleo/x-reader | 1000 | 2026-12-14 | MIT | 多平台轻读（web 命令：YouTube oEmbed/Bilibili API/通用文章抽取）与证据口径（PASS/PARTIAL/FAIL 不装读完） |
| kgmkm/muse-grok-x-search | 679 | 2026-12-13 | MIT | Grok x_search 可选通道位：默认关，`XKIT_ENABLE_GROK=1` 且本机 Grok CLI 已登录才启用，消耗自有订阅池 |

\* 星数/更新为 2026-12-15 GitHub API 快照。

未整合：x-post-reader 的 MCP server 形态、muse-tan 的 direct-network/图片下载、x-reader 的 Telegram/小宇宙转写/Playwright 登录态阅读、followers 列表与 search-users（上游接口实测 404/503，见 README 实测表）。
