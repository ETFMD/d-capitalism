// 날짜별 계산은 신호 계산에 썼던 함수로 세 장부를 다시 전개해 주문 전 값과 마감 값을 구분한다.
const ledgerCache=new WeakMap();
function ledgers(D){
  if(!ledgerCache.has(D)){
    const books=[0,1,2].map(j=>{const tr=[];guide(D.b,D.core.t,j,tr);return tr});
    ledgerCache.set(D,books);
  }
  return ledgerCache.get(D);
}
const fmtNum=[0,1,2,3,4,5,6,7,8,9,10].map(n=>new Intl.NumberFormat('en-US',{maximumFractionDigits:n}));
const dec=(v,n=2)=>Number.isFinite(v)?fmtNum[n].format(v):'—';
const money=v=>Number.isFinite(v)?(v<0?'−$':'$')+dec(abs(v),2):'—';
const price=v=>v>0?'$'+dec(v,v<.01?10:6):'—';
const won=v=>Number.isFinite(v)?dec(v,0)+'원':'—';
const shares=v=>Number.isFinite(v)?dec(v,6)+'주':'—';
const ratio=(v,n=4)=>Number.isFinite(v)?dec(100*v,n)+'%':'—';
const days=v=>dec(v||0,0)+'일';
const summaryBox=(txt,content,key,open=false)=>'<details class="nr-sub" data-nv-group="'+key+'"'+(open?' open':'')+'><summary>'+hx(txt)+'</summary>'+content+'</details>';
const ledgerTitle=['기본','비교 A','비교 B'];
function orderName(q,limit){
  if(!q)return '없음';
  return (q>0?'매수 ':'매도 ')+shares(abs(q))+' · '+(limit?price(limit):'종가');
}
function dealName(q,order){
  return q?shares(abs(q))+(q>0?' 매수':' 매도'):order?'가격 불일치 · 0주':'주문 없음';
}
function decision(z,compare,base){
  if(!compare)return '비교 대상 아님';
  if(z.state!==1)return '신호 다름';
  if(z.flat!==base.flat)return '매수 단계 다름';
  if(!(z.fraction>0))return '매수 예산 없음';
  return '동의';
}
function agreementText(records,votes){
  const f=records[0];
  if(f.reset)return '상장 첫날 · 연습 장부 세 개를 각각 100만 달러로 다시 시작하고 쉽니다.';
  if(!votes)return '오늘은 표를 세지 않습니다. 기본 장부가 상승 중 조정으로 매수 예산을 남긴 날에만 세 장부를 비교합니다.';
  const why=records.map((z,j)=>ledgerTitle[j]+' · '+decision(z,votes,f)).join(' / ');
  return votes+'/3 동의 · '+why+'. '+(votes===3?'기본 신호 비율을 유지합니다.':'기본 신호에 0.25를 곱합니다. 세 장부 자체의 예산은 그대로입니다.');
}
function inputsHTML(D,i){
  const {t}=D.core;
  const names=[
    ['SOXL','수익률','lr',[1,2,4,5,10]],['SOXL','평균과의 거리','la',[3,5,10,15,20]],
    ['SOXL','고점 대비 하락률','ld',[10]],['SOXL','변동성','lv',[8,15,30,40,50,250]],
    ['SOXX','수익률','xr',[1]],['SOXX','평균과의 거리','xa',[50,100,120,150,240]]
  ];
  const rows=names.flatMap(([k,l,p,ns])=>ns.map(n=>[k,n+'일 '+l,ratio(t[p+n][i],8)]));
  return summaryBox('전일 지표 23개와 결제일 환율',nvTable(['종목','기준','전일 수치'],rows,'신호 입력값','nr-values')+
    '<p>주문 준비 환율 '+wonFX(D.b.fx[i-1])+' · 당일 평가 환율 '+wonFX(D.b.fx[i])+' · 미국 결제일 '+hx(D.kr.u[i])+' · 국내 결제일 '+hx(D.kr.k[i])+' · 정산 환율 '+wonFX(D.b.ko[i])+
    (D.kr.k[i]>D.lastFX?' (최근 환율 임시 적용)':'')+'</p>'+jump('input','지표 계산식 읽기')+jump('cash','환율·세금 읽기'),'input');
}
function wonFX(v){return dec(v,4)+'원/달러'}
function compareHTML(D,i,rows,votes){
  const {b}=D,base=rows[0],unit=b.lot[i],cols=['항목',...ledgerTitle];
  const table=(label,items)=>nvTable(cols,items.map(([name,fn])=>[name,...rows.map(fn)]),label,'nr-accounts');
  const summary=table('세 가상 계좌의 오늘 결정',[
    ['첫 판단',v=>v.reset?'초기화':regimes[v.state]],
    ['주문 전 SOXL',v=>v.was?shares(v.was):'빈 계좌'],
    ['오늘 계획',v=>v.reset?'휴식':v.sell?v.ask?'지정가 매도':'종가 매도':v.fraction?v.flat?'처음 사기':'더 사기':'대기'],
    ['주문 전 재산',v=>money(v.V)],['매수 신호 비율',v=>ratio(v.fraction||0)],
    ['의견 비교',v=>decision(v,votes,base)],['최종 주문',v=>orderName(v.order,v.lim)],
    ['종가 체결',v=>dealName(v.trade,v.order)],['마감 평가금',v=>money(v.eq)]
  ]);
  const init=table('장부 시작과 보유 이력',[
    ['전일 현금',v=>money(v.beforeCash??v.cash)],['오늘 받은 분배금',v=>money(v.div)],['오늘 생긴 분배금',v=>money(v.divClaim||0)],
    ['세금 처리 뒤 주문 전 현금',v=>money(v.cashOpen??v.cash)],['주문 전 보유액',v=>money(v.held)],
    ['주문 전 재산',v=>money(v.V)],['이전부터 최고 재산',v=>money(v.peak)],['미회복 일수',v=>days(v.u)],
    ['장기 미회복 매수 횟수',v=>dec(v.lateCount||0)+'회'],['처음 산 날',v=>v.since!=null?b.d[v.since]:'—'],
    ['보유 일수',v=>days(v.age)],['산 횟수',v=>dec(v.adds||0)+'회'],['첫 매수가',v=>price(v.entry)],
    ['마지막 매수가',v=>price(v.last)],['보유 중 최고 종가',v=>price(v.top)],
    ['매입액 합계 · 비용 제외',v=>money(v.invest||0)],['평균 매입가',v=>price(v.avg)],['원화 취득가 · 비용 포함',v=>won(v.basis||0)]
  ]);
  const plan=table('최초 한도와 수량 결정',[
    ['처음 구한 매수 한도¹',v=>price(v.bid0)],['처음 구한 매도 목표',v=>v.sell&&!v.ask0?'종가':price(v.ask0)],
    ['첫 계산 예산',v=>money(v.budget0||0)],['변동성 제한 뒤',v=>money(v.capped||0)],
    ['미회복 조정 뒤 가격',v=>price(v.preTick)],['가격 보정 뒤 한도',v=>price(v.bid||v.ask)],
    ['신호 예산',v=>money(v.budget||0)],['신호 비율',v=>ratio(v.fraction||0,7)],
    ['납세 매도로 전환',v=>v.taxSale?'예':'아니요'],['최종 주문',v=>orderName(v.order,v.lim)],
    ['당시 주수',v=>unit?shares(abs(v.order||0)/unit):'합성 구간'],['체결 주수',v=>dealName(v.trade,v.order)]
  ]);
  const end=table('체결 이후의 세 장부',[
    ['체결액 · 비용 제외',v=>money(abs(v.trade)*b.p[i])],['거래 비용',v=>money(v.fee)],['실제 납부한 양도세',v=>money(v.paid)],
    ['남은 SOXL',v=>shares(v.qty)],['마감 SOXL 평가액',v=>money(v.l)],['남은 현금',v=>money(v.cash)],
    ['남은 주식 취득가',v=>won(v.heldKR||0)],['전년 미정산 손익',v=>won(v.gain0||0)],['올해 실현 손익',v=>won(v.gain1||0)],
    ['다음 해 귀속 손익',v=>won(v.gain2||0)],['미납액',v=>money(v.unpaidEnd||0)],['미납액 포함 예상 세액',v=>money(v.accrued)],
    ['현금과 주식 합계',v=>money(v.gross)],['세후 평가금',v=>money(v.eq)]
  ]);
  return '<h3>1. 연습 장부 세 개가 낸 답</h3><p>'+hx(agreementText(rows,votes))+'</p>'+summary+
    '<div class="nr-actions">'+jump('books','장부의 시작')+jump('compare','다른 숫자 9개')+jump('votes','동의 조건')+'</div>'+
    ledgerWalk(D,i,rows)+
    summaryBox('장부마다 들고 온 돈과 주식 · 매수 이력',init,'init')+
    summaryBox('장부마다 주문 한도와 예산이 바뀐 과정',plan+'<p>¹ 신호 종류 안에서 첫 가격 조정까지 마친 금액입니다. 매수가 없는 날의 예산은 0입니다. 가격을 정하지 않은 매도는 종가로 팝니다.</p>'+jump('first','첫 매수')+jump('holding','추가·매도')+jump('adjust','가격 조정'),'plan')+
    summaryBox('장부마다 체결 후 남은 현금과 주식 · 세금',end+'<p>마감 평가금은 현금과 SOXL 평가액에서 미납액을 포함한 예상 양도세를 한 번 빼서 구합니다.</p>','end');
}
