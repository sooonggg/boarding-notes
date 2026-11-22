"""檢查內容來源鏈與發布檔案；不假裝驗證網路規則的新舊或瀏覽器畫面。"""
import json
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
from datetime import datetime,timezone,timedelta
P=Path(__file__).parent
(P/'checks.json').write_text('{"status":"running","passed":false}',encoding='utf-8')
r=lambda n:json.loads((P/n).read_text(encoding='utf-8'))
s,w,l=r('raw.json'),r('wiki.json'),r('lesson.json'); findings=[]
def ck(name,result):
 findings.append({'check':name,'passed':bool(result)})
 if not result: raise AssertionError(name)
S={x['id']:x for x in s}; C={c['id']:c for x in w for c in x['claims']}; W={x['id'] for x in w}
ck('至少五篇不同官方來源',len({x['url'] for x in s})>=5)
ck('所有來源有適用範圍、查核日、定位與摘要',all(all(x.get(k) for k in ['scope','checked','section','notes','limit']) for x in s))
ck('來源 ID 與事實 ID 唯一',len(S)==len(s) and len(C)==sum(len(x['claims']) for x in w))
ck('每個 Wiki 事實都有存在的來源',all(c['sources'] and set(c['sources'])<=set(S) for c in C.values()))
ck('Wiki 相關條目均存在',all(set(x['related'])<=W for x in w))
ck('簡報 8 至 15 頁且每頁由 Wiki 事實構成',8<=len(l)<=15 and all(x['claims'] and set(x['claims'])<=set(C) for x in l))
used={sid for x in l for cid in x['claims'] for sid in C[cid]['sources']}
ck('所有 ingest 來源均進入簡報證據鏈',used==set(S))
ck('華航與大韓限制各有獨立來源',C['ci-power']['sources']==['S06'] and C['ke-power']['sources']==['S07'])
ck('長榮大容量結論保留不判定限制','不替' in C['capacity']['text'])
ck('報到截止使用完成語意','完成報到' in C['time']['text'] and '到機場時間' in C['time']['title'])
class Doc(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.links=[];self.h1=0;self.lang=None
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='html':self.lang=a.get('lang')
  if tag=='h1':self.h1+=1
  for key in ['href','src']:
   if key in a:self.links.append(a[key])
docs={}
for f in P.glob('*.html'):
 d=Doc();d.feed(f.read_text());docs[f.name]=d
 ck(f'{f.name} 有單一 H1、正確語言、無重複 ID',d.h1==1 and d.lang=='zh-Hant' and len(d.ids)==len(set(d.ids)))
count=0
for name,d in docs.items():
 for href in d.links:
  u=urlparse(href)
  if u.scheme or u.netloc:continue
  target=unquote(u.path) or name
  ck(f'內部連結 {name} → {href}',(P/target).exists())
  if u.fragment and target in docs:ck(f'錨點存在 {target}#{u.fragment}',u.fragment in docs[target].ids)
  count+=1
report={'checked_at':datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),'sources':len(s),'wiki_topics':len(w),'slides':len(l),'html_pages':len(docs),'local_references':count,'passed':all(x['passed'] for x in findings),'checks':findings,'limits':'這是資料結構、引用與內部連結檢查；規則內容由官方來源審閱，畫面互動另記 browser-check.json。'}
(P/'checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='checks'},ensure_ascii=False))
