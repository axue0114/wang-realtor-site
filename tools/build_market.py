#!/usr/bin/env python3
"""把 data/raw/ 的社區清單與 A7 成交明細整理成 data/market.js。
raw 格式（每行一社區）：信義編號|社區名稱|地址|屋齡|戶數|建物類型|單價(萬/坪或無)|期間
a7detail.txt：@編號|建商|樓層|公設比|車位|均價|期間，下面每行一筆成交：年月|樓層|總價萬|單價萬/坪|坪數|格局|車位
用法：python3 tools/build_market.py 2026-12-09  （參數為資料擷取日）"""
import json, re, sys, statistics as st, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
raw = root / 'data' / 'raw'
fetched = sys.argv[1] if len(sys.argv) > 1 else ''
FW = str.maketrans('０１２３４５６７８９、', '0123456789,')

AREAS = [
  ('a7',   '龜山 A7 重劃區', '龜山', r'樂善|樂學|文青|文學|牛角坡|長慶|文禾|文吉|文達|文化一路196'),
  ('a8',   '龜山 A8 長庚・華亞', '龜山', r'文化[二三五七]路|文化東路|文化一路|文興|復興|文昌|文二|文三|文七|興華|文東|文康|文德|自由街|華亞|公園路|忠義路'),
  ('lk9',  '林口 文化三路一段・文化北路（A9 林口站、三井一帶）', '林口', r'^新北市林口區文化三路一段|^新北市林口區文化北路|^文化三路一段'),
  ('lkc',  '林口 文化一、二路一段・公園路（新市鎮中段）', '林口', r'^新北市林口區(文化[一二]路一段|公園路|八德路|四維路)'),
  ('lkn',  '林口 文化二、三路二段・信義路（新市鎮北段）', '林口', r'^新北市林口區(文化[二三]路二段|信義路|仁愛路二段|中華一路)'),
  ('lkns', '林口 南勢', '林口', r'南勢|源泉'),
  ('lkly', '林口 麗園', '林口', r'麗園'),
  ('lkold','林口 舊市區（中山路、中正路一帶）', '林口', r'^新北市林口區(中山路|中正路|林口路|竹林路|佳林路|粉寮|文化一路二段|民生路|文林|中北|民享)'),
  ('lke',  '林口 東側（東湖、興林）', '林口', r'東湖|興林|東明|隆林|育林'),
  ('lko',  '林口 新市鎮其他路段', '林口', r'林口區'),
]
SKIP = r'萬壽|龍新|龍鳳|龍江|陸光|同心|南祥|中興路|頂興|建國東|山鶯|民生北路|長壽'
RECENT = ('近三個月', '近半年', '近一年')

def area_of(addr):
    a = addr.translate(FW)
    if '龜山區' in a and re.search(SKIP, a): return None
    for aid, _, dist, pat in AREAS:
        if dist == '龜山' and '龜山區' not in a: continue
        if dist == '林口' and '林口區' not in a and not a.startswith('文化三路'): continue
        if re.search(pat, a): return aid
    return None

def num(x):
    try: return float(re.sub(r'[^0-9.]', '', x))
    except ValueError: return None

details = {}
cur = None
for line in (raw / 'a7detail.txt').read_text().splitlines():
    if not line.strip(): continue
    p = line.split('|')
    if line.startswith('@'):
        cur = p[0][1:]
        details[cur] = {'b': p[1], 'fl': p[2], 'sh': p[3], 'pk': p[4], 'avg': num(p[5]), 'per': p[6], 'deals': []}
    else:
        details[cur]['deals'].append({'ym': p[0], 'fl': p[1], 'tp': num(p[2]), 'up': num(p[3]), 'pg': num(p[4]), 'lay': p[5], 'pk': p[6]})

comms, seen = [], set()
for f in sorted(raw.glob('*.txt')):
    if f.name == 'a7detail.txt': continue
    for line in f.read_text().splitlines():
        p = line.split('|')
        if len(p) < 8: continue
        sid, name, addr, age, units, typ, price, per = [x.strip() for x in p[:8]]
        if name in seen: continue
        ar = area_of(addr)
        if not ar: continue
        seen.add(name)
        c = {'id': sid, 'n': name, 'a': addr.translate(FW).replace(',', '、').replace('桃園市', '').replace('新北市', ''),
             'age': num(age.split(',')[0]), 'u': int(num(units) or 0), 't': typ.replace('別墅/', ''),
             'p': num(price) if price not in ('無', '') else None, 'per': per.replace('成交價', ''), 'z': ar}
        if sid in details: c['d'] = details[sid]
        comms.append(c)

def q(vals, k):
    vals = sorted(vals); i = (len(vals) - 1) * k; lo = int(i); hi = min(lo + 1, len(vals) - 1)
    return round(vals[lo] + (vals[hi] - vals[lo]) * (i - lo), 1)

areas = []
for aid, name, dist, _ in AREAS:
    cs = [c for c in comms if c['z'] == aid]
    ps = [c['p'] for c in cs if c['p'] and c['per'] in RECENT]
    new = [c['p'] for c in cs if c['p'] and c['per'] in RECENT and c['age'] is not None and c['age'] <= 10]
    areas.append({'id': aid, 'n': name, 'dist': dist, 'cnt': len(cs), 'np': len(ps),
                  'med': round(st.median(ps), 1) if ps else None,
                  'lo': q(ps, .25) if len(ps) >= 4 else None, 'hi': q(ps, .75) if len(ps) >= 4 else None,
                  'newmed': round(st.median(new), 1) if len(new) >= 3 else None, 'nn': len(new)})

deals = []
for c in comms:
    for d in c.get('d', {}).get('deals', []):
        deals.append(dict(d, n=c['n'], z=c['z']))
deals.sort(key=lambda d: tuple(int(x) for x in d['ym'].split('/')), reverse=True)

out = {'updated': fetched, 'areas': areas, 'comms': comms, 'deals': deals[:40]}
js = ('/* 自動產生，請勿手動修改：python3 tools/build_market.py <日期>\n'
      '   資料來源：信義房屋社區網（整理自內政部實價登錄）。單價為不含車位的萬/坪。 */\n'
      'window.MARKET=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
(root / 'data' / 'market.js').write_text(js)
print(len(comms), 'communities;', len(deals), 'deals')
for a in areas: print(a)
