# 任务看板 · dsh-task-board（中文）

[English](README.md) | 中文

DSH（DeepSeek Harness）Web 界面的任务看板插件：**待规划 / 待办 / 在跑 / 已完成 / 失败** 五列卡片，每张卡交给一个真会话执行，支持 cron 定时规则与跨平台闲时休眠保护。

本仓库是 [@linxin666/dsh-client-ui-task-board](https://github.com/zhu1090093659/dsh-web) 0.4.22 的**桌面端修复分支**，由 muamylady-pixel (Mo Bai) 维护。

## 本分支改了什么

1. **桌面端样式修复（核心）**：上游把样式表交给宿主 `meta().stylesheets` 注入；桌面端加载器不注入它，界面变成裸样式（工具栏挤成两行、标签平铺五六行、列被压窄）。本版改为客户端启动时**自己插入 `<style>`**，桌面端恢复正常。
2. **移除启动上报**：上游客户端加载时会向作者服务器发送使用信息。本版已整段删除，客户端与宿主侧均无对外请求。
3. **包身份**：包名、插件条目 `name`、客户端模块 id、宿主单次挂载 id 统一为 `@kyan.31/dsh-task-board`（0.5.1 起）。0.5.0 的 `@local` 名会让第三方装不上。

## 安装

- 插件市场搜索 `@kyan.31/dsh-task-board`，或在 DSH 插件页粘贴本仓库地址。
- 要求 DSH `>=0.2.2-rc.5`（桌面端）。
- 若从上游包切换：先卸上游 `@linxin666/dsh-client-ui-task-board`，再装本包（两者不能共存，条目 id 冲突）。

## 功能

- 卡片列：待规划 / 待办 / 在跑 / 已完成 / 失败，拖动改列，支持批量操作。
- 执行：卡片可交给真会话跑（`task_board_run`），跑完回写结论；失败可重跑。
- 定时：cron 规则（5 段）与一次性延时任务，到点自动开跑。
- 详情：Markdown 渲染、子任务、标签、备注。
- 工作区：按工作区过滤卡片；宿主时区显示。
- 闲时保护：可选跨平台（macOS/Windows/Linux）休眠阻止，跑任务时不让机器睡。

## 构建（改样式后）

```bash
pnpm install
pnpm build
```

本机维护者可直接跑 `bash rebuild.sh`：把源码改动打进已发布的 `lib/client.js` 并做 `new Function` 语法校验（PARSE OK）。

## 许可与归属

- 上游作者：linxin666（Apache-2.0，原包 `@linxin666/dsh-client-ui-task-board`）。
- 本 fork 维护：muamylady-pixel (Mo Bai)。
- 许可：Apache License 2.0；上游版权声明与改动说明见 `LICENSE` 与 `NOTICE`。