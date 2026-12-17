"""從已整理的 LLM Wiki 產生網站；只使用 Python 標準函式庫。"""
import json
from pathlib import Path
from html import escape as e
from datetime import datetime,timezone,timedelta
P=Path(__file__).parent
read=lambda n:json.loads((P/n).read_text(encoding='utf-8'))
sources=read('raw.json'); wiki=read('wiki.json'); lesson=read('lesson.json'); workflow=read('workflow.json')
S={s['id']:s for s in sources}; W={w['id']:w for w in wiki}; C={c['id']:(w,c) for w in wiki for c in w['claims']}
now=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')
assert len(S)>=5 and len(set(s['url'] for s in sources))==len(S)
assert all(c['sources'] and set(c['sources'])<=set(S) for _,c in C.values())
assert all(set(s['claims'])<=set(C) for s in lesson)
assert all(set(w['related'])<=set(W) for w in wiki)

def nav(active):
 return '<header><a class="brand" href="index.html"><span class="brand-symbol" aria-hidden="true">✈</span>登機小抄</a><nav aria-label="主要導覽">'+''.join(f'<a href="{url}" '+('aria-current="page"' if active==key else '')+f'>{text}</a>' for key,url,text in [('trip','trip.html','我的旅程'),('slides','slides.html','開始教學'),('wiki','wiki.html','查小抄'),('workflow','workflow.html','製作紀錄')])+'</nav></header>'
def page(title,body,active=''):
 return '<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="登機小抄：第一次自己出國，從打包到抵達。從官方來源整理的 LLM Wiki 與教學 HTML 簡報。"><title>'+e(title)+'｜登機小抄</title><link rel="stylesheet" href="style.css"></head><body><a class="skip" href="#main">跳到內容</a>'+nav(active)+body+'<footer><p><b>登機小抄</b> · 非官方教學專案 · 來源各有查核日期，部分於 2026-12-17 重核<br>規則會更新，出發前請再核對實際航空公司、機場與目的地官方公告。英文為自編練習句。</p><a href="sources.html">官方來源</a><a href="project.html">專案介紹</a><a href="https://github.com/sooonggg/boarding-notes">GitHub 原始碼</a></footer><script src="app.js"></script></body></html>'
def out(name,title,body,active=''):(P/name).write_text(page(title,body,active),encoding='utf-8')
def refs(ids):return ''.join(f'<a href="sources.html#{sid}">{sid} {e(S[sid]["title"])}</a>' for sid in ids)
def claim(cid,full=True):
 w,c=C[cid]
 return f'<article class="claim"'+(f' id="{cid}"' if full else '')+f'><div class="kind">{e(c["kind"])}</div><h3>{e(c["title"])}</h3><p>{e(c["text"])}</p>'+('<div class="source-line">'+refs(c['sources'])+'</div>' if full else '')+'</article>'
def phrase(w):
 p=w['phrase'];return f'<aside class="phrase"><p lang="en">{e(p["en"])}</p><p>{e(p["zh"])}</p><small>{e(p["kind"])}</small></aside>'
def route():return '<ol class="rail">'+''.join(f'<li>{a}<small>{b}</small></li>' for a,b in [('準備','文件與行李'),('報到','領證與交運'),('出境','安檢與查驗'),('登機','找到你的門'),('入境','查驗與領行李'),('出發','走向目的地')])+'</ol>'
def ticket(sample=False):
 if sample:
  return '<div class="ticket"><div class="ticket-top"><b>BOARDING PASS</b><span>虛構教學示意</span></div><p>PASSENGER / EXAMPLE TRAVELER</p><div class="ticket-route"><strong>TPE</strong><span>桃園 · 仁川</span><strong>ICN</strong></div><div class="ticket-meta"><span>GATE<b>B7</b></span><span>BOARDING<b>09:20</b></span><span>SEAT<b>18A</b></span></div><div class="barcode" aria-hidden="true"></div><small>以上門號、時間、座位均為虛構，不能用於實際搭機。</small></div>'
 return '<div class="ticket"><div class="ticket-top"><b>YOUR FIRST FLIGHT</b><span>新手專用</span></div><div class="ticket-route"><strong>在家</strong><span>起飛的勇氣</span><strong>世界</strong></div><div class="ticket-meta"><span>旅客<b>第一次的你</b></span><span>隨身物品<b>一份小抄</b></span><span>目的地<b>自己選</b></span></div><div class="barcode" aria-hidden="true"></div></div>'
