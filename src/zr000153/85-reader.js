// 화면에서 선택한 기간의 날짜만 조회한다. 날짜를 바꿔도 백테스트 시작일은 바뀌지 않는다.
function makeReader(root){
  const box=root.querySelector('#zr000153-reader');
  box.innerHTML='<section id="zr000153-date" tabindex="-1" aria-labelledby="zr000153-audit-title"><div class="nr-kicker">ZR000153 · 하루씩 계산 보기</div>'+
    '<h2 id="zr000153-audit-title">같은 날, 아홉 장부는 왜 다른 답을 냈을까요?</h2>'+
    '<p>날짜를 고르면 어제까지 들고 있던 주식과 오늘 걸어 놓은 가격, 장이 끝난 뒤 실제로 샀다고 계산한 수량을 확인할 수 있습니다. 여기서 날짜를 옮겨도 백테스트 기간은 그대로입니다.</p>'+
    '<div class="nr-actions nr-tools"><label for="zr000153-inspect">거래일</label>'+button('prev','이전')+'<input type="date" id="zr000153-inspect">'+button('next','다음')+button('diff','의견이 다른 날')+button('buy','매수한 날')+button('sell','매도한 날')+jump('math','가상 계좌 계산식')+jump('contents','규칙 목차')+'</div>'+
    '<p id="zr000153-range"></p><p id="zr000153-day-note" role="status"></p><div id="zr000153-calc"></div></section>'+contentsHTML();
  const find=q=>box.querySelector(q),date=find('#zr000153-inspect'),field=find('#zr000153-search'),view=find('#zr000153-calc');
  let last=null,pick=-1,filterDays={},picked=null;
  const openGroups=new Set();
  function go(el){
    if(!el)return;
    el.focus({preventScroll:true});
    el.scrollIntoView({block:'start'});
  }
  function reveal(key){
    if(key==='top'){go(root.querySelector('#zr000153-root'));return}
    if(/^math[0-8]?$/.test(key)){
      if(!last){go(find('#zr000153-contents'));return}
      const math=find('[data-nv-group="math"]');
      math.open=true;
      const target=key==='math'?'math0':key;
      const which=find('[data-nv-group="'+target+'"]');
      which.open=true;
      go(key==='math'?math.querySelector('summary'):which.querySelector('summary'));
      return;
    }
    if(key==='date'&&!last)key='contents';
    if(key==='date'||key==='contents'){go(find('#zr000153-'+key));return}
    const ch=chapters.find(c=>c.key===key);
    if(ch){
      field.value='';selectChapters(box,'');
      const e=find('#zr000153-ch-'+ch.key);
      e.open=true;go(e.querySelector('summary'));
    }
  }
  function choose(i,note=''){
    if(!last||!Number.isInteger(i)||i<last.from||i>last.to)return;
    const {D,from,to}=last;
    pick=i;picked=D.d[i];date.value=picked;
    for(const d of view.querySelectorAll('details[data-nv-group]')){
      if(d.open)openGroups.add(d.dataset.nvGroup);
      else openGroups.delete(d.dataset.nvGroup);
    }
    view.innerHTML=dayHTML(last,i);
    for(const d of view.querySelectorAll('details[data-nv-group]'))d.open=openGroups.has(d.dataset.nvGroup);
    find('[data-nv-action="prev"]').disabled=i<=from;
    find('[data-nv-action="next"]').disabled=i>=to;
    find('#zr000153-day-note').textContent=(note?note+' · ':'')+picked+' · '+phaseName(last.R.rows[i-from]);
  }
  function typed(){
    if(!last)return;
    const {d}=last.D;
    const i=d.indexOf(date.value);
    if(i>=last.from&&i<=last.to)choose(i);
    else{
      date.value=picked;
      find('#zr000153-day-note').textContent='선택한 기간에 포함된 거래일을 입력해 주세요. 현재 표는 '+picked+'입니다.';
    }
  }
  const search=()=>selectChapters(box,field.value,field.value.trim()?true:undefined);
  field.addEventListener('input',search);
  date.addEventListener('change',typed);
  root.addEventListener('click',event=>{
    const b=event.target.closest('button');
    if(!b||!root.contains(b))return;
    const {nvOpen,nvDay,nvAction:k}=b.dataset;
    if(nvOpen)return reveal(nvOpen);
    if(nvDay!==undefined&&last){choose(+nvDay);reveal('date');return}
    if(!k)return;
    if(k==='all'||k==='none'){selectChapters(box,field.value,k==='all');return}
    if(k==='clear'){field.value='';selectChapters(box,'',false);field.focus();return}
    if(!last)return;
    if(k==='prev'||k==='next')return choose(pick+(k==='prev'?-1:1));
    const series=filterDays[k];
    if(series?.length){
      const next=series.find(i=>i>pick)??series[0];
      choose(next,(series.indexOf(next)+1)+' / '+series.length+'번째');
    }
  });
  selectChapters(box,'');
  return function refresh(L){
    last=L;
    find('#zr000153-date').hidden=!L;
    root.querySelectorAll('#zr000153-root [data-nv-open="date"],[data-nv-open="math"]').forEach(el=>{el.disabled=!L});
    if(!L){view.textContent='';return}
    const {R,D,from,to}=L;
    date.min=D.d[from];date.max=D.d[to];
    const votes=R.rows.filter(r=>r.votes>0);
    const diff=votes.filter(r=>r.votes<3);
    filterDays={diff:diff.map(r=>r.i),buy:R.rows.filter(r=>r.b.length).map(r=>r.i),sell:R.rows.filter(r=>r.s.length).map(r=>r.i)};
    for(const k of Object.keys(filterDays))find('[data-nv-action="'+k+'"]').disabled=filterDays[k].length===0;
    find('#zr000153-range').textContent=R.d0+' ~ '+R.d1+' · 조정 매수 의견을 비교한 날 '+votes.length+'일 중 모두 동의 '+(votes.length-diff.length)+'일, 다른 의견 '+diff.length+'일 · 버튼을 누르면 다음 해당일로 이동합니다.';
    const saved=D.d.indexOf(picked);
    const firstExample=filterDays.diff[0];
    const best=saved>=from&&saved<=to?saved:filterDays.diff.includes(firstExample)?firstExample:
      (diff.find(r=>r.b.some(f=>f.k==='soxl'))?.i??diff[0]?.i??filterDays.buy[0]??to);
    choose(best);
  };
}
let renderReader;
function show(L){
  const root=document.getElementById('page-zr000153');
  if(!root||!root.querySelector('#zr000153-reader'))return;
  if(!renderReader)renderReader=makeReader(root);
  renderReader(L);
}
