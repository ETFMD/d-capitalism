// 같은 S2PAGE 조건 카드, 차트 및 시작일별 분포와 연결한다.
const rules=[
  ['sig','신호','8·10·12일 고점과 가상 계좌 9개','전일 종가로 만든 신호만 사용합니다. 각 고점 기간마다 기본 조건과 일부 변수를 6%씩 달리한 두 조건으로 독립된 장부를 계산합니다. 조정 첫 매수는 동의 수에 따라 40%, 70%, 100%를 유지합니다.'],
  ['in','매수','SOXL과 SOXX 종가 지정가','10일 변동성이 126일보다 크면 10일 계획을 사용합니다. 그 외에는 세 고점 기간의 주문을 비교합니다. 마지막에 SOXL 매수 예산에서 0.25%를 덜어 냅니다.'],
  ['size','매수 예산','첫 70거래일에 국면별 상한 적용','처음 70거래일은 보유금과 신규 매수 예산을 합쳐 조정 85%, 고변동 상승과 약세 100%, 장기 미회복 45%, 보조·회복 매수 55%로 제한합니다.'],
  ['out','매도','국면별 목표가와 보유 기한','신호 장부의 보유 기한은 조정 8일, 고변동 상승 4일, 약세 30일, 장기 미회복 8거래일입니다. SOXX는 추세 이탈과 12거래일 보유 등을 확인합니다.'],
  ['stop','손실 관리','일부 매도와 전량 청산','저변동 국면의 보유 손실 조건에 따라 35%를 매도합니다. 고변동 손실 조건에서는 전량 청산합니다. 인출 요청일부터 120달력일을 넘긴 과거 사례가 있습니다.']
];
function describe(r,fq,usd){
  const text=[];
  for(const f of r.b)text.push(f.k.toUpperCase()+' '+fq(f.q)+'주 매수 · '+f.step);
  for(const f of r.s)text.push(f.k.toUpperCase()+' '+fq(f.q)+'주 매도 · '+f.why);
  if(r.dx)text.push('분배락 '+usd(r.dx));
  if(r.div)text.push('분배금 '+usd(r.div));
  if(r.tax)text.push('양도세 '+usd(r.tax));
  if(!text.length)return r.sh.soxl||r.sh.soxx?'보유':'대기';
  return text.join(' / ');
}
function phaseName(r){
  return r.phase+(r.votes?' · '+r.votes+'/3 동의'+(' · 신호 '+[0,40,70,100][r.votes]+'%'):'');
}
function dayTable(R,D,indices,{esc,px,fq,usd,pct}){
  const headers=['날짜','기준 신호','그날 한 일','SOXL 종가','SOXX 종가','SOXL 보유 주','SOXX 보유 주','수수료·SEC','현금','예상 양도세 잔액','총자산','낙폭'];
  const body=indices.map(j=>{
    const r=R.rows[j],i=r.i;
    const cells=[D.d[i],phaseName(r),describe(r,fq,usd),px(D.px.soxl[i]),px(D.px.soxx[i]),fq(r.sh.soxl),fq(r.sh.soxx),
      usd(r.fee),usd(r.cash),usd(r.due),usd(r.eq),pct(r.draw)];
    return '<tr>'+cells.map((v,k)=>'<td'+(k===2?' class="s2-l"':'')+'>'+(k===0?'<button type="button" class="nr-day" data-nv-day="'+i+'" aria-label="'+esc(v)+' 계산 보기">'+esc(v)+'</button>':esc(v))+'</td>').join('')+'</tr>';
  }).join('');
  return '<div class="s2-tw"><table class="s2-t" id="zr000153-day"><thead><tr><th>'+headers.join('</th><th>')+'</th></tr></thead><tbody>'+body+'</tbody></table></div>';
}
function csvRows(R,D,{q,f,fq,usd}){
  const header=['전략','날짜','기준 신호','그날 한 일','SOXL 종가','SOXX 종가','SOXX 직전 100일선 환산','SOXL 30일 변동성(%)'];
  for(const k of ['SOXL','SOXX'])for(const h of ['매수 주','매도 주','매수 비율(%)','매도 비율(%)','보유 주'])header.push(k+' '+h);
  header.push('거래 전 총자산','수수료와 SEC','분배금 입금','납부한 양도세','예상 양도세 잔액','현금','총자산','낙폭(%)','전량 청산액');
  return [header.join(',')].concat(R.rows.map(r=>{
    const i=r.i,cells=['ZR000153',D.d[i],phaseName(r),q(describe(r,fq,usd)),D.px.soxl[i],D.px.soxx[i],f(r.ma,6),f(r.vol*100,5)];
    for(const k of ['soxl','soxx']){
      const buy=r.b.find(x=>x.k===k),sell=r.s.find(x=>x.k===k);
      const share=x=>x&&r.tradeEquity>0?f(x.amt/r.tradeEquity*100,7):0;
      cells.push(buy?buy.q:0,sell?sell.q:0,share(buy),share(sell),r.sh[k])
    }
    return cells.concat([f(r.tradeEquity,6),f(r.fee,6),f(r.div,2),f(r.tax,6),f(r.due,6),f(r.cash,6),f(r.eq,6),f(r.draw*100,7),f(r.liq,6)]).join(',');
  }));
}
// 연구 종료일 이후 확정된 환율과 최신 일봉을 제외한 비교 모드.
const studyDay='2026-12-18';
const isStudy=mode=>mode==='study'||mode==='studyPre';
const includePre=mode=>mode==='pre'||mode==='studyPre';
const modes=[
  ['real','상장 후 — SOXL 상장 뒤 실제 일봉 · 당시 1주 단위'],
  ['pre','상장 전 포함 — 1996년부터 합성 가격과 실제 일봉 연결'],
  ['study','연구 재현 — 상장 후 · 2026-12-18 기준'],
  ['studyPre','연구 재현 — 상장 전 포함 · 2026-12-18 기준']
];
function getData(G,mode){
  if(!isStudy(mode)){
    if(!G.zr000153)G.zr000153=dataFor(G.X,G.F);
    return G.zr000153;
  }
  if(!G.nvStudy){
    const series={};
    for(const k of ['soxl','soxx']){
      const x=G.X[k],n=x.d.indexOf(studyDay)+1;
      if(n===0)throw Error('연구 종료일 일봉이 없습니다.');
      series[k]={d:x.d.slice(0,n),c:x.c.slice(0,n),dv:x.dv.slice(0,n)};
    }
    if(!G.F)throw Error('연구 재현에 필요한 원/달러 환율이 없습니다.');
    const n=G.F.d.indexOf(SMB.dnum(studyDay))+1;
    if(n===0)throw Error('연구 종료일 환율이 없습니다.');
    G.nvStudy=dataFor(series,{d:G.F.d.slice(0,n),v:G.F.v.slice(0,n)});
  }
  return G.nvStudy;
}
function notice(D,to,mode){
  const items=[];
  if(isStudy(mode))items.push('2026-12-18까지 고시된 환율로 연구 기간 재계산');
  if(D.kr.k[to]>D.lastFX)items.push('미고시 결제일에는 최근 환율을 임시 적용');
  return items.length?' · '+items.join(' · '):'';
}
const ZR000153={show,phaseName,ids:['zr000153'],title:()=>'ZR000153',rules,modes,isStudy,includePre,notice,prepare,getData,run,one,dayTable,csvRows};
if(typeof document!=='undefined'&&typeof S2PAGE==='function'){
  // 관리자 메뉴의 이전 표시 상태와 현재 로그인 상태가 다를 수 있어 계산 전에 확인한다.
  const panel=document.getElementById('zr000153-root');
  let opening=false,activeId=null;
  const current=()=>window.dcAuth?.get()?.user;
  async function openIfAdmin(){
    if(opening||activeId!==null||!window.dcAdmin.ok()||!panel)return;
    const user=current();
    if(!user?.admin)return;
    opening=true;
    panel.textContent='관리자 계정을 확인하고 있습니다.';
    try{
      await window.dcAuth.ready();
      if(!window.__counterEP)throw Error();
      const account=(await window.dcAuth.api('GET','/auth/me')).user;
      if(account?.admin!==true||account.id!==user.id||current()?.id!==user.id||
         !current()?.admin||!window.dcAdmin.ok()){panel.textContent='관리자 계정으로 로그인해 주세요.';return;}
      activeId=account.id;
    }catch(e){
      panel.textContent='관리자 권한을 확인하지 못했습니다. 인터넷 연결을 확인하고 새로고침해 주세요.';
      return;
    }finally{opening=false;}
    panel.textContent='';
    S2PAGE({
      id:'zr000153',page:'page-zr000153',render:'zr000153Render',debug:'ZR000153debug',zr000153:ZR000153,
      modes:modes.map(m=>m[0]),real:['soxl','soxx'],need:['soxl','soxx'],
      title:'ZR000153 백테스트 <span class="s2-sub">SOXL · SOXX · 현금 운용 · 수수료·양도세 포함</span>',
      defTitle:'ZR000153 · 상장 뒤 실제 일봉 · 원금 $1,000,000 · 편도 수수료 0.1% · 양도세 이동평균',
      warn:'과거 자료로 여러 규칙을 비교해 선택한 전략입니다. 실제 체결과 향후 결과가 달라질 수 있습니다'
    });
  }
  function sessionChanged(){
    const user=current();
    if(activeId!==null&&(!user?.admin||user.id!==activeId)){location.reload();return;}
    if(activeId===null&&user?.admin)window.dcAdmin.when(openIfAdmin);
  }
  window.addEventListener('dc-auth',sessionChanged);
  window.addEventListener('storage',e=>{if(e.key==='dc_auth'||e.key===null)sessionChanged();});
  window.addEventListener('pageshow',e=>{if(e.persisted&&activeId!==null)location.reload();});
  window.dcAdmin.when(openIfAdmin);
}