plane='<svg class="flight" viewBox="0 0 450 145" role="img" aria-label="飛機沿虛線飛向目的地"><path d="M15 117 Q140 130 230 42 T425 55" fill="none" stroke="#2154d6" stroke-width="2" stroke-dasharray="6 9"/><path d="m280 28 40 16 70-18 12 7-55 27 30 25-10 8-45-22-33 13-12-5 22-20-30-23z" fill="#172c50"/><circle cx="18" cy="117" r="6" fill="#2154d6"/><circle cx="425" cy="55" r="9" fill="#ffe074"/></svg>'
body='<main id="main"><section class="hero"><div><span class="eyebrow">BOARDING NOTES / 新手的出國隨身指南</span><h1>第一次出國，<br><em>自己也可以。</em></h1><p class="lead">選好機場、放進機票、勾好行李。<br>把第一次出國，變成一步一步做得到的事。</p><div class="actions"><a class="button" href="trip.html">開始準備我的旅程</a><a class="button secondary" href="slides.html">先看 15 頁教學</a></div><p class="small" style="margin-top:18px">韓國・日本・新加坡 · 自訂清單 · 機場地圖</p></div><div class="hero-art">'+plane+ticket()+'<p class="small">不需要全部背起來。知道下一步，就能安心前進。</p></div></section><section class="practical-banner"><h2>先準備，再出發。</h2><div class="topic-grid"><a class="topic" href="trip.html#packing-list"><h3>打包清單</h3><p>文件、隨身、行李、手機準備，逐項勾選。</p></a><a class="topic" href="trip.html#trip-setup"><h3>選擇旅程</h3><p>選國家與機場，取得適用的入境提醒。</p></a><a class="topic" href="trip.html#my-ticket"><h3>加入機票</h3><p>本機預覽圖片或 PDF，對照填好航班資料。</p></a><a class="topic" href="trip.html#airport-maps"><h3>機場地圖</h3><p>出發與抵達機場，一鍵查看位置與官方導覽。</p></a></div></section><section><span class="eyebrow">一趟旅程，六個階段</span>'+route()+'</section><section><div class="section-top"><div><span class="eyebrow">LLM WIKI / 隨時回來查</span><h2>現在卡在哪一步？</h2></div><p>16 篇官方資料，整理成 9 個主題。</p></div><div class="topic-grid">'+''.join(f'<a class="topic" href="wiki.html#{w["id"]}"><span class="label">{i+1:02d} / NOTES</span><h3>{e(w["title"])}</h3><p>{e(w["question"])}</p></a>' for i,w in enumerate(wiki))+'</div></section><section class="notice note-yellow"><h2>「飛韓國」不代表只有一套行李規定。</h2><p>先確認實際搭乘的航空公司，再看出發地與目的地限制。<a href="slides.html#slide-6">看航空公司比較</a>，練習找出適用自己的那一條。</p></section></main>'
out('index.html','第一次自己出國，從打包到抵達',body)
body='<main id="main"><div class="section-title"><span class="eyebrow">LLM WIKI / 知識庫</span><h1>把每一個不確定，<br>拆成找得到的答案。</h1><p class="lead">由官方來源整理，每則重點附來源，相關主題彼此連結。</p></div><div class="wiki-layout"><aside class="wiki-menu" aria-label="Wiki 主題">'+''.join(f'<a href="#{w["id"]}">{e(w["title"])}</a>' for w in wiki)+'<a href="raw.json">逐篇 ingest 筆記（JSON）</a><a href="wiki.json">Wiki 結構（JSON）</a></aside><div>'
for w in wiki:
 body+=f'<section class="wiki-article" id="{w["id"]}"><span class="eyebrow">{e(w["id"].upper())} / 查核日期見各來源</span><h2>{e(w["title"])}</h2><p class="lead">{e(w["question"])}</p>'+''.join(claim(c['id']) for c in w['claims'])+phrase(w)+'<div class="related">接著看：'+''.join(f'<a href="#{rid}">{e(W[rid]["title"])}</a>' for rid in w['related'])+'</div></section>'
