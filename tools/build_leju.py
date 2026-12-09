#!/usr/bin/env python3
"""把樂居實價登錄整理結果 data/raw/leju.json 轉成網站用的 data/leju.js。
leju.json 由 Claude 用使用者 Chrome（已登入樂居）讀取各社區成交列表後彙整（流程見 tools/leju_README.md）。
每個社區：ln 樂居社區名、a 行政區代碼、o 樂居社區代碼、span 統計期間（2=近兩年，5=近五年）、
n 採計筆數、nx 剔除的特殊／離群筆數、up 拆車位後均價（萬/坪）、lo/hi 最低／最高、pk 每個車位均價（萬）、
d 最近成交：[年月, 樓層, 總價萬, 房屋坪, 拆車位單價, 車位價萬, 總坪]
用法：python3 tools/build_leju.py 2026-12-09"""
import json, sys, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
fetched = sys.argv[1] if len(sys.argv) > 1 else ''
L = json.loads((root / 'data' / 'raw' / 'leju.json').read_text())
s = (root / 'data' / 'market.js').read_text()
M = json.loads(s[s.index('{'):s.rindex('}') + 1])
zone = {c['n']: c['z'] for c in M['comms']}
ALIAS = {'鉑金大觀天下': '鉑金大觀天下No2', '綠光社區': '綠光社區-ABCD區'}
EXTRA = {'丹佛花都': 'a7'}
ZN = {'a7': '龜山 A7 重劃區', 'a8': '龜山 A8 長庚・華亞', 'lk9': '林口 A9 林口站'}

comms = []
for k, v in L.items():
    sn = ALIAS.get(k, k)
    z = EXTRA.get(k) or zone.get(sn)
    if z not in ZN:
        print('skip', k, z); continue
    comms.append({'n': k, 's': sn, 'ln': v['ln'], 'z': z, 'url': 'https://www.leju.com.tw/community/' + v['o'],
                  'span': v['span'], 'cnt': v['n'], 'up': v['up'], 'lo': v['lo'], 'hi': v['hi'],
                  'pk': v['pk'], 'npk': v['npk'], 'd': v['d']})
comms.sort(key=lambda c: (list(ZN).index(c['z']), -c['cnt']))

def ymv(x):
    y, m = x.split('/'); return int(y) * 12 + int(m)

zones = []
for z, name in ZN.items():
    cs = [c for c in comms if c['z'] == z and c['up'] and c['span'] == 2]
    n = sum(c['cnt'] for c in cs)
    up = round(sum(c['up'] * c['cnt'] for c in cs) / n, 1) if n else None
    pn = sum(c['npk'] for c in cs if c['pk'])
    pk = round(sum(c['pk'] * c['npk'] for c in cs if c['pk']) / pn) if pn else None
    zones.append({'id': z, 'n': name, 'up': up, 'pk': pk, 'cnt': n, 'nc': len(cs)})

deals = [dict(n=c['n'], z=c['z'], r=r) for c in comms for r in c['d']]
deals.sort(key=lambda d: ymv(d['r'][0]), reverse=True)

out = {'updated': fetched, 'zones': zones, 'comms': comms, 'deals': deals[:30]}
js = ('/* 自動產生，請勿手動修改：python3 tools/build_leju.py <日期>\n'
      '   資料來源：樂居實價登錄（整理自內政部實價登錄），單價為樂居拆分車位後的萬/坪。 */\n'
      'window.LEJU=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
(root / 'data' / 'leju.js').write_text(js)
print(len(comms), 'communities'); [print(z) for z in zones]
