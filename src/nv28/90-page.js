// 같은 S2PAGE 조건 카드, 차트 및 시작일별 분포와 연결한다.
const rules=[
  ['sig','신호','전일 지표와 가상 계좌 3개의 신호 비교','SOXX의 추세와 SOXL의 변동성·낙폭은 직전 거래일까지의 자료로 계산합니다. 기본 규칙과 일부 매수 조건을 ±13%씩 조정한 두 규칙을 가상으로 비교합니다. 상승 중 조정 매수에서 셋 모두 같은 국면과 매수 단계에 동의하면 원래 신호를 유지합니다. 하나라도 다르면 신호 금액의 25%만 남깁니다. 가상 계좌 세 곳은 각각 100만 달러로 따로 연습합니다. 입력한 원금은 내 모의 계좌 하나에서만 운용합니다.'],
  ['in','매수','조정 · 고변동 상승 · 약세 · 장기 미회복','전일 종가로 주문 한도와 수량을 정하고 당일 종가가 매수 한도 이하면 체결합니다. SOXL 매수 조건과 SOXX 추세에 따라 여유 현금으로 SOXX에도 지정가를 냅니다.'],
  ['size','매수 예산','시작 후 70거래일 동안 국면별 상한 적용','첫 70거래일 동안 SOXL 평가액과 새 주문을 합친 금액을 조정 92.5%, 고변동 상승 50%, 약세 100%, 장기 미회복 40% 이내로 제한합니다. 급락 보조·회복 매수에는 55% 상한을 적용합니다. 매수 예산에서 예상 납세 준비금을 먼저 제외합니다.'],
  ['out','매도','국면별 반등 목표 · 최대 보유 기간 · 위험 축소','기준 계좌의 보유 기한은 조정 8일, 고변동 상승 4일, 약세 30일, 장기 미회복 8거래일입니다. 내 모의 계좌는 기준 신호와 보유 상태에 따라 일부 매도하거나 전량 정리합니다. SOXX는 추세 이탈이나 12거래일 경과 등으로 정리합니다.'],
  ['stop','손실 관리','부분 매도와 현금 확보','보유 중 가격과 변동성 조건이 맞으면 SOXL 수량의 35% 또는 85%를 줄입니다. 하락 폭과 미회복 기간은 선택한 시작일과 체결 결과에 따라 달라질 수 있습니다.']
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
  return r.phase+(r.votes?' · '+r.votes+'/3 동의'+(r.votes<3?' · 기본 신호의 25%':''):'');
}
function dayTable(R,D,indices,{esc,px,fq,usd,pct}){
  const headers=['날짜','기준 신호','그날 한 일','SOXL 종가','SOXX 종가','SOXL 보유 주','SOXX 보유 주','수수료·SEC','현금','예상 양도세 잔액','총자산','낙폭'];
  const body=indices.map(j=>{
    const r=R.rows[j],i=r.i;
    const cells=[D.d[i],phaseName(r),describe(r,fq,usd),px(D.px.soxl[i]),px(D.px.soxx[i]),fq(r.sh.soxl),fq(r.sh.soxx),
      usd(r.fee),usd(r.cash),usd(r.due),usd(r.eq),pct(r.draw)];
    return '<tr>'+cells.map((v,k)=>'<td'+(k===2?' class="s2-l"':'')+'>'+(k===0?'<button type="button" class="nr-day" data-nv-day="'+i+'" aria-label="'+esc(v)+' 계산 보기">'+esc(v)+'</button>':esc(v))+'</td>').join('')+'</tr>';
  }).join('');
  return '<div class="s2-tw"><table class="s2-t" id="nv28-day"><thead><tr><th>'+headers.join('</th><th>')+'</th></tr></thead><tbody>'+body+'</tbody></table></div>';
}
function csvRows(R,D,{q,f,fq,usd}){
  const header=['전략','날짜','기준 신호','그날 한 일','SOXL 종가','SOXX 종가','SOXX 직전 100일선 환산','SOXL 30일 변동성(%)'];
  for(const k of ['SOXL','SOXX'])for(const h of ['매수 주','매도 주','매수 비율(%)','매도 비율(%)','보유 주'])header.push(k+' '+h);
  header.push('거래 전 총자산','수수료와 SEC','분배금 입금','납부한 양도세','예상 양도세 잔액','현금','총자산','낙폭(%)','전량 청산액');
  return [header.join(',')].concat(R.rows.map(r=>{
    const i=r.i,cells=['NV28',D.d[i],phaseName(r),q(describe(r,fq,usd)),D.px.soxl[i],D.px.soxx[i],f(r.ma,6),f(r.vol*100,5)];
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
  ['real','실전 — SOXL 상장 뒤 실제 일봉 · 당시 1주 단위'],
  ['pre','상장 전 포함 — 1996년부터 합성 가격과 실제 일봉 연결'],
  ['study','연구 재현 — 상장 후 · 2026-12-18 기준'],
  ['studyPre','연구 재현 — 상장 전 포함 · 2026-12-18 기준']
];
function getData(G,mode){
  if(!isStudy(mode)){
    if(!G.nv28)G.nv28=dataFor(G.X,G.F);
    return G.nv28;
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
const NV28={show,phaseName,ids:['nv28'],title:()=>'NV28',rules,modes,isStudy,includePre,notice,prepare,getData,run,one,dayTable,csvRows};
if(typeof document!=='undefined'&&typeof S2PAGE==='function'){
  S2PAGE({
    id:'nv28',page:'page-nv28',render:'nv28Render',debug:'NV28debug',nv28:NV28,
    modes:modes.map(m=>m[0]),real:['soxl','soxx'],need:['soxl','soxx'],
    title:'NV28 백테스트 <span class="s2-sub">SOXL · SOXX · 현금 운용 · 수수료·양도세 포함</span>',
    defTitle:'NV28 · 상장 뒤 실제 일봉 · 원금 $1,000,000 · 편도 수수료 0.1% · 양도세 이동평균',
    warn:'과거 자료로 여러 규칙을 비교해 선택한 전략입니다. 실제 체결과 향후 결과가 달라질 수 있습니다'
  });
}