body+='</div></div></main>';out('wiki.html','搭機知識庫',body,'wiki')
body='<main id="main" class="wide"><div class="section-title"><span class="eyebrow">SOURCE LIBRARY / 逐篇 INGEST</span><h1>小抄的每一句，<br>都有出處可查。</h1><p class="lead">16 篇不同官方頁面。先讀取正文、記錄適用範圍，再改寫為來源筆記，最後整合成 Wiki；不是只收藏連結。</p></div><p class="notice">初次整理：2026-11-22；2026-12-17 重核三家航空的行動電源段落，詳見各筆紀錄。以下是摘要，不是官方全文。查核日不等於規定生效日。<a href="raw.json">下載完整來源筆記</a></p>'
for s in sources:
 uses=[w for w in wiki if any(s['id'] in c['sources'] for c in w['claims'])]
 body+=f'<article class="source-note" id="{s["id"]}"><span class="eyebrow">{s["id"]} / 已讀取正文</span><h2>{e(s["title"])}</h2><p><a href="{e(s["url"],quote=True)}" target="_blank" rel="noopener">開啟官方原文</a></p><p class="meta">適用範圍：{e(s["scope"])}<br>段落定位：{e(s["section"])}<br>查核日期：{s["checked"]}</p><p>{e(s["notes"])}</p><p class="notice">使用限制：{e(s["limit"])}</p><div class="source-line">整理到：'+''.join(f'<a href="wiki.html#{w["id"]}">{e(w["title"])}</a>' for w in uses)+'</div></article>'
 if s.get('reviewed'):body+='<p class="notice">重核：'+e(s['reviewed'])+' · '+e(s['review_note'])+'</p>'
