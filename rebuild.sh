#!/bin/bash
# 任务看板 fork 维护脚本（2026-12-12 建）
# 用途：改完 lib/ 或 src/ 后跑一次，保证插件能解析依赖；然后重启 DSH。
set -e
D="$HOME/Documents/deepseek-harness/default-workspace/plugins/dsh-task-board"
P="$HOME/.dsh/profiles/desktop"
# link 安装的包装不了依赖，schemastery 必须从 profile 借；cordis/dsh-llm/dsh-tools 由宿主注入
mkdir -p "$D/node_modules/@deepseek-ai"
for dep in schemastery cosmokit; do
  [ -d "$P/node_modules/@deepseek-ai/$dep" ] && ln -sfn "$P/node_modules/@deepseek-ai/$dep" "$D/node_modules/@deepseek-ai/$dep"
done
echo "依赖软链就绪。重启 DSH 生效。"
