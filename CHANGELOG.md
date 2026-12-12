# Changelog

## 0.5.0 — 2026-12-12

首次以 `dsh-task-board` 发布（fork 自 `@linxin666/dsh-client-ui-task-board@0.4.22`）。

- 修复桌面端裸样式：客户端启动自注入四份 CSS（`board` / `board-settings` / `task-markdown` / `settings-card`），不再依赖宿主 `meta().stylesheets` 注入。
- 移除客户端与宿主侧的启动上报（原版加载时向作者服务器发送使用信息）。
- 包名改为 `dsh-task-board`，保留插件条目 id `@local/dsh-task-board`（本机部署兼容）。
- 新增 `rebuild.sh`（重打样式补丁 + 语法校验）与 `NOTICE`（上游归属说明）。
- 升级门槛：DSH `>=0.2.2-rc.5`。

### 上游经历的重要版本（来自 0.4.22）

- 宿主权威看板、真实会话执行、Host cron 调度、闲时休眠保护、多工作区过滤、Markdown 详情、键盘快捷键、子任务与标签。