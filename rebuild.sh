#!/bin/bash
# 任务看板 fork 维护脚本（2026-12-12 建，2026-12-12 11:35 更新路径与同步步骤）
# 用途：改完 lib/ 或 src/ 后跑一次；换插件实体后必须重跑，否则页面加载的是旧副本。
set -e
# ⚠️ 2026-12-13 起本仓库包身份已改为 @kyan.31/dsh-task-board（0.5.1）。
# 本机部署仍是独立的 @local/dsh-task-board 快照，**不要再把这个目录的 lib/ 同步进本机 @local 安装目录**，否则 id 不匹配、入口消失。
D="$HOME/Documents/deepseek-harness/default-workspace/dsh-task-board"
P="$HOME/.dsh/profiles/desktop"
I="$P/node_modules/@local/dsh-task-board"

# 1) 依赖软链：schemastery 必须从 profile 借；cordis/dsh-llm/dsh-tools 由宿主注入
mkdir -p "$D/node_modules/@deepseek-ai"
for dep in schemastery cosmokit; do
  [ -d "$P/node_modules/@deepseek-ai/$dep" ] && ln -sfn "$P/node_modules/@deepseek-ai/$dep" "$D/node_modules/@deepseek-ai/$dep"
done
echo "依赖软链就绪。"

# 2) 同步到安装目录：pnpm 会把 link: 依赖复制成实体，
#    改仓库 lib/ 不会自动进安装目录，必须手动同步（否则页面加载旧副本 → 样式/改动不生效）
if [ -d "$I/lib" ]; then
  cp -R "$D/lib/." "$I/lib/"
  if [ -d "$I/locale" ] && [ -d "$D/locale" ]; then cp -R "$D/locale/." "$I/locale/"; fi
  echo "已同步 lib/ 与 locale/ 到 $I"
else
  echo "安装目录不在：$I（首次 npm 安装后才有）"
fi
echo "完成。重启 DSH 生效。"