# DSH Task Board · 任务看板

> Host-authoritative kanban task board for DeepSeek Harness (Web GUI): real session execution, cron scheduling, and optional idle-sleep protection. Desktop-ready fork with self-injected styles and no telemetry.

DSH 任务看板：把工作拆成「待规划 / 待办 / 在跑 / 已完成 / 失败」卡片，交给真会话执行，支持定时规则、跨平台闲时休眠保护。本仓库是 [@linxin666/dsh-client-ui-task-board](https://github.com/zhu1090093659/dsh-web) 0.4.22 的**桌面端修复分支**。

## 与上游的差异（0.5.0）

1. **桌面端样式修复**：上游把客户端样式交给宿主 `meta().stylesheets` 注入；桌面端加载器不注入它，导致界面裸样式（工具栏挤压、标签平铺、列宽异常）。本版改为客户端启动时**自注入** `<style>`，桌面端显示正常。
2. **移除启动上报**：上游客户端加载时会向作者服务器发送使用信息；本版已整段移除，客户端与宿主侧均无对外请求。
3. **包身份**：包名、插件条目 `name`、客户端模块 id、宿主单次挂载 id 统一为 `@kyan.31/dsh-task-board`（0.5.1 起；0.5.0 的 `@local` 名会让第三方装不上）。

## 安装

插件市场搜 `@kyan.31/dsh-task-board` 安装，或在 DSH 插件页粘贴本仓库地址。要求 DSH `>=0.2.2-rc.5`（桌面端）。

> 刚发布的 24 小时内，`dsh plugin add <包名>` 会静默落回上一版（pnpm 策略）；要装最新版请写明确版本：`dsh plugin add @kyan.31/dsh-task-board@0.5.1`。0.5.0 只装了旧名、第三方装不上，请用 0.5.1 及以上。

## 构建

```bash
pnpm install
pnpm build
```

`rebuild.sh` 是维护者在本机对已发布 `lib/client.js` 重打补丁的快捷脚本（改样式后一键重建 + 语法校验）。

## 致谢与许可

- 上游作者：linxin666（`@linxin666/dsh-client-ui-task-board`，Apache-2.0）。
- 本 fork 维护：muamylady-pixel (Mo Bai)。
- 许可：Apache License 2.0，保留上游版权声明与变更说明，详见 `LICENSE` 与 `NOTICE`。

## English

DSH Task Board renders a kanban board (backlog / todo / running / done / failed) with real session execution, cron scheduling and idle-sleep protection for the DeepSeek Harness Web GUI.

Fork notes vs upstream `@linxin666/dsh-client-ui-task-board@0.4.22`:
- Client styles are self-injected on startup (desktop loaders do not apply `meta().stylesheets`, which broke the UI upstream).
- Startup usage reporting to the author's server has been removed — no outbound requests.
- Package name, plugin entry `name`, client module id and host single-mount id are all `@kyan.31/dsh-task-board` (since 0.5.1; 0.5.0 shipped `@local` and was not installable by third parties).

Licensed under Apache-2.0; upstream attribution retained in `NOTICE`.