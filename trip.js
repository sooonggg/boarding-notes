(() => {
  'use strict';
  const D=window.BOARDING_DATA, $=id=>document.getElementById(id);
  if (!D || !$('trip-form')) return;
  const KEY='boarding-notes-trip-v1';
  const ids=['origin','country','destination','airline','departure-date','days','flight','departure-time','terminal','gate','boarding-time','checkin-time'];
  let done={}, custom=[], onlyTodo=false, ticketURL=null, activeStage=0, pdfTask=null, previewVersion=0, reviewPending=false;
  const make=(tag,text,cls)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;};
  const link=(text,href)=>{const a=make('a',text);a.href=href;return a;};
  const status=text=>{ $('save-status').textContent=text; $('quick-status').textContent=text; };
  const dirty=()=>status('有未儲存的變更，記得儲存。');
  function review(){ $('route-review').hidden=!reviewPending; $('journey-card').classList.toggle('needs-review',reviewPending); $('journey-state').textContent=reviewPending?'旅程已變更・以下資料待重新核對':'手動整理・請以最新機票為準'; }
  const country=()=>D.countries[$('country').value];
  const airport=side=>D.airports[$(side==='origin'?'origin':'destination').value];
  function destinations(selected) {
    $('destination').replaceChildren(...country().airports.map(code=>new Option(code+' '+D.airports[code].name,code)));
    if(country().airports.includes(selected)) $('destination').value=selected;
  }
  function allItems() {
    return D.groups.flatMap((g,gi)=>g.items.map(x=>({id:x[0]==='entry'?'entry-'+$('country').value:x[0],label:x[0]==='entry'?country().task:x[1],hint:x[2],wiki:x[0]==='entry'?country().wiki:x[3],group:gi}))).concat(custom.map(c=>({...c,group:5,hint:'自己加入的準備項目',wiki:''})));
  }
  function updateProgress(){
    const items=allItems(), count=items.filter(x=>done[x.id]).length;
    $('packing-progress').textContent=`已完成 ${count} / ${items.length} 項`;
    $('quick-progress').textContent=`準備進度 ${count} / ${items.length}`;
    $('packing-bar').max=items.length; $('packing-bar').value=count;
  }
  function renderPacking(){
    const container=$('packing-groups');container.replaceChildren();const items=allItems();
    [...D.groups,{name:'我自己加的小抄',hint:'依自己的習慣準備。'}].forEach((g,gi)=>{
      const groupItems=items.filter(x=>x.group===gi), visible=groupItems.filter(x=>!onlyTodo||!done[x.id]);
      if(!groupItems.length)return;
      const section=make('div',undefined,'packing-group');section.append(make('h3',g.name),make('p',g.hint,'small'));
      if(!visible.length)section.append(make('p','這一類已全部完成。','done-note'));
      const grid=make('div',undefined,'packing-grid');
      visible.forEach(item=>{
        const row=make('div',undefined,'pack-item');row.classList.toggle('is-done',!!done[item.id]);
        const label=make('label'),input=make('input');input.type='checkbox';input.checked=!!done[item.id];input.dataset.item=item.id;
        const text=make('span');text.append(make('b',item.label),make('small',item.hint));label.append(input,text);row.append(label);
        input.addEventListener('change',()=>{done[item.id]=input.checked;dirty();if(onlyTodo)renderPacking();else{row.classList.toggle('is-done',input.checked);updateProgress();}});
        if(item.wiki)row.append(link('看教學／查規定','wiki.html#'+(['power','battery'].includes(item.id)?D.airlines[$('airline').value].wiki:item.wiki)));
        if(gi===5){const remove=make('button','移除','small-remove');remove.type='button';remove.setAttribute('aria-label','移除 '+item.label);remove.addEventListener('click',()=>{custom=custom.filter(c=>c.id!==item.id);delete done[item.id];renderPacking();dirty();});row.append(remove);}
        grid.append(row);
      });section.append(grid);container.append(section);
    });updateProgress();
  }
  function notes(){
    review();
    const c=country(), a=D.airlines[$('airline').value];
    $('country-note').replaceChildren(make('h3',c.title),make('p',c.text),link('查看這個國家的教學','wiki.html#'+c.wiki),document.createTextNode(' · '),link('官方入口',c.source));
    $('airline-note').replaceChildren(make('h3',a.name+'｜行動電源先查這裡'),make('p',a.text),link('航空規則與來源','wiki.html#'+a.wiki));
    $('origin-code').textContent=$('origin').value;$('dest-code').textContent=$('destination').value;
    $('route-caption').textContent=airport('origin').name+' → '+airport('destination').name;
    const info=[['出發日期',$('departure-date').value],['航班',$('flight').value],['起飛',$('departure-time').value],['登機',$('boarding-time').value],['航廈',$('terminal').value],['登機門',$('gate').value]];
    $('journey-detail').replaceChildren(...info.map(([k,v])=>{const n=make('div');n.append(make('span',k),make('b',v||'待確認'));return n;}));
    const days=Number($('days').value);$('days-tip').textContent=Number.isInteger(days)&&days>=1&&days<=90?`這趟 ${days} 天：先依天數盤點換洗衣物，再按洗衣、天氣與行李額度調整，不必每樣都帶滿。`:'請輸入 1–90 天，方便整理衣物。';
    const dep=$('departure-time').value, board=$('boarding-time').value,check=$('checkin-time').value;
    const invalid=dep&&((board&&board>=dep)||(check&&check>=dep));
    $('time-note').hidden=!invalid;
    $('time-note').textContent='時間順序需要確認：登機或報到截止填得比起飛晚／相同。若跨午夜，請按機票日期另行核對；本工具不計算跨日時間。';
  }
  function renderStage(n){
    activeStage=n;const stage=D.stages[n];
    document.querySelectorAll('[data-stage]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.stage)===n)));
    const list=make('ol');stage.steps.forEach(t=>list.append(make('li',t)));
    const quote=make('aside',undefined,'phrase');const en=make('p',stage.en);en.lang='en';quote.append(en,make('p',stage.zh),make('small','自編英文練習句'));
    $('stage-content').replaceChildren(make('span',`STEP ${n+1} / ${D.stages.length}`,'eyebrow'),make('h3',stage.title),list,quote,link('延伸教學與來源','wiki.html#'+stage.wiki));
  }
  function updateMap(){
    const side=$('map-side').value,a=airport(side);$('map-name').textContent=a.name;$('map-heading').textContent=a.name;
    $('official-map').href=a.official;$('external-map').href='https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(a.query);
    $('map-limit').textContent=a.note+' 導覽入口查核：'+D.checked+'；室內位置請以官方現況為準。';
    const tasks=side==='origin'?['自己的出發航廈與出境大廳','報到／行李託運櫃檯的位置','安檢後通往登機門的方向']:['入境查驗與行李提領區','航空行李服務／資訊櫃檯','抵達大廳的官方交通指標'];
    $('map-tasks').replaceChildren(...tasks.map(t=>make('li',t)));
    $('map-frame').removeAttribute('src');$('map-frame').hidden=true;$('map-placeholder').hidden=false;
  }
  ids.forEach(id=>$(id).addEventListener('input',()=>{
    if(id==='country'){destinations();['entry-KR','entry-JP','entry-SG','restricted','meds','adapter','weather','network'].forEach(k=>delete done[k]);}
    if(id==='airline'){['power','battery','bag-limit'].forEach(k=>delete done[k]);}
    if(['origin','country','destination','airline','departure-date'].includes(id)){
      ['flight-status','ride','deadline'].forEach(k=>delete done[k]);
      reviewPending=true;
      $('review-result').textContent='';
      renderPacking();updateMap();
    }
    notes();dirty();
  }));
  $('confirm-route').addEventListener('click',()=>{
    if(!$('time-note').hidden){$('time-note').scrollIntoView({behavior:'smooth',block:'center'});return;}
    reviewPending=false;review();dirty();
    $('review-result').textContent='已記錄你的核對；仍未填寫的欄位會保留「待確認」。';
  });
  $('trip-form').addEventListener('submit',e=>e.preventDefault());
  $('show-all').addEventListener('click',()=>{onlyTodo=false;$('show-all').setAttribute('aria-pressed','true');$('show-todo').setAttribute('aria-pressed','false');renderPacking();});
  $('show-todo').addEventListener('click',()=>{onlyTodo=true;$('show-all').setAttribute('aria-pressed','false');$('show-todo').setAttribute('aria-pressed','true');renderPacking();});
  $('custom-form').addEventListener('submit',e=>{e.preventDefault();const value=$('custom-item').value.trim();if(!value)return;if(custom.length>=50){$('custom-status').textContent='最多加入 50 個自訂項目。';return;}custom.push({id:'custom-'+crypto.randomUUID(),label:value.slice(0,80)});$('custom-item').value='';$('custom-status').textContent='已加入：'+value;renderPacking();dirty();});
  D.stages.forEach((stage,i)=>{const b=make('button',stage.name,'secondary');b.type='button';b.dataset.stage=i;b.addEventListener('click',()=>renderStage(i));$('stage-buttons').append(b);});
  $('map-side').addEventListener('change',updateMap);
  $('load-map').addEventListener('click',()=>{const a=airport($('map-side').value);$('map-frame').src='https://maps.google.com/maps?q='+encodeURIComponent(a.query)+'&z=13&output=embed';$('map-frame').hidden=false;$('map-placeholder').hidden=true;});
  function removeTicket(){previewVersion++;if(pdfTask){pdfTask.destroy();pdfTask=null;}if(ticketURL)URL.revokeObjectURL(ticketURL);ticketURL=null;$('ticket-preview').replaceChildren();$('ticket-file').value='';$('remove-ticket').hidden=true;$('ticket-status').textContent='尚未選擇檔案。';}
  $('remove-ticket').addEventListener('click',removeTicket);
  $('ticket-file').addEventListener('change',async()=>{
    const file=$('ticket-file').files[0];if(!file)return;
    if(!['image/jpeg','image/png','image/webp','application/pdf'].includes(file.type)||file.size>10*1024*1024){$('ticket-status').textContent='請選擇 10 MB 以下的 JPG、PNG、WebP 或 PDF。';$('ticket-file').value='';return;}
    const version=++previewVersion;if(pdfTask){pdfTask.destroy();pdfTask=null;}if(ticketURL)URL.revokeObjectURL(ticketURL);ticketURL=URL.createObjectURL(file);$('ticket-preview').replaceChildren();$('remove-ticket').hidden=false;$('ticket-status').textContent='正在本機開啟：'+file.name;
    if(file.type==='application/pdf'){
      const open=link('另開原始 PDF',ticketURL);open.target='_blank';open.rel='noopener';$('ticket-preview').append(open);
      try{
        const pdfjs=await import('./pdf.mjs');pdfjs.GlobalWorkerOptions.workerSrc='./pdf.worker.mjs';
        const bytes=new Uint8Array(await file.arrayBuffer());if(version!==previewVersion)return;
        pdfTask=pdfjs.getDocument({data:bytes,isEvalSupported:false,useSystemFonts:true});
        pdfTask.onPassword=()=>{if(version===previewVersion){$('ticket-status').textContent='這份 PDF 有密碼保護，請自行解鎖後再加入，或改用機票圖片。';pdfTask.destroy();}};
        const pdf=await pdfTask.promise;if(version!==previewVersion)return;
        const controls=make('div',undefined,'pdf-controls'),prev=make('button','PDF 上一頁','secondary'),next=make('button','PDF 下一頁','secondary'),counter=make('span');prev.type=next.type='button';counter.setAttribute('aria-live','polite');controls.append(prev,counter,next);
        const canvas=make('canvas');canvas.setAttribute('aria-label','機票 PDF 頁面預覽');canvas.setAttribute('role','img');$('ticket-preview').append(controls,canvas);let current=1;
        async function draw(){prev.disabled=next.disabled=true;try{const page=await pdf.getPage(current);if(version!==previewVersion)return;const v=page.getViewport({scale:1});const scale=Math.min(2,1200/v.width,1600/v.height);const vp=page.getViewport({scale});canvas.width=Math.ceil(vp.width);canvas.height=Math.ceil(vp.height);await page.render({canvasContext:canvas.getContext('2d'),viewport:vp}).promise;if(version!==previewVersion)return;counter.textContent=current+' / '+pdf.numPages;prev.disabled=current===1;next.disabled=current===pdf.numPages;return true;}catch(e){if(version===previewVersion)$('ticket-status').textContent='這一頁無法顯示，請另開原始 PDF 或改用圖片。';return false;}}
        prev.addEventListener('click',()=>{current--;draw();});next.addEventListener('click',()=>{current++;draw();});if(!await draw())return;
      }catch(e){if(version===previewVersion)$('ticket-status').textContent='這份 PDF 無法在頁面內顯示，請另開原始 PDF 或改用圖片。';return;}
    }else{const img=make('img');img.src=ticketURL;img.alt='使用者選擇的機票圖片（本機預覽）';$('ticket-preview').append(img);}
    if(version!==previewVersion)return;$('ticket-status').textContent='已在本機開啟：'+file.name+'。請對照右側欄位手動填寫。';$('remove-ticket').hidden=false;
  });
  function state(){return {version:1,fields:Object.fromEntries(ids.map(id=>[id,$(id).value])),done,custom,reviewPending};}
  function saveTrip(){
    if(!$('days').checkValidity()){$('days').reportValidity();return;}
    try{localStorage.setItem(KEY,JSON.stringify(state()));status('已儲存在此裝置。機票檔案不保存。');}catch(e){status('瀏覽器無法儲存，請改用下載文字小抄。');}
  }
  $('save-trip').addEventListener('click',saveTrip);
  $('quick-save').addEventListener('click',saveTrip);
  function exportText(){
    const labels=['出發機場','目的地國家','抵達機場','航空','出發日期','天數','航班','起飛時間','航廈','登機門','登機時間','報到截止'];
    return '登機小抄｜我的旅程\n'+(reviewPending?'注意：旅程已變更，航班與時間尚待重新核對。\n':'')+ids.map((id,i)=>labels[i]+'：'+($(id).tagName==='SELECT'?$(id).selectedOptions[0].textContent:($(id).value||'待確認'))).join('\n')+'\n時間以出發地當地時間為準；手動整理，請核對官方最新資訊。\n\n準備清單\n'+allItems().map(x=>(done[x.id]?'[✓] ':'[ ] ')+x.label+' — '+x.hint).join('\n')+'\n\n目的地提醒\n'+country().text+'\n官方：'+country().source+'\n\n出發機場導覽：'+airport('origin').official+'\n抵達機場導覽：'+airport('destination').official+'\n\n網站：https://sooonggg.github.io/boarding-notes/\n不含機票檔案。';
  }
  $('export-trip').addEventListener('click',()=>{const url=URL.createObjectURL(new Blob([exportText()],{type:'text/plain;charset=utf-8'}));const a=link('',url);a.download='登機小抄-我的旅程.txt';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000);status('已產生文字下載；若要保留網頁進度，仍請按儲存。');});
  $('print-trip').addEventListener('click',()=>window.print());
  $('reset-trip').addEventListener('click',()=>{if(!window.confirm('清除本頁旅程、勾選與此裝置的儲存紀錄？'))return;try{localStorage.removeItem(KEY);}catch(e){}removeTicket();location.reload();});
  destinations();
  try{
    const saved=JSON.parse(localStorage.getItem(KEY)||'null');
    if(saved?.version===1&&saved.fields){
      ['origin','country','airline'].forEach(id=>{const value=saved.fields[id];if([...$(id).options].some(o=>o.value===value))$(id).value=value;});
      destinations(saved.fields.destination);
      ids.filter(id=>!['origin','country','destination','airline'].includes(id)).forEach(id=>{if(typeof saved.fields[id]==='string')$(id).value=saved.fields[id].slice(0,80);});
      reviewPending=saved.reviewPending===true;
      custom=Array.isArray(saved.custom)?saved.custom.filter(c=>typeof c.id==='string'&&c.id.startsWith('custom-')&&typeof c.label==='string').slice(0,50).map(c=>({id:c.id,label:c.label.slice(0,80)})):[];
      const validIds=new Set([...allItems().map(x=>x.id),'entry-KR','entry-JP','entry-SG']);done={};if(saved.done&&typeof saved.done==='object')Object.entries(saved.done).forEach(([k,v])=>{if(validIds.has(k)&&v===true)done[k]=true;});
      status('已載入先前旅程。機票請重新加入。');
    }
  }catch(e){status('無法載入舊紀錄，仍可準備與下載。');}
  notes();renderPacking();renderStage(activeStage);updateMap();
})();
