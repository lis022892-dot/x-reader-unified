# x-reader-unified — 五合一免登录阅读合集

把 5 个 X 阅读开源项目的长处整合成一个技能包：**读帖 / 串文长文 / 热评 / 时间线 / 多平台 / 搜索**，一个 CLI 全搞定。无 API key、无账号 cookie、纯 Python 标准库。

## 五合一能力对照

| 能力 | 来源项目 | 本包命令 | 实测（2026-12-15） |
|---|---|---|---|
| 免费逛推特+扒热评（第一优先级） | escape9th/x-post-reader（MIT） | `comments --sort likes`、`scrape`、`thread`、`media`、`following`、`user`、`batch` | 热评：elonmusk 帖（397 回复）抓 50 条按赞排序 30→7→6… 正确；时间线 2.4s；串文 3 连发展开正确；media 偶发上游 404、重试通 |
| 串文+X 长文全文 | nyanshiba/muse-tan（MIT） | `read`（Article blocks 渲染）、`thread`、syndication 兜底 | YangOnchain 长文 100 blocks 全文 109 行输出，1.4s |
| 极简单帖三重兜底 | kazzzzzak/fxtwitter-post-reader（无 License，只学方法） | `read` 梯子 Fx v2→v1→vx→oEmbed→syndication | 主通道 0.5s；vx 本机出口 403（梯子保留，换出口可用）；oEmbed/syndication 探针 200 |
| 全平台万能阅读 | runesleo/x-reader（MIT） | `web <url>` | YouTube 元数据通（PARTIAL 标注）；通用文章抽取通；B站 API 本机 412 如实 FAIL；公众号/小红书登录墙如实 FAIL 不编造 |
| 关键词实时搜 X | kgmkm/muse-grok-x-search（MIT）+ xkit 免费链 | `search` | 免费链（Nitter∥SearXNG→FxEmbed）为默认；Grok 通道默认关，`XKIT_ENABLE_GROK=1` 才启用（耗自有订阅池） |
| 底座：趋势/热榜/涨速/健康矩阵 | Jonnyhlkw/muse-xkit（MIT） | `trends` `hot` `watch` `status` | 沿用 2026-12-11 实测通道 |

## 安装与用法

要求 Python 3.8+、curl，无第三方依赖。把本目录放到技能目录即可：

```bash
python3 scripts/xread.py status                                  # 通道健康
python3 scripts/xread.py read https://x.com/<user>/status/<id>   # 读帖/长文
python3 scripts/xread.py comments <url> --count 50 --sort likes  # 热评
python3 scripts/xread.py thread <url>                            # 串文
python3 scripts/xread.py scrape <handle> --count 20              # 时间线
python3 scripts/xread.py search "AI agent"                       # 搜 X
python3 scripts/xread.py web <youtube/bilibili/article-url>      # 多平台轻读
```

可选环境变量：`XKIT_SEARXNG_AUTOSTART=0`（关本地 SearXNG 自启）、`XKIT_ENABLE_GROK=1`（启用 Grok 搜索通道）、`XKIT_RSSHUB_URL`、`XKIT_TOR_PROXY`、`XKIT_NITTER_HOSTS` 等，详见 `scripts/xkit_core.py` 头部说明。

## 结构

```
x-reader-unified/
├── SKILL.md          # 技能总入口（路由表+边界）
├── README.md         # 本文件：五合一对照/安装/实测
├── NOTICE.md         # 来源署名与许可证清单
├── LICENSE           # MIT（底座 Jonnyhlkw）
└── scripts/
    ├── xread.py      # 统一 CLI 入口
    └── xkit_core.py  # 核心引擎（xkit MIT 底座扩展版）
```

## 已知限制（如实）

- followers 列表、search-users：上游 FxEmbed 接口实测 404/503，未整合。
- profile 小号/新号可能 404（上游缓存口径），大号正常；读不到时用 `scrape` 替代。
- B站/公众号/小红书：风控与登录墙下轻读会 FAIL，属预期行为，不绕登录。
- 镜像数据为研究用途，引用数字请对账；只查公开话题。
