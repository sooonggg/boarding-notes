import json
from pathlib import Path
P=Path(__file__).parent
D='2026-11-22'
def save(n,v): (P/n).write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf-8')
sources=[]
def s(i,title,url,scope,section,notes,limit='規定可能更新，出發前須回官方頁面確認。'):
 sources.append(dict(id=i,title=title,url=url,checked=D,scope=scope,section=section,notes=notes,limit=limit,method='讀取官方網頁正文後改寫摘要',status='已查核所引用段落'))
s('S01','長榮｜簽證與出入境','https://www.evaair.com/zh-tw/fly-prepare/at-the-airport/visa-and-immigration/','依國籍、行程、入境及過境地而異','各地簽證資訊','出發前備妥行程所需的有效旅行證件、簽證與相關檢疫證明；應以目的地官方公告為準。','不推定讀者國籍；不提供個人入境資格判定。')
s('S02','長榮｜手提行李','https://www.evaair.com/zh-tw/fly-prepare/baggage/free-baggage/carry-on-baggage/','長榮航空，依艙等及機場限制','手提行李數量與規範／個人物品','經濟艙及豪華經濟艙可帶一件不超過 7 公斤的手提行李，另有一件個人物品的尺寸規範；超限或客艙空間不足可能改託運。','7 公斤不是所有航空的共同規定；完整尺寸見原文。')
s('S03','長榮｜限制及禁止攜帶物品','https://www.evaair.com/zh-tw/fly-prepare/baggage/additional-baggage-information/restrictions/','長榮航空；另受航線及當地規定限制','頁首提醒／可攜式電子裝置及備用電池／LAGs','2026-03-31 起行動電源最多兩個；不託運、不放上方置物箱、進入航空器後不使用或充電，規格需清楚並防短路。液體每件容器最多 100 mL，共裝入一個不超過 1 L 的透明夾鏈袋。','大於 100 Wh 的段落使用「備用電池」措辭，本教學不直接推定所有大容量行動電源均可批准。藥品等特殊需求另依原文申報。')
s('S04','長榮｜報到與劃位須知','https://www.evaair.com/zh-tw/fly-prepare/at-the-airport/check-in/check-in-information/','長榮航空；各機場開櫃時間仍有差異','機場報到及劃位說明／完成劃位以後','一般須於起飛前一小時完成報到；有特殊服務需求另有規定。線上報到後有託運行李仍需交運。核對登機證及行李收據，儘早前往登機門。','這是一小時前「完成」報到，不能解讀成一小時前才到機場。原文 30 分鐘段落限定已取得登機證的轉機旅客。')
s('S05','航空警察局｜桃園出境安檢流程','https://www.apb.npa.gov.tw/ch/app/artwebsite/view?id=1486&module=artwebsite&serno=eda69be2-5445-4a2d-b48a-1232e6414b9f','桃園機場第一、第二航廈','出境旅客託運、隨身手提行李及人身安全檢查流程','報到與行李交運後依指引完成安檢，將金屬物品取下；安檢後接受證照查驗，再前往候機室。','網頁標示更新日為 2024-03-18；只採程序資訊，現場動線及指示優先。')
s('S06','中華航空｜行動電源限制','https://www.china-airlines.com/tw/zh/prepare-for-the-fly/information/baggage/dangerous-goods?tab=LithiumBatteries','中華航空：行動電源類別','攜帶鋰電池搭機 → 行動電源表格','行動電源每人最多兩個且每個不超過 100 Wh，只能手提；超過 100 Wh 不可攜帶。','同頁「設備內電池」與「備用電池」是其他表格，不可套用在行動電源。')
s('S07','大韓航空｜Restricted Items','https://www.koreanair.com/contents/plan-your-travel/baggage/restricted-item','大韓航空：一般個人用行動電源','Power banks / 보조배터리 表格及保管說明','行動電源合計最多兩個；大於 100 至 160 Wh 需航空公司同意，超過 160 Wh 禁止。不能託運、放頭頂置物箱或在機上使用及充電，須個別防短路。','海外出發可能有更嚴規定；大容量行動電源與同容量備用電池有合併數量限制。不能推廣成所有飛韓國的航空規定。')
s('S08','韓國政府｜e-Arrival Card Guide','https://www.e-arrivalcard.go.kr/portal/guide/eacGuide.do?locale=E','韓國：需申報入境卡的旅客','Fill out online arrival card／fee','可從抵達韓國前三天開始，依韓國時間於官方網站填寫電子入境卡，官方服務免費。','頁面時鐘的靜態樣板值不是查核日期；此頁不取代簽證或旅行授權資格查詢。')
s('S09','韓國政府｜入境卡適用對象','https://www.e-arrivalcard.go.kr/portal/guide/eacTargetGuide.do','韓國；依身分區分','Individuals Subject / Those Excluded','持有效 K-ETA 者屬免填入境卡對象之一；獲豁免 K-ETA 的旅客列在須填對象。有效居留證等另有例外。','K-ETA 免申請不等於入境卡免填；是否需要簽證仍另行查證。')
s('S10','仁川機場｜Arrival Procedures','https://airinfo.airport.kr/ap_en/1439/subview.do','韓國仁川機場','Immigration／Baggage Claim／terminal note','抵達後依入境指標前進，完成移民查驗後領取託運行李；航廈應依電子機票或航班查詢確認。','入境卡適用對象以 S09 專頁為準，不採此總覽較簡略敘述。')
s('S11','韓國觀光公社｜海關申報制度說明','https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=223095','入境韓國：海關申報','Declaring Customs becomes Easier（2023-05-18）','自 2023-05-01 起，無須申報物品者免填海關申報單，可走 Nothing to Declare；有應申報物品者仍須填報並走申報通道。','這不是入境卡；免稅額與檢疫品項須另查當次規定。另與官方入境綜合指南交叉比對。')
s('S12','仁川機場｜遺失或損壞行李','https://airinfo.airport.kr/ap_en/1451/subview.do','韓國仁川機場','Damaged Baggage／Lost Baggage','行李有損壞應立即向行李提領區後方的行李服務櫃檯反映；託運行李相關資訊由航空公司管理，遺失須聯繫航空公司。','站內個人物品遺失與託運行李未到是不同處理單位。')
s('S13','仁川機場｜機場鐵路指南','https://airinfo.airport.kr/ap_en/1512/subview.do','韓國仁川機場','Airport Railroad Guide／Route','第一、第二航廈交通中心地下層有機場鐵路指引；班次、票價與服務詳情應查機場鐵路官方資訊。','本教材不提供即時列車班次或固定到市區時間。')
s('S14','韓國觀光公社｜Immigration','https://english.visitkorea.or.kr/svc/contents/infoHtmlView.do?vcontsId=140627','韓國入境；不同申報用途','FAQ Q4、Q7','FAQ 說明無應申報物品者不需填海關申報單；入境卡、海關申報、健康檢疫分別依旅客條件適用。','頁內不同段落保留不同年代說明，僅取已與專責官方頁確認的內容，不採酒類等免稅數字。')
save('raw.json',sources)
wiki=[]
def w(i,title,question,claims,related,en,zh):
 wiki.append(dict(id=i,title=title,question=question,claims=[dict(id=c[0],title=c[1],text=c[2],sources=c[3],kind=c[4] if len(c)>4 else '官方資料整理') for c in claims],related=related,phrase={'en':en,'zh':zh,'kind':'AI 自編英文練習，非官方翻譯'}))
