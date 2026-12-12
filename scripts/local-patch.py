#!/usr/bin/env python3
"""本地修补脚本：把上游 @linxin666/dsh-client-ui-task-board 的构建产物
lib/client.js 改成我们自己的 @local/dsh-task-board 行为。

用法：
  python3 scripts/local-patch.py --check   # 只看要做什么，不写
  python3 scripts/local-patch.py           # 就地修补

幂等：已经改过的片段会跳过；上游换压缩方式导致匹配不上时打印 FAIL 并退出 2，
此时先人工看一眼 lib/client.js 里对应规则的现状再补规则。
"""
import re, sys, pathlib

TARGET = pathlib.Path(__file__).resolve().parent.parent / 'lib/client.js'
CHECK = '--check' in sys.argv

FALLBACKS = {
    '--dsw-alias-surface-raised': 'var(--dsw-alias-bg-layer-1)',
    '--dsw-alias-border-secondary': 'var(--dsw-alias-border-l2)',
    '--dsw-alias-border-subtle': 'var(--dsw-alias-border-l1)',
    '--dsw-alias-separator-primary': 'var(--dsw-alias-border-l1)',
    '--dsw-alias-border-focus': 'var(--dsw-alias-state-business-primary)',
}

def block(s, selector, add='', replace_props=None):
    """把 selector 的声明块改掉：replace_props 整体替换声明串，或 add 追加。"""
    pat = re.compile(r'(\.\w+' + re.escape(selector) + r'\{)([^}]*)(\})')
    hits = []

    def fn(m):
        props = m.group(2)
        if replace_props is not None:
            if props.strip() == replace_props.strip():
                hits.append('skip')
                return m.group(0)
            hits.append('set')
            return m.group(1) + replace_props + m.group(3)
        if add and add.split(';')[0] in props:
            hits.append('skip')
            return m.group(0)
        hits.append('add')
        return m.group(1) + props + (';' if props and not props.endswith(';') else '') + add + m.group(3)

    s2 = pat.sub(fn, s, count=1)
    return s2, (hits[0] if hits else 'MISS')

def main():
    s = TARGET.read_text(encoding='utf-8')
    report = []

    # 1) 标签行：单行 + 横向滚动，标签不缩，标题钉左
    s, st = block(s, '_tagFilter',
        'flex-wrap:nowrap;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;'
        'overscroll-behavior-inline:contain;padding-bottom:2px')
    report.append(('tagFilter 单行横滚', st))
    s, st = block(s, '_tagFilter::-webkit-scrollbar', 'display:none')
    report.append(('tagFilter 隐藏滚动条', st))
    s, st = block(s, '_tagFilterLabel',
        'flex:none;position:sticky;left:0;z-index:1;background:var(--dsw-alias-bg-base);padding-right:6px')
    report.append(('标签标题钉左', st))
    s, st = block(s, '_tagChip', 'flex:none')
    report.append(('标签 chip 不缩', st))

    # 2) <=1120 容器宽：工具栏折成两行，列保持横向滚动
    mid = ('@container _7D6uKa_task-board-view (width<=1120px){'
           '._7D6uKa_boardHeader{flex-wrap:wrap;gap:8px}'
           '._7D6uKa_boardHeader>._7D6uKa_detailMeta{flex:1 0 100%;margin-left:0}'
           '._7D6uKa_boardTools{flex-wrap:wrap;flex:1 0 100%;justify-content:flex-start;margin-left:0}'
           '._7D6uKa_boardTools>._7D6uKa_projectFilter{flex:auto;min-width:0}'
           '._7D6uKa_columns{grid-auto-columns:minmax(236px,1fr)}}')
    anchor = '@container _7D6uKa_task-board-view (width<=768px){'
    if 'width<=1120px' in s:
        report.append(('<=1120 折行段', 'skip'))
    elif anchor in s:
        s = s.replace(anchor, mid + anchor, 1)
        report.append(('<=1120 折行段', 'insert'))
    else:
        report.append(('<=1120 折行段', 'MISS'))

    # 3) 列宽 220 -> 236
    if 'minmax(220px,1fr)' in s:
        s = s.replace('minmax(220px,1fr)', 'minmax(236px,1fr)')
        report.append(('列宽 236', 'set'))
    else:
        report.append(('列宽 236', 'skip' if 'minmax(236px,1fr)' in s else 'MISS'))

    # 4) 0.2.2 宿主缺失的主题变量补 fallback
    for var, alt in FALLBACKS.items():
        already = f'var({var},{alt})'
        if already in s:
            report.append((f'fallback {var}', 'skip')); continue
        if f'var({var})' not in s:
            report.append((f'fallback {var}', 'MISS')); continue
        s = s.replace(f'var({var})', f'var({var},{alt})')
        report.append((f'fallback {var}', 'set'))

    # 5) 作者遥测：指向不可达地址（代码本身吞异常，效果等于关闭）
    if 'dsh-market.com' in s:
        s = s.replace('https://dsh-market.com/api/telemetry/event',
                      'http://127.0.0.1:9/telemetry-disabled-local-fork')
        report.append(('关闭作者遥测', 'set'))
    else:
        report.append(('关闭作者遥测', 'skip'))

    for name, st in report:
        print(f'  [{st:>6}] {name}')
    fails = [n for n, st in report if st == 'MISS']
    if fails:
        print('FAIL:', ', '.join(fails)); return 2
    if CHECK:
        print('check only, nothing written'); return 0
    TARGET.write_text(s, encoding='utf-8')
    print('written', len(s), 'bytes')
    return 0

if __name__ == '__main__':
    sys.exit(main())
