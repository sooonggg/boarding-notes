'use strict';
window.BOARDING_DATA = {
  checked: '2026-11-22',
  airports: {
    TPE: {name:'桃園國際機場',query:'Taiwan Taoyuan International Airport TPE',official:'https://www.taoyuan-airport.com/map',note:'官方地圖為互動頁面；若無法載入，請由桃園機場官網的機場地圖入口進入。航廈依當次訂位及航空公告核對。'},
    TSA: {name:'臺北松山機場',query:'Taipei Songshan Airport TSA',official:'https://www.tsa.gov.tw/',note:'此連結開啟松山機場官方首頁，請從機場導覽查樓層與設施。不要把松山與桃園機場混淆。'},
    ICN: {name:'仁川國際機場',query:'Incheon International Airport ICN',official:'https://www.airport.kr/geomap/ap_en/view.do?alertType=0&tmnlId=P01&type=2',note:'官方地圖預設可能顯示 T1，請改選自己航班的航廈；不能只依航空公司名稱猜測。'},
    NRT: {name:'東京成田機場',query:'Narita International Airport NRT',official:'https://www.narita-airport.jp/en/map/',note:'成田官方地圖需 JavaScript；請在圖內選正確航廈。成田與羽田是不同機場。'},
    HND: {name:'東京羽田機場',query:'Tokyo Haneda Airport HND',official:'https://tokyo-haneda.com/en/floor/index.html',note:'官方樓層指南可選 T1、T2、T3。國際航班的實際航廈請核對機票與航空公司公告。'},
    SIN: {name:'新加坡樟宜機場',query:'Singapore Changi Airport SIN',official:'https://www.changiairport.com/en/at-changi/map.html',note:'官方地圖可查航廈與 Jewel。Jewel 與登機門不是同一個地方；先確認自己是否已完成出入境與登機時間。'}
  },
  countries: {
    KR:{name:'韓國',airports:['ICN'],title:'韓國：先分清入境卡與 K-ETA',text:'依自己的護照與身分查 K-ETA、簽證及電子入境卡適用條件。持有有效 K-ETA 與免申請 K-ETA 是不同情況，不能直接認定都免入境卡。',wiki:'korea',source:'https://www.e-arrivalcard.go.kr/portal/guide/eacTargetGuide.do',task:'確認韓國 K-ETA／簽證與電子入境卡是否適用'},
    JP:{name:'日本',airports:['NRT','HND'],title:'日本：把入境資料先整理好',text:'Visit Japan Web 可登錄入境審查與海關申報等資訊。請先整理護照、住宿與航班資料，再依官方流程操作；完成登錄不等於取得簽證或保證入境。',wiki:'japan-entry',source:'https://www.digital.go.jp/en/policies/visit_japan_web',task:'確認日本入境條件，準備 Visit Japan Web 所需資料'},
    SG:{name:'新加坡',airports:['SIN'],title:'新加坡：先查 SG Arrival Card',text:'適用旅客須在抵達日前三天內（含抵達日）提交 SGAC；未通過入境查驗的過境旅客等有例外。SGAC 不是簽證，仍要確認自己的入境資格。',wiki:'singapore-entry',source:'https://www.ica.gov.sg/information-and-e-services/entry-and-departure/entering-singapore/sg-arrival-card-with-electronic-health-declaration',task:'確認新加坡 SGAC 適用條件與提交期間'}
  },
  airlines:{
    EVA:{name:'長榮航空',wiki:'eva-power',text:'行動電源要手提、防短路；不託運、不放上方置物箱，進入航空器後不使用或充電。數量及容量等條件請一起核對長榮官方規定。'},
    CI:{name:'中華航空',wiki:'ci-power',text:'請讀「行動電源」專項，不要套用一般備用電池表格；出發前逐項核對數量、Wh、攜帶與機上使用限制。'},
    KE:{name:'大韓航空',wiki:'ke-power',text:'請核對行動電源數量、Wh 與需事先許可的條件；不能把其他航空的容量限制直接套用。'},
    OTHER:{name:'其他航空',wiki:'compare-rule',text:'本工具尚未整理這家航空的專屬規則。請從機票確認實際承運航空，再到它的官方限制物品頁查行動電源與行李額度。'}
  },
  groups:[
    {name:'隨身文件袋',hint:'會反覆拿出來的，放在容易取用的位置。',items:[
      ['passport','護照正本','確認有效期限與自己的入境條件，不只帶手機照片。','documents'],
      ['ticket','訂位資料／電子機票','存一份離線資料；訂位確認不一定是登機證。','organize'],
      ['entry','目的地入境準備','依所選國家與旅客身分查核。','destinations'],
      ['stay','住宿地址與聯絡方式','保存當地地址、電話及訂房確認。','organize'],
      ['return','回程或續程訂位資訊','整理好可供自己查閱的版本。','organize'],
      ['money','付款工具與所需現金','自行決定預算，確認支付方式與使用限制。','']
    ]},
    {name:'隨身包',hint:'上機途中會用到的物品；規定物品另外查核。',items:[
      ['phone','手機、充電線與充電器','先把所需資料下載好。',''],
      ['power','行動電源','查規定：手提、防短路，按實際航空核對限制。','eva-power'],
      ['meds','個人需要的藥品','查規定：按目的地確認藥品與文件要求，不自行假設可攜。','documents'],
      ['liquids','小容量液體與透明夾鏈袋','查規定：一般手提液體以容器容量計算，回教學確認。','liquid'],
      ['valuable','錢包與貴重物品','自行保管；避免塞在要交運的大行李。',''],
      ['comfort','耳機、面紙與薄外套','依個人需要準備，方便飛行途中取用。','']
    ]},
    {name:'衣物與盥洗',hint:'放哪個箱子，仍要配合自己的票種與行李額度。',items:[
      ['clothes','換洗衣物與內衣褲襪','按天數、天氣與洗衣安排調整。',''],
      ['shoes','適合步行的鞋子','優先帶自己穿過、舒服的鞋。',''],
      ['toiletries','牙刷與個人盥洗用品','先確認住宿有無提供；液體仍要分類。','liquid'],
      ['weather','雨具／保暖或防曬用品','出發前查當地天氣，再決定帶哪些。',''],
      ['bag-limit','核對行李件數、重量與尺寸','查規定：依實際機票額度，打包後量尺寸並秤重。','bags'],
      ['restricted','查食品、藥品與其他限制物品','查規定：航空禁限帶與目的地海關是兩套檢查。','customs']
    ]},
    {name:'手機與旅途準備',hint:'提前在家完成，抵達後不用急著找網路。',items:[
      ['network','確認漫遊／SIM／eSIM 方案','先確認手機支援與開通方式。',''],
      ['adapter','核對插頭、電壓與充電器標示','轉接插頭不等於變壓器，依設備與目的地確認。',''],
      ['offline','下載機票、住宿與必要地址','在沒有網路時也能查看。','organize'],
      ['ride','安排機場交通','確認出發與抵達機場，先查交通營運時間。','transport'],
      ['contact','記下緊急聯絡方式','把需要的家人、住宿或保險聯絡方式留在自己手機。','']
    ]},
    {name:'出門前最後確認',hint:'出門前再看一次當日資訊。',items:[
      ['flight-status','核對當日航班、機場與航廈','看航空公司最新通知，不只依舊截圖。','time'],
      ['deadline','分清報到截止、登機與起飛','留足交通與排隊時間；沒有一套適用所有人的固定時間。','time'],
      ['battery','行動電源已從託運箱拿出','再次核對航空公司條件與短路防護。','eva-power'],
      ['home','護照、手機、錢包再確認','在離家前摸到實物，而不是只記得已經準備。','']
    ]}
  ],
  stages:[
    {name:'出門前',title:'先把文件和行李分好',steps:['把護照、訂位資料與目的地所需文件集中，重要資訊存離線。','用清單分好隨身與託運；行動電源另查航空規定。','核對當日航廈、交通安排與報到截止，再出門。'],en:'Which terminal does my flight depart from?',zh:'請問我的航班從哪個航廈出發？',wiki:'prepare'},
    {name:'找櫃檯',title:'到出境大廳，先找你的航班',steps:['看 Departures／出境看板，對照「航班編號＋目的地＋時間」。','找看板上的 Check-in 報到櫃檯，不是直接找登機門。','拿護照與訂位資料排隊；已網路報到但要交運行李，仍確認 Bag Drop／行李託運流程。','核對拿到的登機證與行李收據，問清登機時間與登機門。'],en:'Where is the check-in counter for my flight?',zh:'請問我的航班報到櫃檯在哪裡？',wiki:'checkin'},
    {name:'過安檢',title:'照現場指示，一件一件放',steps:['先收好不需要使用的散落物品，把登機證與護照留在易取處。','液體先完成分裝；電子設備是否需取出，依現場安檢指示。','依機場動線完成安檢與出境證照查驗；不確定就向人員詢問。','通過後取回所有物品，再核對登機門看板。'],en:'Should I take my laptop out of the bag?',zh:'請問筆電需要從包包拿出來嗎？',wiki:'security'},
    {name:'去登機',title:'先到登機門，再安排其他事',steps:['對照登機證與最新看板，確認 Gate 是否異動。','用官方地圖找路，先走到登機門確認航班。','留意 Boarding time 與現場廣播，依組別排隊。','登機時準備登機證及所需證件；別把起飛時間當最後到門口的時間。'],en:'Is this the gate for my flight?',zh:'請問這是我的航班的登機門嗎？',wiki:'security'},
    {name:'抵達',title:'照 Arrivals 指標，完成入境',steps:['跟著 Arrivals／Immigration 指標前往入境查驗；有轉機者先確認是否應走 Transfer。','備妥護照與目的地適用資料，依現場人員指示查驗。','到 Baggage Claim 看航班編號對應轉盤，領取並核對自己的行李。','有應申報或不確定的物品，向 Customs 海關人員詢問，不自行假設可免申報。'],en:'Where can I collect my checked baggage?',zh:'請問我要在哪裡領託運行李？',wiki:'arrival'},
    {name:'離開機場',title:'先確認目的地，再買交通票',steps:['在抵達大廳確認手機能連線，或打開已存的住宿地址。','找官方交通資訊／服務櫃檯，核對路線、方向與營運時間。','買票前確認到站地點與行李安排；不確定就出示地址詢問。','若行李沒到或受損，先在機場聯絡航空行李服務，不急著離開。'],en:'How can I get to this address?',zh:'請問我要怎麼到這個地址？',wiki:'help'}
  ]
};
