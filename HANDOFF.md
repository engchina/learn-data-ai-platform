# 交接（2026-12-25）

这个仓库是在 learn-oracle-graph 的会话里建的。在这里开新会话时，先读这份交接，再读 `CLAUDE.md`（作业规则）、`design/README.md`（设计）和 `design/07-未決事項.md`（待定事项）。新会话看不到之前的对话，需要的内容都写在这里了。

## 目标

tom 给了一份招聘信息（7 个数据与 AI 平台岗位），要写一本日文新书：

- 覆盖招聘的**所有**要求。
- step by step 的动手教材，边做边学。
- 写作和截图的要求与 learn-oracle-graph 相同。

招聘图片、岗位与职位说明的来源在 `raw/requirements/`（只在本机，不进 Git）。要求已用自己的话整理进 `design/08-募集要件対応表.md`。

## 现在的状态

- 本地 `E:\workspace\learn-data-ai-platform`，分支 main，只有本地提交。**没有建 GitHub 仓库。**
- 已有：规则（`CLAUDE.md`）、设计（`design/00〜08`）、工具（`tools/`）、版式（`book/print.css`）、CI（`.github/workflows/book.yml`，还没在 GitHub 上跑过）。
- 还没有：章节骨架（`course/`）、数据（`data/`）、图、示例代码。**没有在实机上搭过任何组件。**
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

除此之外（书名、题材「しおさいマーケット」、只用本机、版本组合等）都是 Claude 的方案，tom 还没有确认。

## 调研得到的结论

- **海报之外的要求**：职位说明比海报详细。最容易漏的是「用 AI 编程代理做生产级软件」，7 个岗位里至少 5 个写明了，所以放进第4章并贯穿全书。
- **版本不能都用最新**：Iceberg 1.12.0 没有 Spark 4.2 以上的 jar，Paimon 2.1.1 没有 Flink 2.3 以上的 jar。因此定为 Spark 4.1.4、Flink 2.2.2。依据在 `design/03`。
- **Polaris 的作用**：Iceberg 表的目录服务，管理有哪些表、当前版本是哪个、谁能读写。RustFS 只存文件。RustFS 自带的目录功能是 Preview，官方支持矩阵里 Spark 只有手动验证，Flink 没有列出，所以不用它。
- **「Data Metrics」含义不明**：没找到同名的职位说明。最接近的是声明式数据集平台的岗位，这是推测。书里同时覆盖业务指标（第7部）和监控指标（第17・49・50章）。

## 下一步（按顺序）

1. 请 tom 确认 `design/07-未決事項.md` 的「著者に決めてもらうこと」，至少先定 1〜2（环境、WSL2 内存）。tom 说过这两项另定。
2. 章节数量已定。如果环境的结论影响了某些 Step，修改 `design/01` 和 `design/08`。改了部的名称，还要改 `tools/publish.py` 和 `tools/make_skeleton.py`。
3. 在实机上打通 `design/03` 第 4 节第 2 项的一条纵线：Kafka → Flink → Iceberg（Polaris + RustFS）→ Spark。**通过之前不要写第3部以后的正文**，不通就先改版本表。
4. 运行 `python tools/make_skeleton.py` 生成骨架。已有的章节不会被覆盖。
5. 定数据细节，写 `data/generate.py` 和 `answers.json`。
6. 从第1章开始在实机上操作、截图、写正文。

## 需要 tom 做的

- 回答待定事项。
- 决定是否增加 WSL2 的内存（PC 有 63GB，WSL2 现在是 31GB，其他容器占了一部分）。
- 建 GitHub 仓库的时机，以及是否公开。

## 从之前的书学到、这里也用得上的经验

- **实机确认先于写作**：设计里的画面和名称常和实机不同。先确认，改 `design/01`，再写。
- **后面章节要用的画面**当场截图，环境变了就很难补。
- **注记**：撮影原图放 `raw/clean/chNN/`，框的位置写在 `tools/annotations/chNN.json`，用 `tools/annotate.py` 生成到 `images/`。不要手工改图。
- **PDF**：本地没有 Noto CJK，不提交本地组的 PDF。要更新时手动运行 Actions 的 book 工作流，选 commit=true。
- **Qiita 写作风格**（以后写介绍文章时用）：
  - 标题格式「【製品名】主題：副題」。
  - 开头写「初めに」，用 note info 写确认时的日期，再「先に結論」用表格。
  - 正文按编号的节写，结尾是「まとめ」和「参考」。
  - 用 engchina 个人账号发，不挂组织（除非 tom 另行指定）。
