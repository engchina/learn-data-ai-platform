# 交接（2026-12-25）

这个仓库是在 learn-oracle-graph 的会话里建的。在这里开新会话时，先读这份交接，再读 `CLAUDE.md`（作业规则）、`design/README.md`（设计）和 `design/07-未決事項.md`（待定事项）。新会话看不到之前的对话，需要的内容都写在这里了。

## 目标

tom 给了一份招聘信息（7 个数据与 AI 平台岗位），要写一本日文新书：

- 覆盖招聘的**所有**要求。
- step by step 的动手教材，边做边学。
- 写作和截图的要求与 learn-oracle-graph 相同。

招聘图片、岗位与职位说明的来源在 `raw/requirements/`（不进 Git，用 zip 单独传递，见下面的「换机器」）。要求已用自己的话整理进 `design/08-募集要件対応表.md`。

## 现在的状态

- GitHub：`engchina/learn-data-ai-platform`（**私有**），分支 main。
- 设计是在另一台 PC 上做的，那台配置不够。**现在在新机器上开发**，配置已测好，记在 `design/03` 第 2 节：CPU、内存、磁盘够用，GPU 只有 8GB（目标 16GB）。
- 截图已在新机器上试通：WSL2 里运行 `tools/chrome.py open` 和 `bridge`，再用 `tools/shoot.py`（用法见 `design/05` 第 2 节）。
- kind、kubectl、Helm、JDK 17、Maven 已装好（`java` 默认仍是 25）。
- **纵线已在实机上打通**：Kafka → Flink → Iceberg（Polaris + RustFS）→ Spark，条数和金额与正确答案一致。结果和注意点在 `design/03` 第 4 节，文件在 `labs/probe/`。kind 集群 `shiosai-probe` 已停止（没有删除），没有 tom 同意不要删。
- `~/.bashrc` 和 `~/.profile` 的 `UV_PYTHON` 指向不存在的 `/usr/bin/python3.12`，所以 uv 命令要加 `--python 3.12`（没有改 tom 的个人配置）。
- 已有：规则（`CLAUDE.md`）、设计（`design/00〜08`）、工具（`tools/`）、版式（`book/print.css`）、CI（`.github/workflows/book.yml`）。
- **第1〜28章、第30〜44章、第47章、第49章、第53〜54章的正文已写好**，都在实机上做过，图在 `images/ch01`、`ch03`、`ch04`，记录在 `verification/`。集群 `shiosai-a`（4 个节点）已建好。
- inotify 上限保持 128（tom 决定），所以 `shiosai-a` 和 `shiosai-probe` 不能同时开。数字和影响在 `design/03` 第 4 节末尾，第24章会受影响。
- 第4章的练习目录是 `~/shiosai-tools` 和 `~/shiosai-tools-vague`（在仓库外，免得 Claude Code 读到本仓库的 `CLAUDE.md`）。
- 第27〜55章是骨架（`course/`，都带 `SKELETON` 标记，正文未写），另有、演习数据（`data/generate.py`、`data/verify.py`，说明在 `design/02` 第 3 节）、统一命令 `./labctl`（说明在 `design/02` 第 4 节）。
- 还没有：第29章、第45〜46章、第48章、第50〜52章、第55章的图和示例代码（`labs/chNN/`）。除纵线用到的组件外，其他组件还没有在实机上搭过。
- 已在临时副本里试过：`check.py`、`fill_results.py --check` 通过；`make_skeleton.py` 能生成 55 章骨架；`publish.py` 能组出 PDF，版面检查通过；01 和 08 的要求编号双向一致。

## tom 已经定下的事

| 项目 | 决定 |
|---|---|
| 范围 | 覆盖招聘的所有要求 |
| 形式 | 日文，step by step，边做边学 |
| 规则 | 沿用 learn-oracle-graph 的写作和截图要求 |
| 对象存储 | 用 RustFS，不用 MinIO |
| 招聘 | 书里不提海报和招聘的事 |
| 篇幅 | 9 部 55 章，一册，章节按 `design/01` 的方案 |
| AI 编程代理 | 只用 Claude Code，不涉及 Codex |
| 书名、题材 | 「手を動かして学ぶ データ＆AI 基盤」、「しおさいマーケット」 |
| 环境 | 只用这台机器，不用云，按机器现有配置进行；做不了的内容用文字说明，并写明没有试过 |