w('prepare','出發前，先確認自己能去','第一次自己出國，要先準備什麼？',[
 ('documents','先查證件，再放心訂行程','依護照國籍、目的地與轉機地確認有效旅行文件、簽證及檢疫要求；不要把別人的免簽經驗直接套用。',['S01']),
 ('organize','把旅程資訊放在同一處','建議整理護照、訂位資料、住宿地址與回程資訊，另存一份離線備份；這是整理建議，不能代替正式證件。',['S01','S08'],'教學整理建議')],['checkin','korea'],'Could you help me check my travel documents?','可以幫我確認旅行文件嗎？')
w('packing','行李怎麼分，才不會重打包','背包、登機箱、託運箱有什麼差別？',[
 ('bags','隨身與託運，先分清楚','隨身行李跟你進客艙，託運行李交給航空公司運送。把需要取用的證件留在身邊；重量、尺寸與件數依機票及航空規範確認。',['S02','S04'],'官方資料與打包建議'),
 ('eva-bag','長榮經濟艙案例','長榮經濟艙／豪華經濟艙的一件手提行李上限為 7 公斤，另有個人物品尺寸規範。這不是所有航空的共同額度；出發前看完整尺寸說明。',['S02']),
 ('liquid','100 mL 看的是容器','一般手提液體每件容器最多 100 mL，合放一個容量不超過 1 L 的透明夾鏈袋。200 mL 瓶子只剩一點也不符合此容器限制；必要藥品等另向安檢申報。',['S03'])],['power','security'],'Should I check this bag in?','這個包需要託運嗎？')
