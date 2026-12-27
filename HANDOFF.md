# 交接（2026-12-26）

这个仓库是在 learn-oracle-graph 的会话里建的。在这里开新会话时，先读这份交接，再读 `CLAUDE.md`（作业规则）、`design/README.md`（设计）和 `design/07-未決事項.md`（待定事项）。新会话看不到之前的对话，需要的内容都写在这里了。

## 目标

tom 给了一份招聘信息（7 个数据与 AI 平台岗位），写了一本日文新书：

- 覆盖招聘的**所有**要求。
- step by step 的动手教材，边做边学。
- 写作和截图的要求与 learn-oracle-graph 相同。

招聘图片、岗位与职位说明的来源在 `raw/requirements/`（不进 Git，用 zip 单独传递，见下面的「换机器」）。要求已用自己的话整理进 `design/08-募集要件対応表.md`。

## 现在的状态（2026-12-26）

- GitHub：`engchina/learn-data-ai-platform`（**私有**，写作用），分支 main。读者用的公开仓库是 `engchina/learn-data-ai-platform-ja`，没有历史，只放读者要用的文件。
- **全 55 章的正文、图、实机记录都已写好并合并。** 图在 `images/chNN/`，每章的动手文件在 `labs/chNN/` 和按部件分的目录（`labs/kafka/`、`labs/flink/` 等），记录在 `verification/`（每章都有「試していないこと」，写着没试过的事）。
- 各章都由另一个会话从头校阅过一遍，指出的问题已改。
- 开发机的配置在 `design/03` 第 2 节。GPU 只有 8GB。第45・46章在这块 GPU 上实测过，第46章用的是 Qwen3-0.6B。12-25 用 1.7B 测试时 WSL 整个停掉，原因是放 `ext4.vhdx` 的 E 盘写满（Windows 的 VHDMP 日志，0xC000007F），不是显卡。1.7B 没有重测。
- **看剩余空间要看 E 盘**（`df -h /mnt/e`），WSL 里 `df -h /` 显示的是虚拟磁盘的上限，不可信。WSL 里删文件后 `ext4.vhdx` 也不会自动变小。
- inotify 上限保持 128（tom 决定）。所以 `shiosai-a`、`shiosai-c`、`shiosai-probe` 同一时间只能开一个。`shiosai-a` 重启后如果 `kube-proxy` 起不来，用 `labs/revive.sh`。

### 这台机器上留着的东西（没有 tom 同意不要删）

| 名字 | 是什么 |
|---|---|
| kind 集群 `shiosai-a` | 书里主要用的集群 |
| kind 集群 `shiosai-c`（已停） | 第55章从零搭出来的集群 |
| kind 集群 `shiosai-probe`（已停） | 开工前打通纵线用的 |
| `shiosai-nn1` 等容器和 `shiosai-hdfs-*` 卷（已停） | 第2部的 Hadoop。重启 DataNode 后要连同 NodeManager 一起重启 |
| 卷 `shiosai-ch46-models` | 第46章的模型。`fp16`、`int8`、`4b-awq` 三个目录（约 8GB）是改用 0.6B 之前的，书里已不用 |
| `~/shiosai-ml`、`~/shiosai-src`、`~/shiosai-tools*` | 第42章以后的特征和模型、第35・36章的 Airflow 源码、第4章的练习目录 |

- `~/.bashrc` 和 `~/.profile` 的 `UV_PYTHON` 指向不存在的 `/usr/bin/python3.12`，所以 uv 命令要加 `--python 3.12`（没有改 tom 的个人配置）。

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
| GPU 测试 | 用 0.几B 的小模型试（2026-12-26） |
| 环境 | 只用这台机器，不用云，按机器现有配置进行；做不了的内容用文字说明，并写明没有试过 |

| 开发语言 | 基础设施用 Java，Airflow、机器学习和工具用 Python（2026-12-26 认可） |
| 公开 | 完成后公开，不带历史，用另一个仓库（2026-12-26） |
| 第36章的补丁 | 提交给 Airflow（2026-12-26） |
| 不用的集群和旧模型 | 暂时不删（2026-12-26） |

除此之外（版本组合等）都是 Claude 的方案，tom 还没有确认。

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

## 以后改书时

1. 改原稿里的命令后，运行 `tools/run_book.py <章> --only <步骤>`。它从原稿取命令执行、记录并回填结果。自作图用 `tools/figures/chNN.py`。
2. 改完运行 `python tools/check.py`。改了 Step，同时更新 `design/01` 和 `design/08`。
3. 更新 PDF：手动运行 Actions 的 book 工作流，选 commit=true。它跑完之前不要再推送 main，否则 PDF 提交不上去。
4. 更新公开仓库：把 `learn-data-ai-platform-ja` 克隆到别处，运行 `tools/export_public.py <克隆的目录>`，看过差分再提交、推送。不要把本仓库的分支推过去。

## 需要 tom 做的

- 第36章的 PR（apache/airflow 79916，源码在 `~/shiosai-src/airflow-pr`）已由 tom 看过，2026-12-27 转为正式审阅，等维护者回复。收到提问时，由会话起草回答，tom 看过再发。有了结果后，更新第36章的「実際に送ったとき」。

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
  - 介绍教材的文章（「learn-…を公開しました」系列）用另一种结构：封面图、はじめに、〜とは、どんな教材か、構成（部的表）、特徴、はじめかた、note warn／info、リポジトリ。
  - 本书的介绍文章已在 2026-12-27 发布：https://qiita.com/engchina/items/3bfe71a10b633445a5bb 。书的页数、图的张数或第36章 PR 的结果变了，文章也要改。
