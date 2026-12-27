"""Read-only input check. This does not verify any completed product."""
import csv, collections, pathlib, string, re
root = pathlib.Path(__file__).resolve().parent
def rows(name):
    with (root / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))
vs, edges, refs = map(rows,['ventures.csv','hub-purchases.csv','placements.csv'])
ids={c+str(i) for c in string.ascii_uppercase[:10] for i in range(15)}
assert len(vs)==150 and {v['id'] for v in vs}==ids
names={v['id']:v['name'] for v in vs}
names['hub']='hub work'
for key in ['domain lead','art direction','workflow','failure test','preview host']:
    assert len({v[key] for v in vs if v[key].strip()})==150,key
for v in vs:
    assert re.fullmatch(r'[a-z0-9]+\.com',v['domain lead'])
    assert (root/'briefs'/(v['id']+'.md')).is_file()
    assert v['domain state']=='unchecked'
assert len(edges)==len(refs)==313
def key(e):return (e['supplier id'],e['buyer id'],e['purchase'],e['relationship'])
assert len(set(map(key,edges)))==313 and set(map(key,edges))==set(map(key,refs))
assert collections.Counter(r['relationship'] for r in edges)=={'primary':150,'cross':163}
parents={}
for e in edges:
    s,b,u,t=key(e)
    assert names[s]==e['supplier'] and names[b]==e['buyer'] and s!=b
    if t=='primary':
        assert b not in parents
        parents[b]=s
    else: assert s[0]!=b[0]
for i in ids:
    j=int(i[1:])
    assert parents[i]==(i[0]+str((j-1)//2) if j else 'hub')
for r in refs:
    assert r['publication']=='off' and r['placement'] and r['instruction']
    for i in key(r)[:2]:
        if i!='hub':assert r['edge id'] in (root/'briefs'/(i+'.md')).read_text()
print('verified 150 venture briefs, 150 primary purchases, 163 cross-industry purchases')
print(dict(collections.Counter(r['channel'] for r in refs)))