w('power','行動電源，先看航空公司','飛韓國就全部用同一套規定嗎？',[
 ('eva-power','長榮：先記住放哪裡','長榮自 2026-03-31 起每人最多兩個行動電源。不可託運或放頭頂置物箱；進入航空器後不可使用或充電。規格要清楚並做好防短路保護。',['S03']),
 ('capacity','大容量不要自行猜答案','先找機身 Wh 標示。標示不清楚時先向航空公司確認；長榮的超過 100 Wh 段落用「備用電池」措辭，本教材不替你的大容量行動電源判定可攜帶。',['S03'],'來源界線與查證建議'),
 ('ci-power','華航案例','行動電源每人最多兩個，每個不超過 100 Wh，只能手提；大於 100 Wh 不可攜帶。',['S06']),
 ('ke-power','大韓航空案例','行動電源合計最多兩個；大於 100 至 160 Wh 需事先取得航空公司同意，超過 160 Wh 禁止。不得託運、放頭頂置物箱或在機上使用及充電。',['S07']),
 ('compare-rule','同樣飛韓國，也要分開查','航空公司不同，容量條件可能不同。換航空公司、轉機或回程時，要重新核對實際承運航空及出發地規定，不能只看目的地。',['S03','S06','S07'],'跨來源比較')],['packing','korea'],'Is this power bank allowed on my flight?','這個行動電源可以帶上我的航班嗎？')
w('checkin','到機場，先找到報到櫃檯','網路報到後，還要去櫃檯嗎？',[
 ('time','完成報到時間 ≠ 到機場時間','長榮一般要求起飛前一小時完成報到；排隊、交運與通關都需要時間，應提早抵達並核對出發機場規定。不要把截止時間當成抵達時間。',['S04']),
 ('bagdrop','線上報到後，行李仍要交運','已有登機證但需託運行李，仍要依航空公司安排辦理交運。完成後確認登機證的姓名、航班及目的地，並留好行李收據。',['S04']),
 ('pass','學會讀登機證','核對姓名、航班、目的地，再找 Gate（登機門）、Boarding time（登機時間）和 Seat（座位）。登機時間與起飛時間要分清楚；實際門號及時間以當次航班通知為準。',['S04'],'教學判讀提示')],['prepare','security'],'Where is the baggage drop counter?','行李託運櫃檯在哪裡？')
w('security','安檢、出境、登機，一關一關走','過完安檢就可以逛街嗎？',[
 ('departure-flow','桃園出境流程','報到與交運後，依現場動線完成安全檢查及證照查驗，再前往候機室。安檢檢查人與物品；證照查驗確認出境證件。',['S05']),
 ('screening','進安檢前先整理','依現場指示取下金屬物品，讓手提行李接受檢查；液體袋取出受檢。必要藥品等特殊物品，先向安檢人員說明。',['S03','S05']),
 ('gate','先找到登機門，再安排空檔','完成報到仍需通關和前往登機門。留意航班資訊及工作人員通知，依登機證與航空公司要求準時到門口；不要等到起飛時間才到。',['S04'],'官方資料與動線建議')],['checkin','arrival'],'Could you show me where my boarding gate is?','可以告訴我登機門在哪裡嗎？')
w('korea','韓國案例：入境卡不是簽證','K-ETA 免申請，就什麼都不用填嗎？',[
 ('entry-form','先確認要不要填，再到官方網站','需填韓國電子入境卡者，可於抵達前三天開始、依韓國時間申報，官方服務免費。這是入境資料申報，不代替簽證或旅行授權。',['S08','S01']),
 ('exempt','兩種「免」不能混在一起','持有效 K-ETA 者列為免填入境卡對象；獲豁免申請 K-ETA 的旅客則列在須填入境卡對象。仍須依個人身分查看官方完整條件。',['S09']),
 ('korea-case','出發去韓國的練習清單','分別確認旅行資格、入境卡、行李限制，以及帶入韓國的物品是否需申報。長榮去程與回程都要確認當地限制；不是看到「韓國」就改套大韓航空規定。',['S01','S03','S07','S08','S09','S11'],'跨來源情境整理')],['prepare','power','arrival'],'I am here for tourism. Here is my hotel address.','我是來觀光的，這是我的住宿地址。')
