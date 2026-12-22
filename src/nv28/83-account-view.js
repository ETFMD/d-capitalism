function accountHTML(L,r,z){
  const {D,from}=L,{b,core:{s,t}}=D,{i,ord,audit:a}=r,P=s.fraction[i];
  const tag=r.votes?(r.votes<3?'0.25':'1'):'1';
  const mult=t.lv30[i]<.04?(a.flat?1.60:.85):(a.flat?1.15:1);
  const adjust=P>0&&(a.was===0||!a.flat);
  const oneLine=(k,order,limit,budget,reason,prev,close,unit)=>{
    const f=r.b.find(e=>e.k===k)||r.s.find(e=>e.k===k);
    let note=!order?budget?'매수할 돈이나 주수 부족':'주문 없음':f?'체결':'종가가 한도 밖';
    if(!order&&k==='soxl'&&a.sell>0&&a.was>0)note='매도 수량이 1주 미만';
    const weight=f?f.amt/r.tradeEquity:0;
    return [price(prev),money(budget),order?reason:'—',orderName(order,limit),unit?shares(abs(order)/unit):'합성 구간',price(close),note,
      f?shares(f.q):'0주',f?money(f.amt):'$0',f?money(f.fee):'$0',ratio(weight,6),shares(r.sh[k])];
  };
  const xl=oneLine('soxl',ord.q,ord.price,a.budget,ord.reason,b.p[i-1],b.p[i],b.lot[i]);
  const xx=oneLine('soxx',ord.qx,ord.priceX,a.budgetX,ord.reasonX,b.x[i-1],b.x[i],b.lx[i]);
  const fields=['전일 종가','마지막 매수 예산','주문 이유','최종 주문','주문 당시 주수','오늘 종가','체결 여부','체결 주수','체결액','비용','총자산 대비 체결','남은 주식'];
  const all=[...r.b,...r.s].map(f=>f.k.toUpperCase()+' '+(r.b.includes(f)?'매수':'매도')+' '+shares(f.q)+' · 총자산의 '+ratio(f.amt/r.tradeEquity,4));
  const caption=all.length?all.join(' / '):ord.q||ord.qx?'신청한 가격과 오늘 종가가 맞지 않아 체결된 주식이 없습니다.':'두 종목 모두 주문이 없습니다.';
  const facts=[
    ['어제까지의 SOXL과 SOXX',shares(a.was)+' / '+shares(a.wasX)],
    ['내 SOXL의 첫 매수',a.since!=null?b.d[a.since]+' · '+price(a.entry)+' · '+days(i-a.since):'—'],
    ['어떤 SOXL을 갖고 있었나',a.was?(a.aux?'급락 보조':a.special?'회복 매수':'일반')+' · 평균 '+price(a.basis)+' · 부분 매도 '+a.sold+'회':'없음'],
    ['내 SOXX의 첫 매수',a.sinceX!=null?b.d[a.sinceX]+' · '+price(a.entryX)+' · '+days(i-a.sinceX):'—'],
    ['주문 전 현금',money(a.cash)],['SOXL과 SOXX 보유액',money(a.L)+' / '+money(a.heldX)],
    ['주문 전 재산 / 최고 기록',money(r.V)+' / '+money(a.grossPeak)],['내 미회복 기간',days(r.ug)],
    ['납부일이 지난 세금',money(a.awaiting)],['주문 준비용 추정 세액',money(r.reserve/1.08)],['납세 준비금',money(r.reserve)],
    ['쓸 수 있는 돈',money(r.available)],['순재산 / 순재산 최고 기록',money(r.known)+' / '+money(a.knownPeak)],['주문 전 하락 폭',ratio(r.drawBefore)]
  ];
  const stages=[
    ['기본 가상 계좌의 신호',ratio(z.fraction||0,6)],
    ['의견 비교 뒤 받은 신호',ratio(P,6)],
    ['변동성 배수 적용 전',adjust?money(P*r.V):'해당 없음'],
    ['변동성 배수 적용 뒤',adjust?money(P*r.V*mult):'해당 없음'],
    ['보유액·가격 한도 반영',money(a.base)],['이때 SOXX 예산',money(a.idle)],
    ['약세 확대 반영',money(a.increased)],['급락 보조 검토 뒤',money(a.auxiliary)],['회복 매수 검토 뒤',money(a.recovery)],
    ['현금과 보유 한도 반영',money(a.bounded)+' · 시작 '+(i-from+1)+'거래일째'],
    ['약세 감액·부분 매도·소액 매수 검토 뒤',money(a.beforeTax)],
    ['세금 처리 뒤 SOXL 예산',money(a.budget)],['세금 처리 뒤 SOXX 예산',money(a.budgetX)],
    ['체결 직전 총자산 · 오늘 종가 기준',money(r.tradeEquity)],['오늘 받은 분배금',money(r.div)],['오늘 발생한 미수 분배금',money(r.dx||0)],
    ['오늘 실제로 낸 양도세',money(r.tax)],['마감 현금',money(r.cash)],['마감 예상 세금 잔액',money(r.due)],['마감 평가금',money(r.eq)],
    ['정규 거래 대신 오늘 전량 청산 시',money(r.liq)]
  ];
  const step1=r.votes?ratio(z.fraction||0,6)+' × '+tag+' = '+ratio(P,6):'기본 매수 신호 '+ratio(P,6);
  const step2=adjust?'SOXL 30일 변동성이 '+ratio(t.lv30[i])+'이고 기본이 '+(a.flat?'첫 매수':'추가 매수')+
    ' 단계여서 '+dec(mult)+'배로 계산합니다. '+ratio(P,6)+' × '+dec(mult)+' = '+ratio(P*mult,6)+'입니다.':
    P>0?'기본은 비어 있고 나는 SOXL을 보유 중입니다. 이 신호로 더 사지 않습니다.':'기본 매수 예산이 없어 다른 보유·매도·특별 주문 조건을 확인합니다.';
  return '<h3>2. 내 모의 계좌에 적용한 결과</h3><p class="nr-eq">'+hx(step1)+'</p><p>'+hx(step2)+'</p>'+
    '<p>주문 전 재산 '+money(r.V)+' 중 사용 가능한 현금은 '+money(r.available)+'입니다. 한도와 다른 주문을 반영한 SOXL 매수 예산은 '+money(a.budget)+
    ' ('+ratio(a.budget/r.V)+')입니다.</p><p class="nr-outcome">'+hx(caption)+'</p>'+
    nvTable(['항목','SOXL','SOXX'],fields.map((h,n)=>[h,xl[n],xx[n]]),'내 계좌 주문·체결','nr-accounts nr-both')+
    '<p>주수는 분할 조정 기준이며 ‘주문 당시 주수’만 당시 단위입니다. 체결 비율의 분모는 오늘 종가 기준 거래 직전 총자산 '+money(r.tradeEquity)+'입니다.</p>'+
    summaryBox('내 계좌의 주문 전 보유 내역과 손실 기간',nvTable(['항목','계산값'],facts,'내 모의 계좌 주문 전','nr-values'),'facts')+
    summaryBox('내 계좌의 예산 변화부터 세후 마감 잔액까지',nvTable(['계산 순서','금액과 비율'],stages,'내 모의 계좌 예산 변화','nr-values'),'amounts')+
    '<div class="nr-actions">'+jump('mine','내 계좌 비중')+jump('extra','특별 주문')+jump('limits','부분 매도')+jump('fill','체결 비율')+'</div>';
}
function dayHTML(L,i){
  const {D,R,from}=L,r=R.rows[i-from],b=D.b,records=ledgers(D).map(book=>book[i]);
  return '<p class="nr-when"><b>'+hx(b.d[i])+'</b> 거래 · '+hx(b.d[i-1])+'까지의 지표 사용 · '+(i<b.post?'SOXL 상장 전 합성 구간':'SOXL 상장 뒤 실제 일봉')+'</p>'+
    inputsHTML(D,i)+compareHTML(D,i,records,r.votes)+accountHTML(L,r,records[0]);
}
