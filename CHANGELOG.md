# Changelog

## 0.5.1 — 2026-12-13

修复 0.5.0 对第三方不可安装的问题。

- **包身份统一**：`cordis.patch.yml` 的 `name`、客户端模块 id、宿主单次挂载 id、设置卡片 `bundle` 名，全部由 `@local/dsh-task-board` 改为发布包名 `@kyan.31/dsh-task-board`。
  - 0.5.0 的 patch 指向 `@local/dsh-task-board`，而 npm 包名是 `@kyan.31/dsh-task-board`；第三方 `dsh plugin add` 后按 `@local` 找包必然落空，插件不会挂载、界面无入口。
- 本机现有部署（`@local/dsh-task-board`）不受影响：本机走独立 tgz 快照，不再同步本仓库产物。

## 0.5.0 — 2026-12-12

首次以 `dsh-task-board` 发布（fork 自 `@linxin666/dsh-client-ui-task-board@0.4.22`）。

- 修复桌面端裸样式：客户端启动自注入四份 CSS（`board` / `board-settings` / `task-markdown` / `settings-card`），不再依赖宿主 `meta().stylesheets` 注入。
- 移除客户端与宿主侧的启动上报（原版加载时向作者服务器发送使用信息）。
- 包名改为 `dsh-task-board`，保留插件条目 id `@local/dsh-task-board`（本机部署兼容）。
- 新增 `rebuild.sh`（重打样式补丁 + 语法校验）与 `NOTICE`（上游归属说明）。
- 升级门槛：DSH `>=0.2.2-rc.5`。

### 上游经历的重要版本（来自 0.4.22）

- 宿主权威看板、真实会话执行、Host cron 调度、闲时休眠保护、多工作区过滤、Markdown 详情、键盘快捷键、子任务与标签。