w('arrival','下飛機後，還有幾個關卡','入境、領行李、海關，順序怎麼走？',[
 ('arrive','仁川案例：先入境，再領行李','依 Arrivals / Immigration 指標前進，完成移民查驗後，依航班資訊找行李轉盤並提領託運行李。航廈以當次航班資訊確認。',['S10']),
 ('customs','海關管的是帶進去的物品','韓國有應申報物品者須申報；無應申報物品者可走 Nothing to Declare。這與入境卡是兩件事；不確定物品能否帶入時，先向海關詢問。',['S11','S14']),
 ('lost','行李沒到，先找航空公司','在仁川遇到行李損壞應立即向行李服務櫃檯反映；託運行李遺失或未到，聯繫搭乘的航空公司處理。保留行李收據方便說明。',['S12','S04'],'官方資料與求助建議')],['korea','help'],'My checked bag has not arrived. Where can I report it?','我的託運行李還沒到，請問去哪裡反映？')
w('help','走出機場，也能開口求助','看不懂指標或不知道怎麼去市區？',[
 ('transport','先找交通資訊，再決定怎麼走','仁川機場有機場鐵路指引。要搭哪班、票價多少、如何轉乘，請查官方交通資訊及當日班次；教材不把固定時刻當成即時資訊。',['S13']),
 ('help-phrases','把求助句存起來','找登機門、行李服務或交通櫃檯時，可出示登機證或相關資料並簡短說明需求。下方英文為練習句，不是官方保證或服務承諾。',['S04','S12','S13'],'AI 自編教學建議')],['security','arrival'],'Where can I buy a ticket for the airport train?','請問哪裡可以買機場鐵路車票？')
save('wiki.json',wiki)
slides=[]
def slide(title,kicker,query,ids,kind='content',extra=''):
 slides.append(dict(title=title,kicker=kicker,query=query,claims=ids,type=kind,extra=extra))
