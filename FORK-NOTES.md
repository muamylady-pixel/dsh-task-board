# dsh-task-board · 本地分支说明（2026-12-12 起）

## 这是什么
上游包 `@linxin666/dsh-client-ui-task-board`（第三方个人作者，非官方）在 0.4.22 版本上的
本地分支，已改名为 `@local/dsh-task-board`，由我们维护，不再跟随插件市场升级。

- 上游来源：npm 上的 0.4.22 构建产物（2026-12-12 下载）
- 原始备份：`~/.dsh/profiles/desktop/.backups/fork-task-board-20261212/`
- 装法：desktop profile 用 `link:` 挂本目录（`dsh.profile.bundles` 内已就位）
- 原包已从 profile 依赖里卸载，插件市场里那个第三方包不再使用

## 为什么分叉
1. **主题变量缺口**：上游按 DSH 0.2.3 的 token 写，当前宿主（桌面端 0.2.2-rc.5）缺 5 个：
   `--dsw-alias-surface-raised`、`-border-secondary`、`-border-subtle`、`-separator-primary`、`-border-focus`。
   缺失时卡片/附件/表单区底色与分隔线直接失效，看起来"糊成一片"。
2. **布局挤**：上游只在容器宽 <=768px 才把工具栏折行、把看板改成单列滑动；
   我们窗口 1280（看板区约 1040）正好卡在"不折行又放不下"的缝里：工具栏互相贴死、
   标签筛选铺 5 行、5 列 220px 只能横向滚。
3. **隐私**：上游每次挂载会向 `https://dsh-market.com/api/telemetry/event` 打匿名心跳（含包名+版本）。
   本分支已断开。

## 已做的改动（都在 `lib/client.js`，即实际加载的构建产物里）
- 标签筛选：改成单行横向滚动，标题钉左，chip 不压缩
- 新增容器查询档 `<=1120px`：工具栏折两行、列保持横向滚动
- 列宽 220 → 236
- 5 个缺失变量加 fallback（0.2.3+ 上仍沿用系统定义）
- 遥测端点改为不可达地址

对应脚本：`scripts/local-patch.py`（幂等，可重放）。

## 以后怎么自己升级
1. 拉上游新版本 tarball，解包
2. 用它覆盖除 `package.json`、`scripts/`、`FORK-NOTES.md` 以外的内容：
   `lib/`、`src/`、`cordis.patch.yml`、`locale/`、`icon.svg`
3. 把 `package.json` 的 `name` 改回 `@local/dsh-task-board`、`version` 标 `上游版本-local.N`、
   `dsh.engines.dsh` 与 `peerDependencies['@deepseek-ai/dsh']` 按本机宿主放宽
4. `python3 scripts/local-patch.py --check` 看每一项是否还能命中；有 MISS 就先看产物里规则现状再补
5. `python3 scripts/local-patch.py` 应用
6. 重启 DSH 验证

## 注意
- 包内 `src/` 只是源码参考；上游没给 tsdown 配置，本机重建产物不可行（0.2.3 的 devDeps 也没装齐）。
  真正的改动入口是 `lib/client.js`。
- `lib/client.js.orig-0.4.22` 是未修补的原始产物，回滚时用它。

## 2026-12-12 追加：改名后「入口消失」的真实原因（重要，别重犯）

改名成 `@local/dsh-task-board` 之后，先生说界面上「任务看板」入口没了。根因不在包本身：

- profile 的加载顺序是：`dsh.profile.bundles` 展开 → **`cordis.patch.yml` 覆盖层** → `--patch`。
- 覆盖层 `/Users/ZengKyan/.dsh/profiles/desktop/cordis.patch.yml` 里 `- id: ui-task-board` 的 `name:` 还写着 `@linxin666/dsh-client-ui-task-board`（该文件 09:46 被 context-governor 保存配置时重写过，保留了旧值）。
- 覆盖层同 id 的条目**盖过** bundle 里的新名 → 系统按旧名找包 → 旧包已卸载 → 插件整体不挂载，入口消失。
- 修法：把覆盖层那一行的 `name` 改成 `@local/dsh-task-board`（改前备份 `cordis.patch.yml.bak-YYYYMMDD-HHMM-before-forkname`）。全文旧名只出现 1 次，`grep -c linxin666 cordis.patch.yml` 应为 0。

**结论**：以后 fork 任何插件改名，必改三处：插件 `package.json` name、profile `package.json` 的 deps+bundles、**profile `cordis.patch.yml` 覆盖层同名条目的 name**。漏掉第三处＝重启后插件消失。

另外：插件目录里不要手建残缺 `node_modules`（node 找到第一个 node_modules 就停止向上查找）；上游自带的 `node_modules/@deepseek-ai/cosmokit` 保留即可，依赖由宿主解析。

## 2026-12-12 追加：入口消失的真正根因（依赖查找）
- 现象：改名后条目在（plugin_manager 可见 include:ui-task-board，enabled=true）但 fiberPhase=null，界面无入口。
- 根因：包被 link 到 workspace 后，它的 import（@deepseek-ai/schemastery/cordis/dsh-llm/dsh-tools）从 workspace 目录向上找不到 node_modules（pnpm 不为 link 包装依赖）；实体包装在 profile 里才借得到。
- 修法：在插件目录建 node_modules/@deepseek-ai 软链（schemastery、cosmokit 从 profile 借；cordis 等由宿主注入）。改完跑 ./rebuild.sh。
- 试过但没用：pnpm pack 成 tgz 再装进 profile —— 被 minimumReleaseAge 策略拒绝，装不落地，还把 lock 写脏（已还原）。

## 2026-12-12 下午追加：pnpm 把 link: 转成实体复制（改仓库不生效的陷阱）
- 现象：仓库 lib/client.js 已是新版（含 `__TB_SHEETS` 样式自注入），重启后页面仍加载旧样式。
- 根因：**pnpm 在升级其他插件（pnpm add）时会把 `link:` 依赖转成实体复制**，安装目录 `~/.dsh/profiles/desktop/node_modules/@local/dsh-task-board/` 里存的是复制时的旧快照；之后改仓库 lib/ 不会自动同步，重启加载的一直是旧副本。
- 判定：`md5 -q lib/client.js` 与 `md5 -q ~/.dsh/profiles/desktop/node_modules/@local/dsh-task-board/lib/client.js` 不一致即中招。
- 修法：`cp -R lib/. <安装目录>/lib/` 同步（rebuild.sh 已内置这步）；每次改完必跑 `./rebuild.sh` 再重启。
- 若将来 pnpm 再次把实体改回软链（重装插件时可能），同步步骤无副作用，照跑即可。
- 任务看板 UI 修复由此结案：2026-12-12 11:36 先生重启后界面恢复正常。
