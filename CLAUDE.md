# 这个仓库的工作规则

日文的「数据与 AI 平台工程」动手教材（B5 PDF 版）。设计在 `design/`，开工前先读 `HANDOFF.md` 和 `design/README.md`。写作和截图规则是从 learn-oracle-graph 继承来的，作者 tom 在那里说过的要求同样适用于这里。

## 沟通

- 对 tom 用中文汇报。书的正文、设计文档用日文写。
- 只有 tom 能做的操作（登录、密码、MFA、批准、付费的决定）留给 tom，先把其他能做的 review、完善做完。
- 一件事做完、检查过没有问题，就可以合并到 main，不必逐条再问；tom 明确说要先问的除外。

## 写法

- step by step 的动手教材：读者照着每一步操作，就能得到和书上一样的结果。
- 按事实客观写。只写在实机上确认过的结果；没试过的，写明没试过。
- 名称沿用设计文档里第一次定下的名字（`design/02-シナリオとデータ.md`），不要中途改名。
- 设置权限、授予角色、共享对象这类步骤不能漏写（读者照做时缺了就走不通）。
- 后面的章节或文档要用到的画面，当场就截图。
- 不写章末练习（课题和解答）。
- 改动章节或 Step 时，同时更新 `design/08-募集要件対応表.md`，不能让任何一条要求失去对应的章节。
- 写到某个软件的命令、配置、默认值之前，先查它当前版本的官方文档，再在实机上确认。

## 机密和截图

- 正文、设计文档、提交信息、Qiita 等公开的文字里，不写 IP 地址、OCID、主机名、密码、API 密钥、Token。`tools/check.py` 会在 CI 里检查。
- 容器和 Pod 的 IP 也不写进正文，用 `<POD_IP>` 这样的占位符。
- 截图里要打码：真实的用户名和邮箱、主机名、密钥、Token、本机路径里的用户名。
- 招聘公司的名字、招聘图片和职位说明原文不写进仓库里公开的文件。它们只放在 `raw/requirements/`（Git 管理外）。
- 职位说明是别人的著作，只用自己的话概括要求，不照抄。

## 环境

- 在 tom 的 PC 上跑：WSL2 的 Ubuntu-22.04 里的 Docker 和 kind。版本以 `design/03-環境と前提.md` 的表为准，不擅自升级。
- 对象存储用 RustFS（tom 指定，不用 MinIO）。
- WSL 里还有 tom 的其他容器（`oracle-*`、`tei-*` 等）。不要停止、删除或改动它们；不运行 `docker system prune` 这类会波及它们的命令。
- 本书建的集群、容器、卷一律以 `shiosai-` 开头。书里的故障实验（停 Broker、断网等）只对这些做。
- 没有 tom 明确同意，不删除任何环境资源（整个集群、数据卷、镜像）。
- 改动 `.wslconfig`、驱动、系统设置之前先问 tom。
- 向上游开源项目提 issue、PR 或评论之前先问 tom。
- 只为截图打开的表单，截完就取消，不保存。
- 浏览器用 Windows 上的 Chrome，不用 Claude 内置的浏览器。截图用专用的 Chrome（CDP 端口 9333）+ `tools/shoot.py`，不用 Claude in Chrome 的截图（会缩小，还会带上调试提示条）。端口 9333 和 learn-oracle-graph 等书共用，同一时间只能有一个会话截图。

## 构建

- 本地没有 Noto CJK 字体，不提交本地组的 PDF。要更新 `book/` 的 PDF 时，手动运行 Actions 的 book 工作流，并选 commit=true。
- 部的名称和目录要在三处保持一致：`design/01-章立て.md`、`tools/publish.py` 的 `PARTS`/`PART_NOTES`、`tools/make_skeleton.py` 的 `PART_DIRS`。