slide('第一次自己出國，\n從打包到抵達。','你的第一趟獨立飛行','新手要理解哪些階段？',['documents','bags','departure-flow','arrive'],'cover')
slide('機票買好了，\n文件也準備好了嗎？','行前準備','出發前該查哪些文件？',['documents','organize'])
slide('先分行李，\n再開始打包。','打包小抄','隨身與託運有何差別？',['bags','eva-bag'],'bags')
slide('瓶子只剩一點，\n也要看容器容量。','液體怎麼帶','200 mL 瓶子剩一點可手提嗎？',['liquid'],'liquid')
slide('行動電源，\n放對地方更重要。','長榮航空案例','長榮的行動電源放哪裡？',['eva-power','capacity'],'power')
slide('同樣飛韓國，\n規則不一定相同。','航空公司比較','可以把華航與大韓的容量條件混用嗎？',['ci-power','ke-power','compare-rule'],'compare')
slide('換你打包。','30 秒練習','三種打包判斷是否正確？',['liquid','eva-power','compare-rule'],'quiz')
slide('截止時間，\n不是到機場的時間。','報到與交運','線上報到及一小時截止代表什麼？',['time','bagdrop'])
slide('登機證，\n先讀懂這幾格。','登機證辨識','Gate、Boarding time、Seat 是什麼？',['pass'],'ticket')
slide('安檢與證照查驗，\n是兩個關卡。','桃園出境案例','完成報到後接著做什麼？',['departure-flow','screening'],'route')
slide('先找到登機門，\n再安心等候。','準備登機','何時應前往登機門？',['gate'],'gate')
slide('入境卡不是簽證，\n免 K-ETA 也不是全免。','目的地練習：韓國','韓國入境卡與 K-ETA 差在哪？',['entry-form','exempt','korea-case'])
slide('下飛機後，\n跟著入境指標走。','抵達仁川案例','入境後如何領行李與通過海關？',['arrive','customs'],'arrival')
slide('卡住的時候，\n知道向誰求助。','實用英文','行李未到或找不到交通怎麼辦？',['lost','transport','help-phrases'],'help')
slide('你不用背下全部。\n知道下一步就夠了。','出發前最後確認','如何把知識變成準備清單？',['documents','liquid','eva-power','time','exempt','customs'],'finish')
save('lesson.json',slides)
workflow={
 'discussion':[{'user':'覺得捷運教學不夠有必要，想要更生活實用的主題。','decision':'改為第一次獨自出國，處理新手較不熟悉且有順序的任務。'},{'user':'以去韓國為例，也想了解行動電源新規定。','decision':'韓國作案例；一般流程與目的地限制分開。'},{'user':'長榮航空，但例子不只一個航空，主題不要限於韓國。','decision':'長榮為主要情境，華航與大韓只用於規則比較。'},{'user':'名稱像名字，最後選「登機小抄」。','decision':'主標登機小抄，小標第一次自己出國，從打包到抵達。'},{'user':'中文為主，加上實用英文求助句；直接依作業要求做。','decision':'先建立來源與 Wiki，才選取 Wiki 內容製作 15 頁簡報。'}],
 'mode':'Codex 協助查詢、整理及寫程式；Python 依 Wiki ID 選取內容產生 HTML。不是網站訪客即時呼叫 LLM 的自動代理，也沒有使用向量資料庫。',
 'before':['找資料','整理 Wiki','生成簡報','最後才檢查規則差異'],
 'after':['討論範圍','取得官方資料','提前檢查正文、適用對象與日期','逐篇 ingest','整合 Wiki 並建立來源鏈','按問題檢索 Wiki claim','整理教學大綱','產生 HTML','結構、引用與瀏覽器檢查','發布'],
 'loops':[{'failure':'資料沒有正文或適用範圍不清','return':'回取得資料，補官方專頁；無法確認則保留限制，不生成確定答案。'},{'failure':'簡報出現沒有 Wiki 支持的句子','return':'回 Wiki 證據或刪除該句，不由排版階段自行補知識。'},{'failure':'手機溢出、翻頁或練習互動出錯','return':'回 HTML/CSS/JS，保留已確認的知識內容。'}],
 'max_rounds':3,
 'issues':[
 {'id':'R01','stage':'來源取得','observation':'桃園機場安檢頁的網頁讀取回傳 0 行正文，只有搜尋摘要可見。','change':'不把它計入已 ingest 的正文來源；改用長榮限制物品正文與航警程序頁。','result':'液體與流程都有可定位的官方段落。','evidence':'https://web.taoyuan-airport.com/secuque'},
 {'id':'R02','stage':'規則歸類','observation':'華航同頁對設備電池、備用電池及行動電源列出不同表格；大韓行動電源規則也與華航不同。','change':'在 ingest 就記錄物品類別與承運航空；不等投影片生成後才拆開。','result':'Wiki 與比較頁各自引用 S06、S07，沒有產生一套通用容量規則。','evidence':'S06、S07'},
 {'id':'R03','stage':'適用對象檢查','observation':'仁川入境總覽只用一般外國人描述入境卡，電子入境卡專頁列出 K-ETA 等例外。','change':'改以專責 S09 判定適用對象，總覽 S10 只支持動線。','result':'明確區分「持 K-ETA」及「免申請 K-ETA」。','evidence':'S09、S10'},
 {'id':'R04','stage':'期限檢查','observation':'長榮報到頁的一小時是完成報到期限；30 分鐘句子特別針對已持登機證的轉機旅客。','change':'刪除會推廣為所有旅客的統一到機場或登機時間，改教核對當次資訊。','result':'簡報保留正確的「完成報到」語意。','evidence':'S04'}],
 'reflection':'這次多個問題集中在「來源適用範圍」：同頁不同電池表格、不同航空限制、總覽與專頁的身分例外，都不能直接合併。因此把物品類別、航空公司、目的地及日期的檢查移到 ingest 之前。這是本次單次實作觀察，不代表長期統計。',
 'ai_use':'使用者決定主題、受眾、案例、語言與名稱；Codex 協助查官方資料、摘要成 Wiki、製作簡報、程式及檢查紀錄。英文練習句與示意登機證由 AI 編寫。網站尚不代表使用者已完成個人試讀或心得。'
}
save('workflow.json',workflow)
print('Created',len(sources),'source notes,',len(wiki),'wiki pages,',len(slides),'slides')