body+='</main>';out('sources.html','官方來源與 ingest 筆記',body)
trace=[]; html=''
quiz=[('200 mL 的乳液瓶，只剩 20 mL，可以直接放進一般手提液體袋？','不可以','可以','以容器容量判斷；一般手提液體容器不得超過 100 mL。','liquid'),('搭長榮時，行動電源可以跟大行李一起託運嗎？','不可以','可以','行動電源不可託運，需手提攜帶並符合限制。','eva-power'),('朋友搭大韓可申請的大容量行動電源，換華航也一定可以？','不一定，要查華航','一定可以','兩家行動電源容量條件不同，不能直接套用。','compare-rule')]
for i,s in enumerate(lesson,1):
 ids=s['claims']; ws=list(dict.fromkeys(C[c][0]['id'] for c in ids)); ss=sorted(set(x for c in ids for x in C[c][1]['sources']))
 trace.append(dict(slide=i,query=s['query'],wiki=ws,claims=ids,sources=ss))
 content=''
 if s['type']=='cover':content='<p class="lead">給第一次沒有家人或旅行團帶領的你。<br>學完能分行李、看流程、找規定，遇到問題也知道怎麼問。</p>'+route()+'<p class="notice" style="margin-top:35px">主案例：長榮航空。目的地練習：韓國。其他航空只用來比較差異，不把案例當成全球共同規則。</p>'
 elif s['type']=='quiz':
  for n,(q,right,wrong,exp,cid) in enumerate(quiz,1):
   content+=f'<div class="quiz-item" data-explanation="{e(exp,quote=True)}"><p>{n}. {e(q)}</p><div class="quiz-options"><button type="button" aria-pressed="false" data-correct="true">{e(right)}</button><button type="button" aria-pressed="false" data-correct="false">{e(wrong)}</button></div><p class="feedback" aria-live="polite" hidden></p><noscript><p>解答：{e(right)}。{e(exp)}</p></noscript></div>'
 elif s['type']=='finish':
  content='<p class="lead">用這六件事檢查自己；有一項不確定，就回 Wiki 查。</p><div class="checklist">'+''.join(f'<label><input type="checkbox">{text}</label>' for text in ['已查自己的旅行文件與入境資格','行李重量、尺寸與液體已分類','行動電源已核對實際航空規定','分清報到截止、登機與起飛時間','已確認目的地入境卡是否適用','知道行李未到與海關問題向誰求助'])+'</div><p id="check-progress" aria-live="polite">已確認 0 / 6 項（本頁暫存，重新整理會清除）。</p><div class="actions"><a class="button" href="wiki.html">回到 Wiki 查重點</a><a class="button secondary" href="sources.html">出發前核對官方資料</a></div>'
 else:
  claims=''.join(claim(c,False) for c in ids)
  visual=''
  if s['type']=='bags':visual='<div class="visual-box"><div class="bags-art" aria-label="隨身背包與託運行李箱"><div class="bag"></div><div class="bag checked"></div></div></div>'
  if s['type']=='liquid':visual='<div class="visual-box"><div class="big-rule">100<small> mL</small></div><p>一般手提液體的每件容器上限</p><div class="big-rule">1<small> L</small></div><p>每人一個透明夾鏈袋的容量上限</p></div>'
  if s['type']=='power':visual='<div class="visual-box yellow"><div class="big-rule">2<small> 個</small></div><p>長榮行動電源數量上限</p><strong>手提 · 防短路</strong><p>不託運、不放上方置物箱<br>進入航空器後不使用、不充電</p><small>數量符合，不代表其他條件自動符合。</small></div>'
  if s['type']=='ticket':visual=ticket(True)
  if s['type']=='route':visual='<div class="route"><span>報到交運<small>Check-in</small></span><span>安全檢查<small>Security</small></span><span>證照查驗<small>Immigration</small></span><span>前往登機門<small>Boarding gate</small></span></div>'
  if s['type']=='arrival':visual='<div class="route"><span>入境查驗<small>Immigration</small></span><span>領取行李<small>Baggage claim</small></span><span>海關申報<small>Customs</small></span><span>抵達大廳<small>Arrivals hall</small></span></div>'
  if visual and s['type'] not in ['route','arrival']:content='<div class="slide-grid"><div>'+claims+'</div>'+visual+'</div>'
  else:content=visual+('<div class="slide-grid">'+claims+'</div>' if len(ids)==2 else claims)
  if s['type'] in ['gate','help','ticket']:content+=phrase(W['security' if s['type']=='gate' else 'help' if s['type']=='help' else 'checkin'])
 refshtml=''.join(f'<a href="wiki.html#{cid}">{e(C[cid][1]["title"])}</a>' for cid in ids)
 html+=f'<section class="slide slide-{s["type"]}" id="slide-{i}" aria-labelledby="slide-title-{i}"><div class="slide-head"><span class="eyebrow">{e(s["kicker"])}</span><span class="slide-number">{i:02d} / {len(lesson):02d}</span></div><h2 id="slide-title-{i}">'+e(s['title']).replace('\n','<br>')+'</h2>'+content+'<div class="slide-refs">本頁 Wiki 依據：'+refshtml+'</div></section>'