除此之外（版本组合、开发语言等）都是 Claude 的方案，tom 还没有确认。

## 换机器：在新机器上的准备

1. 克隆仓库：`gh repo clone engchina/learn-data-ai-platform`（私有仓库，先由 tom 登录 `gh`）。
2. 把 `learn-data-ai-platform-raw.zip` 解压到仓库的根目录，得到 `raw/requirements/`。`raw/` 已在 `.gitignore` 里，不会被提交。没有这个 zip 也能开工，只是看不到招聘图片和来源链接。
3. 装 Python 3.12、uv、Chrome，运行 `python tools/check.py`，应显示「問題はありません」。
4. 测机器的配置，填进 `design/03-環境と前提.md` 第 2 节的表。
5. 运行 `docker ps -a`，确认有没有 tom 的其他容器，不要动它们。
6. 需要参考成书的写法时，看公开仓库 `engchina/learn-oracle-graph`（例如 `course/02-sql-pgq/ch07.md`）。

## 调研得到的结论

- **海报之外的要求**：职位说明比海报详细。最容易漏的是「用 AI 编程代理做生产级软件」，7 个岗位里至少 5 个写明了，所以放进第4章并贯穿全书。
- **版本不能都用最新**：Iceberg 1.12.0 没有 Spark 4.2 以上的 jar，Paimon 2.1.1 没有 Flink 2.3 以上的 jar。因此定为 Spark 4.1.4、Flink 2.2.2。依据在 `design/03`。
- **Polaris 的作用**：Iceberg 表的目录服务，管理有哪些表、当前版本是哪个、谁能读写。RustFS 只存文件。RustFS 自带的目录功能是 Preview，官方支持矩阵里 Spark 只有手动验证，Flink 没有列出，所以不用它。
- **「Data Metrics」含义不明**：没找到同名的职位说明。最接近的是声明式数据集平台的岗位，这是推测。书里同时覆盖业务指标（第7部）和监控指标（第17・49・50章）。

## 下一步（按顺序）

1. 环境已定：只用这台机器，不用云。其余待定事项在 `design/07-未決事項.md`。
2. 章节数量已定。如果环境的结论影响了某些 Step，修改 `design/01` 和 `design/08`。改了部的名称，还要改 `tools/publish.py` 和 `tools/make_skeleton.py`。
3. ~~打通纵线~~ 已完成（2026-12-25），版本表不用改。
4. ~~生成 55 章骨架~~ 已完成（2026-12-25）。之后改 `design/01` 时，还没写正文的章要删掉旧骨架再运行 `python tools/make_skeleton.py`，因为它不覆盖已有文件。
5. ~~演习数据和 `labctl`~~ 已完成（2026-12-25）。
6. ~~第1〜28章、第30〜44章、第47章、第49章、第53〜54章~~ 已完成（2026-12-26）。接着写第29章、第45〜46章、第48章、第50〜52章、第55章。写法：先写原稿，命令后面放 `<!-- result … -->`，再运行 `tools/run_book.py <章>`，它从原稿里取命令执行、记录并回填结果。自作图用 `tools/figure.py`。

## 需要 tom 做的

- 回答待定事项。
- 在新机器上登录 GitHub 和 Claude Code。用 WSL2 的话，决定分给它多少内存。
- 决定什么时候公开仓库。公开前先处理 `design/07` 里写的招聘相关内容。

## 从之前的书学到、这里也用得上的经验

- **实机确认先于写作**：设计里的画面和名称常和实机不同。先确认，改 `design/01`，再写。
- **后面章节要用的画面**当场截图，环境变了就很难补。
- **注记**：撮影原图放 `raw/clean/chNN/`，框的位置写在 `tools/annotations/chNN.json`，用 `tools/annotate.py` 生成到 `images/`。不要手工改图。
- **PDF**：不提交本地组的 PDF。要更新时手动运行 Actions 的 book 工作流，选 commit=true。
- **Qiita 写作风格**（以后写介绍文章时用）：
  - 标题格式「【製品名】主題：副題」。
  - 开头写「初めに」，用 note info 写确认时的日期，再「先に結論」用表格。
  - 正文按编号的节写，结尾是「まとめ」和「参考」。
  - 用 engchina 个人账号发，不挂组织（除非 tom 另行指定）。
