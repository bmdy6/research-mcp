**从 60 个搜索渠道中按题选源，再读取原文。** 覆盖网页、论文、代码、视频、商品、招聘和社区；36 个无需浏览器，24 个通过本机 Ego Lite 使用。先列渠道目录，再选择 providers；目录收录不代表每个渠道都已配置或实时可用。

<div align="center">

<h1><img src="docs/readme/showcase/banner.zh-CN.webp" alt="research-mcp：一次提问，5 个渠道同时搜，再把原文读回来。右侧是 2026-11-11 的真实搜索输出：5 个渠道全部成功，共 119 条候选，用时 3.4 秒。" width="838"></h1>

[![CI](https://github.com/bmdy6/research-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/bmdy6/research-mcp/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-3776ab?logo=python&logoColor=white)
![依赖](https://img.shields.io/badge/CLI%20运行依赖-0-34d399)
![MCP](https://img.shields.io/badge/MCP-stdio-8b5cf6)
[![License](https://img.shields.io/badge/license-MIT-64748b)](LICENSE)

[快速开始](#快速开始) · [功能](#-功能) · [真实输出](#能力与真实输出) · [常见问题](#常见问题与限制) · [English](README.en.md)

</div>

横幅记录旧版默认全源搜索（2026-11-11）：`search "mcp server" --limit 5`，5 个渠道全部返回，汇集 119 条候选，用时 3.4 秒；当前版本有小组免费默认渠道，建议先列目录、按题选渠道，见下文；旧图不代表当前默认行为。

## 快速开始

```sh
uvx --from git+https://github.com/bmdy6/research-mcp research-mcp --help
uvx --from git+https://github.com/bmdy6/research-mcp research-mcp channels --format json
uvx --from git+https://github.com/bmdy6/research-mcp research-mcp search "mcp server" --providers hacker_news --limit 5
uvx --from git+https://github.com/bmdy6/research-mcp research-mcp fetch \
  https://github.com/cli/cli/pull/14976
```

MCP 通过 `--with "mcp>=1.0,<3"` 安装 SDK；详见[使用说明](docs/readme/reference.zh-CN.md)。

<details><summary>Claude Code / Codex / Cursor · MCP 配置</summary>

**Claude Code · .mcp.json**

```json
{"mcpServers":{"research":{"command":"uvx","args":["--from","git+https://github.com/bmdy6/research-mcp","--with","mcp>=1.0,<3","research-mcp","mcp"]}}}
```

**Codex · .codex/config.toml**

```toml
[mcp_servers.research]
command = "uvx"
args = ["--from", "git+https://github.com/bmdy6/research-mcp", "--with", "mcp>=1.0,<3", "research-mcp", "mcp"]
```

**Cursor · .cursor/mcp.json**

```json
{"mcpServers":{"research":{"command":"uvx","args":["--from","git+https://github.com/bmdy6/research-mcp","--with","mcp>=1.0,<3","research-mcp","mcp"]}}}
```

</details>

## 为什么需要它

AI agent 自带的搜索有时只给一页摘要：可能漏掉 PR 里的审查意见，无法读取 B 站视频，也可能不说明哪些来源失败了。research-mcp 把“搜”和“读原文”合成一个工具，并且把没读到的部分写进结果。

| | 以前 | 用 research-mcp |
|---|---|---|
| 查一个话题 | GitHub、HN、B站、掘金各开一个标签页 | 由 agent 选渠道，一条命令并发搜索，结果带来源 |
| 读一个 PR | 只拿到标题和描述 | 审查、行内评论、文件路径，`coverage` 写明读了几条 |
| 来源失败 | 悄悄少一块，agent 照样下结论 | `partial`、失败渠道、截断原因都在结果里 |
| 接入 agent | 每个平台装一个工具 | 3 个 MCP 工具：列目录、搜索/读原文、检查登录态 |

## ✨ 功能

<div align="center">
<img src="docs/readme/showcase/features.zh-CN.webp" alt="六项功能：一条命令搜 5 个渠道；把 PR 审查读完整；网页直接变 Markdown；没读到就明说；默认挡住内网地址；零依赖，uvx 即用。" width="838">
</div>

功能图同样保留早期 5 渠道演示；当前 60 个渠道的完整分类见[渠道目录](#免费渠道目录与选源)。

## 能力与真实输出

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/hero-dark.zh-CN.png">
  <img src="docs/readme/hero-light.zh-CN.png" alt="成功读取 GitHub PR：3 条审查、2 条行内评论，以及真实文件路径和评论节选。" width="600">
</picture>

真实 PR 读取：审查数、行内评论数、文件路径和原评论节选。

以下是 2026-11-09 的真实运行节选，保留原字段名；来源和使用方式见[使用说明](docs/readme/reference.zh-CN.md)。网络结果会变化，arXiv 仅在显式指定时启用。

| 能力 | 输入 | 真实输出节选 |
|---|---|---|
| 多渠道搜索 | `mcp server` | `"status": "partial"`；`"succeeded_channels": ["hacker_news", "bilibili", "juejin"]` |
| 网页正文 | `https://example.com` | `"via": "jina"`；`Title: Example Domain` |
| GitHub PR | `https://github.com/cli/cli/pull/14976` | `coverage.reviews.returned: 3`；`coverage.review_comments.returned: 2` |
| B站回退 | `https://www.bilibili.com/video/BV1xx411c7mD` | `"status": "partial"`；`"hint": "设置 GROQ_API_KEY 环境变量"` |
| 图表数据 | 自制 JSON-LD Dataset 样本，经真实抽取函数运行 | `### Sample`；`\| A \| 1.5 \|` |

图表项是本地样本实跑，不是在线页面读取成功的证明；只抽取页面内嵌数据，不做图像识别。B站例子只取得网页标题和回退内容，未转写音频。

## 工作流程

```mermaid
flowchart LR
  L[research_list_channels] --> A0[agent 按问题选择 providers]
  A0 --> Q[关键词或链接]
  Q --> S{research_search}
  S -->|关键词| C[仅指定渠道并发<br>免费网页 · 技术 · 视频]
  S -->|链接| F[读原文<br>网页 · PR · B站]
  C --> R[v1 JSON<br>status · errors · coverage]
  F --> R
  R --> A[agent 决定补搜或翻页]
```


1. 先调用 `research_list_channels`（CLI：`research-mcp channels`），再显式选择 `providers`；省略或传空数组时使用默认免费组 `bing,baidu,exa`，返回 `used_default_providers=true` 和说明；用环境变量 `RESEARCH_DEFAULT_PROVIDERS=hacker_news,baidu` 可覆盖，空值恢复内置默认。
2. 把候选链接传给 `fetch`；MCP 的 `research_search` 同时接受关键词或链接。
3. 检查 `status`、`errors`、`truncated` 和 `coverage`，再决定是否补搜或翻页。

## 🛡️ 靠得住的地方

- **离线回归测试。** `python3 -m unittest discover -s tests`；CI 在 Ubuntu / macOS × Python 3.10 / 3.13 上执行，另验证 MCP SDK 1.x/2.x 的 stdio。
- **默认只读公开 HTTPS。** 内网、回环和链路本地地址一律拦截，重定向逐跳复查。
- **关键词搜索只走免费路径。** 不读取 Exa 付费 key，不调用路由或重排模型；缺依赖和限流按渠道说明。URL 读取中的可选转写保持原有独立配置。

## 选项

需要 Python >=3.10；上手命令直接从 main 安装，无需克隆；需 [uv](https://docs.astral.sh/uv/getting-started/installation/) 和网络。CLI 无必装 Python 运行依赖，stdio MCP 需可选 `[mcp]` SDK。

| 参数 | 作用 |
|---|---|
| `--limit` | CLI 搜索默认 10，范围 1–40；MCP 默认 12。 |
| `--providers` | 可选，省略使用默认免费组；CLI 用逗号分隔，MCP 用字符串数组。URL 读取忽略它。 |
| `--max-age-days` | 可选 1–3650 天；默认不限制年代，保留经典论文。MCP 对应 `max_age_days`，读取 URL 时忽略。 |
| `--format json` | 输出 v1 JSON；text 当前也输出可读 JSON。 |

PubMed 显式按相关性排序；其他渠道沿用各自排序。指定日期窗口会在候选数量截断前过滤，日期缺失或不能解析的来源仍保留，不能把结果当成完整的日期筛选数据库。

### 固定证据读取评测

`python3 scripts/evaluate_evidence.py` 离线运行 12 个固定问题；加 `--live` 访问 Exa、Europe PMC、PubMed 和 AAD 原文，不调用模型或自动浏览器。可用 `--output report.json` 导出公开查询、来源标题/URL、状态、耗时及规则命中，不保存全文或凭据。离线用合成源测试解析和错误契约；在线跳过两条只适用于合成空壳/拦截页的题目，另外测试公网读取与明确拒绝。

网页读取在 Jina 不可用时，先从静态 HTML 提取可见的 main/article，再裁剪输出；已识别的 JS 空壳和高置信拦截页会明确失败。此提取器不运行 JavaScript，也不计算外部 CSS。固定题的规则命中衡量检索与正文可达性，**不等于医学正确性、产品功效或通用检索准确率**。同题基线与修复后结果见 [2026-11-24 验收](docs/acceptance-evidence-quality-2026-11-24.md)。

### 环境变量

| 变量 | 用途 | 不设置时 |
|---|---|---|
| `GROQ_API_KEY` | B站音频转写。 | 不转写；尝试网页回退，提示设置 key。 |
| `EXA_API_KEY` | 搜索忽略此变量，固定免 key 端点。 | 限流立即停止，当前进程冷却 5 分钟。 |
| `AI_GATEWAY_API_KEY` | CLI/MCP/共享 service 搜索均忽略，不执行模型重排。 | `rerank_downgraded: disabled_by_transport_policy`。 |
| `OPEN_WEBSEARCH_ROOT` | 可选：指向下面固定版本的源码安装目录。 | 查找用户缓存中的固定 revision；未安装则 `startup_failed`。 |
| `TAVILY_API_KEY` / `OPENALEX_API_KEY` | 官方 API 的免费 key；对应 `*_FREE_ONLY=1` 才启用。 | 只从环境变量读取；不要把 key 写入仓库或命令参数。 |
| `RESEARCH_MCP_ALLOW_FAKE_IP` | 精确为 `1` 时放行 `198.18.0.0/15`。 | 拦截该网段并提示代理 fake-ip 原因。 |

### 外部命令

| 命令 | 缺少或不可用的影响 | 安装入口 |
|---|---|---|
| `gh` | GitHub 搜索、仓库/Issue/PR/文件读取不可用；其他渠道继续。登录身份的权限会影响可见内容。 | [GitHub CLI](https://cli.github.com)，安装后 `gh auth login`。 |
| `bili` | B站 API 失败后的搜索备选及音频下载不可用；公开 API 搜索和网页回退仍可能成功。 | `uv tool install 'bilibili-cli[audio]'`。 |
| `curl` | HN、掘金、B站 API、Exa 搜索与 Groq 转写受影响；安全网页读取不依赖它。 | 用系统包管理器安装 curl。 |

## 免费渠道目录与选源

目录覆盖免费网页、官方 API 与本机浏览器渠道（最新增量见下表）；没有 key、没有登录也能启动；HN、网页渠道等各自工作，失败不会中断其他渠道。

### 按浏览器与登录要求选择（完整清单）

三类互斥，覆盖目录全部 60 个渠道；“不需要浏览器”不等于不需要免费 key 或 CLI 身份。

| 类别 | 渠道 ID |
|---|---|
| **不需要浏览器（36，全部 API / HTTP / 请求渠道）** | `github_search`, `hacker_news`, `arxiv`, `exa`, `juejin`, `bilibili`, `baidu`, `sogou`, `bing`, `duckduckgo`, `csdn`, `tavily`, `openalex`, `wikipedia`, `wikidata`, `crossref`, `stackexchange`, `huggingface`, `europe_pmc`, `pubmed`, `openlibrary`, `itunes_podcasts`, `mdn`, `google_news_rss`, `aihot`, `npm`, `crates_io`, `docker_hub`, `itunes_apps`, `sogou_wechat`, `hupu`, `douban`, `youtube`, `devto`, `segmentfault`, `suning` |
| **需要浏览器，不要求登录（10）** | `smzdm`, `kr36`, `amazon`, `medium`, `pypi`, `gitee`, `mafengwo`, `sspai`, `huxiu`, `lobsters` |
| **需要浏览器及已有登录态（14）** | `xianyu`, `weibo`, `jd`, `taobao`, `tmall`, `zhihu`, `xiaohongshu`, `douyin`, `boss`, `liepin`, `x`, `maimai`, `dianping`, `tieba` |

无浏览器组中，`github_search` 需已有 `gh auth login` 身份；`tavily`、`openalex` 需免费 key 和免费模式开关；`google_news_rss` 需 `RESEARCH_GOOGLE_NEWS_RSS=1`、`aihot` 需 `RESEARCH_AIHOT=1`，都仅本地个人使用；`baidu/sogou/bing/duckduckgo/csdn` 需安装固定版本 open-webSearch 的 Node 请求后端，也不会打开浏览器。

浏览器组均需显式启用 Ego Lite；“不要求登录”仍可能遇到 JS 渲染、反爬和地区限制。“需登录”是当前适配器的保守使用要求，未逐站无痕复核，不能由 HTTP 拦截推断平台必须登录。唯品会、NGA 等未接入平台不计入这三类。

`youtube`、`douban`、`hupu`、`devto` 与 `suning/sogou_wechat/segmentfault` 一样使用校验 TLS 的匿名 curl，不依赖 Ego Lite。YouTube 解析搜索主列表的 `ytInitialData/videoRenderer`；豆瓣合并公开书籍、电影、音乐分类搜索，返回规范 subject 链接；虎扑解析搜索结果标题。`devto` 通过官方 [`/api/articles`](https://developers.forem.com/api/v1#tag/articles/operation/getArticles) **精确标签筛选**（如 `python`、`中文`，可加 `#`），不支持任意全文关键词；无该标签时返回空结果，不以热门文章替代。旧浏览器实现保留在代码中供显式诊断回退，正常调用和失败都不会自动打开浏览器。

四渠道中英文实测及耗时见 [HTTP 迁移验收](docs/acceptance-http-four-2026-11-23.md)。上一轮 urllib 匿名探测因本机 CA 故障失效，已用共享 curl 脚本重测并[替换原表](docs/acceptance-browser-parallel-2026-11-23.md#登录需求和匿名-http-探测)。

| 渠道 ID | 内容 / 适合语言 | 条件与费用 |
|---|---|---|
| `baidu`、`sogou` | 中文网页、国内信息 | 免 key；可选 open-webSearch 请求子进程；反爬时 `blocked` |
| `bing`、`duckduckgo` | 中英文网页 | 同上；本出口 Bing 英文长查询相关性较弱，优先试 DDG |
| `exa` | 语义网页、站内线索 | 官方免 key MCP + curl；429/402 即停，不回退付费 |
| `github_search` | 仓库、实现线索 | 免费；需 `gh` 和已有登录身份 |
| `hacker_news` | 英文技术讨论 | 免 key；Algolia 公开 API |
| `juejin` | 中文工程文章 | 免 key；公开搜索接口 |
| `bilibili` | 课程、演示、评测 | 免 key 搜索；API 不通时可尝试已有 bili CLI |
| `jd` / `taobao` / `tmall` | 京东、淘宝、天猫商品，中英文查询 | `local_browser`，仅本机 Ego Lite、已有登录态、显式启用 |
| `xianyu` / `weibo` | 闲鱼商品（标价、想要人数、地区）、微博帖子（过滤广告），中英文查询 | `local_browser`，复用已有登录态；仅搜索页结果 |
| `smzdm` | 什么值得买好价/文章，中英文查询 | `local_browser`，无需登录可读 |
| `sogou_wechat` | 搜狗微信公众号线索，中英文查询 | 匿名 HTTP；链接为有时效的跳转链接 |
| `zhihu` / `xiaohongshu` / `douyin` | 知乎、小红书笔记、抖音作品，中英文查询 | `local_browser`，复用已有登录态；仅搜索页结果，非全文/视频转写 |
| `arxiv` | 英文论文 | 免 key；默认全部论文，`ARXIV_REQUIRE_GITHUB=1` 可限定 GitHub 链接 |
| `tavily`、`openalex` | 通用网页 / 学术 | `free_recurring`，免费 key + 对应 `*_FREE_ONLY=1`；请求前核验配额 |

目录包含 `cost_class`、`requires_key`、`requires_login`、`languages`、`content_type`、`quota_remaining`、`status`、`last_checked_at`、`license`、`upstream_terms`、`actual_backend`。`unchecked` 仅表示可尝试；`quota_remaining: null` 是未知；状态只记当前服务进程的查询尝试（可能因限流熔断而不发请求），不主动探测、不返回凭据。本机浏览器需显式启用；接入范围与限制见下方本机渠道和增量验收。

让调用方 agent 按问题选择，每题先用 1–2 个互补源，必要时换源或改词；服务不调用另一个收费模型来做决策，共享搜索即使收到旧参数 `rerank=True` 也强制关闭模型重排；显式启用的旧内部 Python 重排函数与此免费入口分开：

- 国内信息 → `baidu`，需要补充时 `sogou`；被拦就换公开来源。
- 英文概念 / 官网 → `duckduckgo`，补 `exa` 或 `bing`；不要把共享索引当成独立佐证。
- 报错 / 实现 → `github_search` + `stackexchange` + `juejin` + `csdn`，官方文档可加网页 `site:` 查询。
- 论文 → `arxiv` + `openalex` + `crossref`；arXiv 的 GitHub 链接过滤默认关闭。
- 买东西 → 用 `jd` / `taobao` / `tmall` 查商品展示价，`smzdm` 查好价与文章线索，再用 `bilibili` 看评测；前四个需显式启用本机浏览器。

```json
{"query":"Docker compose depends_on healthcheck","providers":["duckduckgo"],"limit":5}
```

### 可选安装网页引擎与 CSDN

基础 CLI 仍无必装 Python 运行依赖。网页引擎额外需要 Node.js >=20、npm、git，并显式安装上游；搜索和 MCP 启动不会自动下载：

```sh
git clone https://github.com/bmdy6/research-mcp.git
cd research-mcp
python3 scripts/install_open_websearch.py
research-mcp search "检索增强生成" --providers baidu,duckduckgo --limit 5
```

若未安装本包，最后一行可用 `python3 -m research_mcp search ...`。安装器固定 open-webSearch **2.2.0** / commit `2562c9233a945c18fa9d08b7e450ca218a8853b6`，执行上游 lockfile 的 `npm ci --ignore-scripts` 和构建。安装目录在用户缓存，`OPEN_WEBSEARCH_ROOT` 仅可指向该 revision 的构建目录；每次搜索核验 commit。Python 通过小型 Node bridge 调用上游搜索服务，固定 `SEARCH_MODE=request`，一个子进程只指定一个引擎，不走上游 CLI 的自动 daemon 路由，也不启动浏览器。源码和依赖的许可见 [第三方说明](THIRD_PARTY_NOTICES.md)。

### 逐渠道状态

`channel_statuses` 区分 `ok`、`empty`、`blocked`、`auth_required`、`quota_exhausted`、`parse_error`、`startup_failed`、`timeout`、`connection_failed`、`unsupported`。失败的同名状态也写入 `failed_channels[].status`；上游报错只映射固定短消息，不回显 key、路径或原始异常。HTTP 200 + 上游 `partialFailures` 仍判失败，不能当空结果。结果保留发现渠道、实际后端和原始排名。

[2026-11-23 真实验收与 20 题对比](docs/acceptance-2026-11-23.md)记录通过、限流、反爬和未完成的浏览器测试；这些是一次本机观察，不是上游可用性承诺。

## 与 Agent Reach 对比

research-mcp 一列按 **2026-11-30** 源码核对；Agent Reach 一列沿用 **2026-11-09** 的固定快照，未重新调研其最新版本。

| 维度 | research-mcp | Agent Reach |
|---|---|---|
| 操作入口 | 本包 CLI + 三个 stdio MCP 工具：列目录、搜索/读取、检查登录态。 | README 展示 `agent-reach <渠道> <动作>`、`read` 和自然语言安装管理。 |
| 平台范围 | 60 个目录搜索渠道；先列目录，按题选源；网页、GitHub、B站读取。 | README 默认列 B站、V2EX、GitHub、YouTube、web；另有可选和实验渠道。 |
| 登录与配置 | 免费搜索不读取付费 key；GitHub 使用已有 gh 身份；转写独立配置。 | README 说明部分平台复制已有浏览器登录，并提供专用浏览器与会话管理。 |
| 失败与覆盖 | v1 JSON 的 partial、错误码、截断和 GitHub coverage。 | README 说明每个平台按有序工具列表尝试首选和备选。 |

依据：[本包入口](research_mcp/cli.py)、[搜索与读取](research_mcp/research.py)、[结果契约](research_mcp/result_contract.py)，以及 [Agent Reach README 固定快照](https://github.com/Panniantong/Agent-Reach/blob/c70ae6da5d39bc90e09ad2ae0575ccc89f31e284/README.md)与[CLI 实现](https://github.com/Panniantong/Agent-Reach/blob/c70ae6da5d39bc90e09ad2ae0575ccc89f31e284/agent_reach/runtime/cli.py)。

## 常见问题与限制

**能读取哪些地址？** 设计用途是只读公开 HTTPS；HTTP 会先升级为同主机 HTTPS。安全网页链拦截内网、回环和链路本地地址，并逐跳检查重定向；GitHub 走有权限的 gh API，不是匿名公开边界，不要据此部署公共网关。

**什么时候开 fake-ip？** 仅在确认可信代理把域名解析到 `198.18.0.0/15` 时设为 `1`；这会放宽该特殊非公网网段，错误的 DNS/代理配置可能访问非预期目标。其他私网仍拦截，普通网络不要开启。

**为什么搜不到或没有文字稿？** Exa 免费通道会限流，失败不等于不存在；B站转写需要 `bili`、`GROQ_API_KEY` 和可下载音频，下载链还可能需要登录/音频依赖。没有 key 时网页回退不保证成功，也不等于视频已读完。

**Mac 上 HTTPS 失败怎么办？** python.org 版 Python 先运行安装目录中的 `Install Certificates.command`；这是 [Python 官方安装步骤](https://docs.python.org/3/using/mac.html)，不要关闭证书校验。三款客户端的配置均已按原 argv 通过 stdio 工具发现和调用；这不等于 GUI 界面操作已验收。

## 参与贡献

提交问题时附 Python 版本、命令和脱敏后的错误码；CI 在 Ubuntu/macOS × Python 3.10/3.13 跑离线测试，并单跑可选 MCP stdio。

## 许可证

[MIT](LICENSE)。网页及转写内容的权利归原权利人；请遵守上游条款。

<div align="center">

觉得有用就点个 ⭐，下一个渠道加什么，欢迎提 Issue。

</div>


### API 渠道与按问题选源

下表补充同一目录中的 API 类渠道。默认组仍是 bing、baidu、exa；新增渠道都由 agent 点名。中英文实测数据和限制见 [本轮 API 验收](docs/acceptance-api-2026-11-23.md)。

| 渠道 ID | 内容 | 免费条件 |
|---|---|---|
| `tavily` | 全网网页，固定 basic | Researcher 免费账号，PAYG 关闭；环境变量 key + FREE_ONLY，调用前核对免费额度 |
| `openalex` | 学术论文元数据与摘要 | Free Plan；环境变量 key + FREE_ONLY；每日免费预算、零预付余额核验 |
| `wikipedia`, `wikidata` | 百科、实体 | 官方 API，免 key；中文输入用中文接口 |
| `crossref`, `europe_pmc`, `pubmed` | DOI/学术、生物医学 | 官方 API，免 key；医学主题检索不等于医疗建议 |
| `stackexchange` | Stack Overflow 技术问答 | 官方 API，免 key；遵守 backoff 和 quota_remaining |
| `huggingface` | 公开模型 | Hub API 免 key，当前只搜模型名，不涵盖全部数据集和 Spaces |
| `openlibrary` | 图书 | 官方 API 免 key |
| `itunes_podcasts` | 播客节目 | Apple Search API 免 key |
| `csdn` | 技术文章 | 同一固定版本 open-webSearch，request 模式 |
| `arxiv` | 论文 | 默认保留没有 GitHub 链接的论文；`ARXIV_REQUIRE_GITHUB=1` 可开启原过滤 |
| `bilibili` | 视频 | 综合相关排序 totalrank，保留上游顺序，避免重新按发布日期打乱英文相关结果 |

例如：查报错 → `github_search,stackexchange,juejin,csdn`；查论文 → `openalex,crossref,arxiv`；查生物医学 → `pubmed,europe_pmc`；查图书或播客 → `openlibrary,itunes_podcasts`；了解概念 → `wikipedia,wikidata`；找开源模型 → `huggingface,github_search`。

购物问题组合为 **京东/淘宝/什么值得买 + B站**：先查商品展示价与好价线索，再用评测补体验。可按问题少选 `jd,taobao,tmall,smzdm,bilibili` 中的渠道，价格和规格回商品页核对。

```bash
research-mcp search "轻薄本 14英寸" --providers jd,bilibili --limit 5 --format json
```

其中 `jd` 需要以下本机设置；浏览器提示未处理时会作为失败渠道返回，B站仍独立执行。

#### 免费 key 的运行时注入

服务不自动读取 vault。在源码目录可用显式启动器 `python3 scripts/run_free_search.py --verified-free-accounts --tavily-payg-disabled -- search "人工智能" --providers tavily,openalex --limit 3 --format json`：从本机 vault 只取这两个 key 注入 CLI 子进程环境，不打印 key、不修改 vault；这两个确认参数仅在账号免费且已核对 PAYG Disabled 后使用。将本机已确认免费账号的值注入子进程环境：`TAVILY_API_KEY`、`TAVILY_FREE_ONLY=1`、`OPENALEX_API_KEY`、`OPENALEX_FREE_ONLY=1`。不要把 key 填进命令参数、README 或 MCP 工具入参。省略 key/确认开关时该渠道返回 auth_required，其他渠道继续。

当 Tavily 配额响应的 `paygo_limit=null` 时，还需显式设置 `TAVILY_PAYG_DISABLED=1`，表示已经在账号页面核对 PAYG Disabled；不能仅从 null 推断关闭。字段缺失、正数付费上限或已有付费使用量都会拒绝。Tavily 固定 basic，不使用自动搜索深度、收费回答或原文选项；调用前核对 Researcher/free、PAYG 为零及免费额度。OpenAlex 调用前核对每日预算不超过 $1、预付余额为零、剩余额度覆盖本次检索；预算字段异常即停止。免费账户与关闭付费是前提；检查无法对别的客户端并发消耗做原子预留。402/429 停止并短期熔断，无自动重试或付费回退。

#### 本机 Ego Lite 渠道（可选）

已接入 `jd`、`taobao`、`tmall`、`smzdm`、`zhihu`、`xiaohongshu`、`douyin`、`xianyu`、`weibo`，`cost_class=local_browser`；其中什么值得买无需登录可读，其余按需要已有登录态登记。需安装 ego-browser，只用于本地 CLI / stdio MCP，不进入匿名公开搜索白名单，默认渠道不包含它们。支持具备 POSIX 文件锁的 macOS/Linux 本机；缺依赖或不支持的平台返回 `startup_failed`。

1. 在 Ego Lite 中准备一个本任务专用的现有任务空间与页面，并交给 agent 控制。渠道会用 newPage 创建独立页面并在结束时关闭，只保留用户已有登录页。
2. 在启动本机 research-mcp 的进程环境显式设置：

```bash
export RESEARCH_LOCAL_BROWSER=1
export RESEARCH_BROWSER_SPACE_ID=123 # 替换为现有任务空间数字 ID
export RESEARCH_BROWSER_CONCURRENCY=4 # 本进程浏览器并发上限，1–16
```

上述 123 是空间 ID 示例；本包不会创建浏览器实例、任务空间或接管用户。RESEARCH_BROWSER_PAGE 已不再使用。未启用、无空间或控制权在用户时返回 `auth_required`；缺 CLI 返回 `startup_failed`。权限提示和登录/验证码由本人处理，渠道不重试、不绕过、不导出 cookie。

通过 `ego-browser nodejs -e` 仅导航搜索页和读 DOM，不滚动翻页、不访问私有接口。不同平台并发，同一平台跨线程/CLI 进程通过独立文件锁保持每次完成后至少 5 秒间隔（淘宝/天猫共用限流）；并发上限按进程配置，SDK 页预算不足时等待空位，不关已有页。子进程超时 45 秒，每页最多 40 条。结果 `price` 为人民币字符串：京东只读取可辨认的未优惠标价，注明“页面标价，未含券/国补”；淘宝/天猫保留页面展示价及“国补后/补贴后/优惠后”等条件，不推算原价或结算价。闲鱼 `price_note=页面标价，非成交价`，不推算运费、规格价或最终成交价；`want_count` 保留页面数量文本（例如 `1.2万`），没展示时省略，`region` 为页面地区。微博过滤标为“广告”的卡片，仅收录带帖子链接的正文，忽略用户卡片和智搜回答；正文属于发帖者陈述，未经事实核查。什么值得买仅返回好价/文章标题与链接，不解析成交价。页面改版会返回 `parse_error`，有明确无结果提示才返回 `empty`。

小红书只返回笔记规范链接，不携带 `xsec_token` 或签名图片地址；该链接单独打开可能仍需登录或平台校验。抖音由卡片公开 ID 构建视频/图文链接，依赖当前页面类名。搜狗微信返回搜索结果中的公开跳转链接及摘要，不保证链接长期有效或文章全文可读。所有结果仅代表本次搜索页展示，未逐条验收落地页。

Ego Lite 本地网络策略需在 `chrome://policy`（会显示为 `ego://policy`）核验，写入 defaults 不等于已加载。本轮点击“重新加载政策”后三条阻止策略均为“正常/推荐”，8 个渠道的适配验收可继续；期间仍有一次 SDK 权限提示，不能保证所有网站永不再弹。渠道不会自行授予本地网络权限或接管用户。

#### 本机浏览器未支持清单与原因

| 平台 | 原因 |
|---|---|
| 拼多多 | 已登录；搜索页等待后可渲染商品与标价，中文标题存在短片段；中英文卡片均没有商品链接，中文卡片也未见公开商品 ID，滚动未解决。正常 `/search.html` 入口转门户；当前只读搜索 DOM 无法生成可定位的商品结果，因此暂不接入，不猜造链接、不读取私有状态或接口 |
| V2EX | 站点入口出现 Cloudflare“正在进行安全验证”，未能进入搜索；未绕过验证，也未把节点列表当搜索结果 |
| linux.do | 注册需要邀请码，用户确认不接；保持不支持，未尝试注册或绕过邀请限制 |

以上是本次浏览器登录态与访问环境的结论，不代表平台永久不可用。13 个平台均有接入或不支持结论；逐平台双语结果、耗时和字段见 [本机浏览器验收记录](docs/acceptance-local-browser-2026-11-23.md)。登录后闲鱼/微博的补充验收及拼多多排查见 [补充记录](docs/acceptance-logged-in-browser-2026-11-23.md)。这些限制不影响其他免费渠道启动与查询。


### 免费渠道增量（2026-11-23）

新增渠道均需显式 `--providers`，不改变默认组。API 使用同一有界 HTTPS 传输，不安装包、拉取镜像或打开 App。

| 渠道 ID | 用途 | 免费条件 / 双语实测 |
|---|---|---|
| `npm` | JavaScript 包搜索 | 官方 Registry API，免 key；中文、英文各 2 条 |
| `crates_io` | Rust crate 搜索 | 官方 API，免 key；中文、英文各 2 条 |
| `docker_hub` | 容器仓库搜索 | 官方公共搜索，免 key；中文明确空结果、英文 2 条 |
| `mdn` | Web 文档搜索 | MDN 自有搜索 API，免 key；固定 en-US 文档库，中文、英文各 2 条；中文相关性有限 |
| `itunes_apps` | App Store 应用列表 | 官方 iTunes Search API，免 key；CN 区，中文、英文各 2 条；应用本身可能收费 |
| `google_news_rss` | 新闻标题和原站跳转线索 | **仅本地个人使用、默认关闭**；设置 `RESEARCH_GOOGLE_NEWS_RSS=1` 后仍需指定 provider；双语适配器冷却后各返回 2 条；期间遇到 429，限流会报 `quota_exhausted` |
| `aihot` | AIHOT 中文 AI 资讯（大量来自 X）：精选、全部动态、分类、热点榜、关键词搜索；中文摘要 + 原文链接 + 发布时间 | **仅本地个人使用、默认关闭**；设置 `RESEARCH_AIHOT=1`。查询写法：`*` 过去 24 小时精选，`all` / `all:<分类>` 全部动态（分类：ai-models、ai-products、industry、paper、tip、opinion），`hot` 热点榜，其它按关键词搜最近 7 天；每次最多 30 条；走官方匿名 Agent API v1，不做镜像或转发站点 |

Google News 不进入匿名公开适配器白名单；只读取 RSS，保留 Google 链接，不解码跳转、不绕登录。它不是有稳定配额保证的 API。官方接口依据：[npm](https://api-docs.npmjs.com/)、[crates.io](https://crates.io/data-access)、[Docker Hub](https://docs.docker.com/reference/api/hub/latest/)、[MDN Yari](https://github.com/mdn/yari)、[Apple](https://performance-partners.apple.com/search-api)。实测边界见[增量验收记录](docs/acceptance-more-free-2026-11-23.md)。

按问题选渠道：

```bash
# 开发：先查包与规范，再核对维护情况；不下载或执行包。
research-mcp search "websocket" --providers npm,crates_io,mdn --limit 5 --format json
# 生活：找记账 App 与社区使用体验；应用价格回商店确认。
research-mcp search "记账" --providers itunes_apps,smzdm --limit 5 --format json
# 求职：当前可用的公开讨论线索。BOSS/猎聘需等职位列表验收，不能用推荐页冒充搜索。
research-mcp search "Python 招聘 苏州" --providers bing,baidu --limit 5 --format json
```


#### 第 6 轮浏览器增量

下面保留第 6 轮历史验收；当前 `suning`、`segmentfault`、`hupu`、`douban`、`youtube`、`devto` 已迁移为匿名 HTTP，搜狗微信也走 HTTP。其余渠道通过本机 Ego Lite 的 `local_browser` 方式使用，沿用上面的环境变量、空间选择和按平台限频。均需显式指定 provider，不进入默认组或匿名公开搜索。最新分类与 HTTP 实测以上方清单为准。

| 渠道 ID | 平台与范围 | 本次双语结果 |
|---|---|---|
| `boss` / `liepin` | BOSS直聘、猎聘职位标题与规范链接；已有登录态，只搜职位，不沟通、不投递；BOSS 不猜测字体编码薪资 | 均有结果 |
| `hupu` / `kr36` / `sspai` / `huxiu` | 虎扑、36氪、少数派、虎嗅搜索；虎嗅只读点击取得公开链接，每次最多 2 条并关闭临时页 | 均有结果 |
| `douban` | 豆瓣书影音条目；当前 HTTP 返回规范 subject 链接，不抓个人内容 | 均有结果 |
| `youtube` / `x` | YouTube 视频标题/链接、X 帖子文本/链接；X 使用已有登录态；不转写视频，帖子陈述未经核实 | 均有结果 |
| `medium` / `devto` / `segmentfault` | Medium、dev.to、SegmentFault 文章搜索；不保证会员正文可读 | Medium、SegmentFault 双语通过；dev.to 英文通过，中文页面可读但适配调用 `startup_failed` |
| `pypi` / `gitee` / `lobsters` | PyPI 包、Gitee 仓库、Lobsters 故事搜索的讨论页；不安装包；Lobsters 显式选择 stories | 均有结果 |
| `amazon` / `suning` / `mafengwo` | 亚马逊、苏宁商品，马蜂窝旅行商城产品；仅标题与链接，不推断价格、库存、预订条件 | 均有结果 |

```bash
python3 -m research_mcp search "python" --providers boss,liepin --limit 4
python3 -m research_mcp search "人工智能" --providers huxiu,kr36 --limit 4
python3 -m research_mcp search "python" --providers pypi,gitee --limit 4
```

所有渠道返回的都是本次检索线索。YouTube 当前地区/语言会影响结果；豆瓣当前返回书影音 subject 链接，未逐条验证详情页；少数派和 Medium 搜索可能包含付费内容。亚马逊不沿用旧商品渠道的人民币 `price` 契约，只返回标题/链接。请求改版、挑战或未识别结果均报失败，不冒充空结果。

已在 policy 页点击重载并确认 `DefaultGeolocationSetting=2`、`DefaultNotificationsSetting=2` 状态正常。本次只操作空间 15，未操作空间 14；未出现新的浏览器权限提示。后续若弹出浏览器权限提示，记录站点/类型并跳过，不自动授予权限或接管用户。

#### 本轮不支持与登录清单

| 平台 | 当前原因 |
|---|---|
| 飞猪 | 首页提交时中文可读、英文明确空；后续直接搜索触发阿里滑块验证，未绕过，未接入 |
| 携程 | 双语联想项可读，但 Enter 后仍在首页，链接为 javascript:void(0)；没有把联想项或首页推荐当作正式搜索列表 |
| Product Hunt | 英文 Python 产品卡可读；中文返回 iOS 等不相关产品，未通过双语相关性与规范链接验收 |
| 酷安 / 得物 | 当前网页分别为 App 下载首页、官网介绍/下载入口，未找到可用关键词搜索列表 |
| 美团 | 消费搜索地址双语均转企业站 Not Found |
| 唯品会 | 搜索仍跳登录页，需用户重新登录/确认保存 |
| IT之家 | 用户决定不接入，本轮未测试 |
| 博客园 / 拉勾 / Reddit / 1688 / 天眼查 / 企查查 | 第 6 轮已遇人机验证、滑动验证、风控或脚本挑战，不绕过；本次未重测 |
| GDELT | 第 6 轮双语均 429；本次未重测，不自动重试 |

**待用户处理：唯品会重新登录、NGA 账号权限（威望大于 0）。** 脉脉、大众点评、百度贴吧已确认登录并接入。IT之家不接入。 BOSS、猎聘、X 本次复用已有登录态，不代表匿名可读。飞猪虽有已有登录态，仍触发滑块验证。

这是本次环境的结果，不代表平台永久不可用。最新 [26 平台浏览器验收](docs/acceptance-round-six-browser-2026-11-23.md) 及规范化 JSON 补全了此前 [43 项候选矩阵](docs/acceptance-more-free-2026-11-23.md#full-candidate-matrix-43-platforms) 的浏览器待验项。

### 如何保持登录

登录时勾选“记住我/保持登录”；Ego Lite 不要清除 Cookie，也不要启用退出时清理站点数据。定期在已交给 agent 控制的任务空间运行：

```bash
research-mcp login-status
```

MCP 工具为 `research_login_status`。逐个平台打开轻量页面、读取可见登录标记，然后关闭自己开的页；不自动登录，不读取/保存密码或 Cookie。`logged_in` 为正向账号标记，`expired` 为明确登录跳转/提示，`blocked` 为验证拦截，`restricted` 为账号权限限制；`unknown` 需手工确认，不能当作过期。返回 `expired` 与 `needs_attention` 清单。网站仍可主动使会话过期，浏览器设置不能保证永久登录。

新增浏览器渠道：`maimai`（脉脉）、`dianping`（大众点评，搜索默认上海城市 1）、`tieba`（贴吧）。脉脉最多打开两条结果以取得真实帖子链接；这些临时详情页也会关闭。苏宁 `suning`、搜狗微信 `sogou_wechat`、思否 `segmentfault`、YouTube `youtube`、豆瓣 `douban`、虎扑 `hupu`、dev.to `devto` 均走匿名 HTTP，不依赖 Ego Lite。唯品会、NGA 等待用户处理登录/账号权限；IT之家按用户决定不接入、不测试。

本次匿名 HTTP 探测、渠道登录需求、耗时及并发对比见 [验收记录](docs/acceptance-browser-parallel-2026-11-23.md)。

### 本地 MCP 优先搜索 X

显式启用 `RESEARCH_LOCAL_BROWSER=1` 后，可设置 `RESEARCH_BROWSER_SPACE_ID=auto` 临时创建并清理工作区，或使用现有受控工作区数字 ID。未设置 `RESEARCH_DEFAULT_PROVIDERS` 且省略 providers 时，普通公开关键词会先查 X（原词、比较、成本与反例），再查免费默认组。小于 5 条的请求只查原词。任一 X 查询失败即结束补搜，保留其他来源。无 Ego Lite 时 X 渠道可能使用 Exa 公开索引。不要提交私有搜索词。

目标为 5–10 个不同作者，按帖子、账号与正文去重。账号数不能证明观点独立，需检查原帖和转载关系。URL、site:、超过 450 字的查询及指定渠道不扩展。仅查常规渠道可显式传入 providers。公开 HTTP 不启用此策略。