controls='<div class="deck-controls"><button id="prev" type="button">上一頁</button><label class="sr-only" for="slide-select">選擇投影片</label><select id="slide-select">'+''.join(f'<option value="{i}">{i+1:02d} · {e(s["kicker"])}</option>' for i,s in enumerate(lesson))+'</select><span id="progress" class="counter" aria-live="polite">1 / 15</span><button id="next" type="button">下一頁</button></div>'
body='<main id="main" class="deck"><h1 class="sr-only">登機小抄：第一次自己出國教學簡報</h1>'+controls+'<p class="deck-hint mobile-hint">可逐頁閱讀、選章節或用鍵盤左右鍵。每頁下方可回 Wiki 查來源。</p>'+html+'<noscript><p>未開啟 JavaScript，已展開全部投影片供閱讀。</p></noscript></main>'
out('slides.html','第一次自己出國：15 頁教學',body,'slides')
log=dict(built_at=now,mode=workflow['mode'],ingested_source_count=len(sources),wiki_topics=len(wiki),slide_count=len(lesson),retrieval_trace=trace,source_issues=workflow['issues'])
(P/'run-log.json').write_text(json.dumps(log,ensure_ascii=False,indent=2),encoding='utf-8')
# 下方流程頁明確區分人工來源審閱與程式檢查。
body='<main id="main" class="wide"><div class="section-title"><span class="eyebrow">WORKFLOW / 作業製作紀錄</span><h1>先有可靠的小抄，<br>才有教學簡報。</h1><p class="lead">取得資料、整理成 Wiki、檢索重點，再產生教學。每一步保留輸入、輸出與檢查依據。</p></div><section><h2>先討論，再生成</h2>'
for d in workflow['discussion']:body+='<div class="log"><p><b>使用者的選擇：</b>'+e(d['user'])+'</p><p><b>落實到專案：</b>'+e(d['decision'])+'</p></div>'
body+='</section><section><h2>這份 LLM Wiki 怎麼建立？</h2><p>'+e(workflow['mode'])+'</p><p>raw.json 保存逐篇來源筆記；wiki.json 是經 LLM 整理、帶來源 ID 與相關連結的知識庫。lesson.json 將每頁問題對應到 Wiki 事實 ID。build.py 只讀這些已整理資料生成網頁，不從網路臨時補內容。</p><div class="actions"><a class="button secondary" href="raw.json">來源筆記</a><a class="button secondary" href="wiki.json">Wiki 結構</a><a class="button secondary" href="AGENTS.md">開發規則</a></div></section><section><h2>Graph：每個節點要完成什麼？</h2><div class="graph">'
nodes=[('討論','使用者確認主題與案例'),('取得與查核','讀官方正文，先分適用範圍'),('Ingest','輸出 16 筆 raw.json 筆記'),('整合 Wiki','9 個主題，事實附來源 ID'),('檢索與大綱','逐頁問題選取 Wiki claim'),('生成 HTML','15 頁，保留引用鏈'),('檢查','來源、內部連結、互動、手機'),('修正／停止','失敗回對應節點，最多 3 輪'),('交付','公開網站與可重建原始碼')]
for a,b in nodes:body+='<div><b>'+a+'</b><span>'+b+'</span></div>'
body+='</div><p>閱讀順序：由左至右、由上到下。下方是完整文字流程，可直接放入作業。</p><pre>'+e(' → '.join(workflow['after']))+'</pre><h3>哪些地方會重複？</h3>'
for l in workflow['loops']:body+='<p><b>'+e(l['failure'])+'：</b>'+e(l['return'])+'</p>'
body+='<p>來源不足時停止產生該結論，保留待確認事項；最多三輪仍有錯誤則列出限制，不能假裝檢查通過。</p></section><section><h2>一次實際執行與修正紀錄</h2><p>以下是本次查官方資料時實際遇到的問題，由 Codex 協助記錄；不是使用者親身搭機經驗，也不是虛構的測試失敗。</p>'
for item in workflow['issues']:body+=f'<article class="log"><h3>{item["id"]} · {e(item["stage"])}</h3><p><b>觀察：</b>{e(item["observation"])}</p><p><b>調整：</b>{e(item["change"])}</p><p><b>結果：</b>{e(item["result"])}</p><p class="meta">依據：{e(item["evidence"])}</p></article>'
body+='</section><section><h2>反思：把檢查往前移</h2><p>'+e(workflow['reflection'])+'</p><p><b>原流程：</b>'+e(' → '.join(workflow['before']))+'</p><p><b>新流程：</b>取得官方資料 → 先查正文與適用範圍 → ingest → Wiki → 簡報 → 結構與畫面檢查。</p><p>原因：若一開始把不同規則混在一起，後續排版再漂亮，也只是在重複錯誤。先整理正確的來源，之後新增航空或目的地也比較容易。</p></section><section><h2>可追溯的生成與檢查</h2><p>生成時間：'+now+'</p><p><a href="run-log.json">實際生成紀錄與 15 頁檢索對應</a> · <a href="checks.json">程式檢查結果</a> · <a href="browser-check.json">第一版瀏覽器檢查</a> · <a href="trip-browser-check.json">旅程工具檢查</a></p>'
for t in trace:body+=f'<details><summary>第 {t["slide"]} 頁：{e(t["query"])}</summary><p>Wiki：{e(", ".join(t["wiki"]))}<br>事實 ID：{e(", ".join(t["claims"]))}<br>來源：{e(", ".join(t["sources"]))}</p></details>'
body+='</section><section><h2>AI 協作說明</h2><p>'+e(workflow['ai_use'])+'</p><p>理解後的說明：Wiki 是先整理好的知識庫，簡報使用其中的事實 ID，讓每個重點都能回到官方來源。檢查不是只看畫面，而是同時檢查內容是否適用、引用是否存在與操作是否正常。</p></section></main>'
out('workflow.html','流程、實際執行與反思',body,'workflow')
body='<main id="main" class="wide"><div class="section-title"><span class="eyebrow">SUBMISSION / 繳交整理</span><h1>作業內容，整理在這裡。</h1><p class="lead">以下可以作為繳交文字基礎。先親自試讀與操作，填入自己的身分資料，心得再依真實體驗調整。</p></div><section><h2>繳交標題</h2><p class="notice">學校 學號 系級 姓名 登機小抄：第一次自己出國教學</p><h2>主題與簡介</h2><p>「登機小抄」是一份給第一次自己搭飛機出國的新手指南，整理行前文件、行李分類、報到、安檢、登機及抵達流程。以長榮為主要航空案例，搭配韓國入境情境，並比較其他航空的行動電源規則。內容以中文為主，加入實用英文求助句。</p><h2>成果連結</h2><ul><li><a href="trip.html">我的旅程：清單、機票、國家與機場、地圖、逐步教學</a></li><li><a href="wiki.html">LLM Wiki：9 個主題</a></li><li><a href="slides.html">HTML 教學簡報：15 頁</a></li><li><a href="sources.html">16 篇官方資料與 ingest 摘要</a></li><li><a href="workflow.html">Loop / graph、實際執行紀錄與反思</a></li><li><a href="https://github.com/sooonggg/boarding-notes">GitHub Repository</a></li></ul><h2>流程與理解</h2><p>我先與 AI 討論讀者及使用情境，再由 AI 協助查詢官方資料，整理成有來源連結的 Wiki。製作簡報時，先依每頁問題選取 Wiki 重點，再生成 HTML。如果資料適用範圍不清楚，就回到來源查核；如果只是版面或互動問題，就修正網頁。</p><h2>一次實際執行</h2><p>本次建立 16 篇來源筆記、9 個 Wiki 主題和 15 頁簡報。查核發現不同航空對行動電源的限制不能混用，入境卡與 K-ETA 也有不同適用對象，因此在整理 Wiki 前就先檢查航空公司、物品類別與旅客身分。詳細紀錄與程式測試結果附在製作紀錄頁。</p><h2>反思參考（請依自己的理解修改）</h2><p>這次最容易出問題的是把不同情境的資料整理在一起。例如，都是行動電源，不同航空公司的規定卻不一定相同。我因此把適用範圍的檢查提前到資料整理前，先確定是哪家航空、哪個國家的規則，再讓 AI 製作教學，避免錯誤一路傳到簡報。</p><h2>AI 協助與個人分工</h2><p>'+e(workflow['ai_use'])+'</p><h2>建議截圖</h2><ol><li>首頁或 Wiki，顯示主題及來源連結。</li><li>簡報第 6 頁航空比較、第 7 頁作答結果。</li><li>製作紀錄中的 graph、來源問題與修正結果。</li></ol><p class="notice note-yellow">公開網站已包含作業內容；課程繳交區的最後提交仍需由你貼上連結與填好標題。不要直接把範例心得當成沒有讀過的親身心得。</p></section></main>'
out('submission.html','繳交內容整理',body)
(P/'.nojekyll').write_text('')
out('trip.html','我的旅程與打包清單',(P/'trip-template.txt').read_text(encoding='utf-8'),'trip')
print(f'Built {len(sources)} sources / {len(wiki)} wiki topics / {len(lesson)} slides at {now}')

out('project.html','專案介紹',(P/'project-template.txt').read_text(encoding='utf-8'))
