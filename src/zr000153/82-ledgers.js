// 거래일별 투자 장부와 신호용 장부. 아래 값은 실제 신호와 주문을 계산하는 두 함수를 그대로 호출한다.
const ledgerCache=new WeakMap();
function ledgers(D){
  if(!ledgerCache.has(D)){
    const groups=[];
    for(const days of [10,8,12])for(const j of [0,1,2]){
      const trace=[];
      guide(D.b,D.core.t,j,trace,days);
      groups.push({days,j,trace});
    }
    ledgerCache.set(D,groups);
  }
  return ledgerCache.get(D);
}
const fmt=new Intl.NumberFormat('ko-KR',{maximumFractionDigits:6});
const money=v=>Number.isFinite(v)?'$'+fmt.format(v):'—';
const qtyLabel=v=>Number.isFinite(v)?fmt.format(v)+'주':'—';
const ratio=v=>Number.isFinite(v)?fmt.format(100*v)+'%':'—';
function dayHTML({D,R,from},i){
  const r=R.rows[i-from],a=r.audit,ord=r.ord,t=D.core.t,s=D.core.s;
  const act=(q,p)=>!q?'대기':(q>0?'매수 ':'매도 ')+qtyLabel(abs(q))+(p?' · '+money(p):' · 종가');
  const trade=q=>!q?'미체결·대기':(q>0?'매수 ':'매도 ')+qtyLabel(abs(q));
  const proposed=(p,k)=>p[k?'sx':'sl']>0?'매도 '+ratio(p[k?'sx':'sl'])+' · '+(p[k?'askx':'ask']?money(p[k?'askx':'ask']):'종가'):p[k?'bx':'bl']>0?'매수 '+money(p[k?'bx':'bl'])+' · 한도 '+money(p[k?'limx':'lim']):'대기';
  const label=j=>['기본','−6%','+6%'][j];
  const detail=(id,name,body,opened='')=>'<details data-nv-group="'+id+'" '+opened+'><summary>'+hx(name)+'</summary><div class="nr-prose">'+body+'</div></details>';
  const books=ledgers(D).map(({days,j,trace})=>({days,j,e:trace[i]}));
  const rows=books.map(({days,j,e})=>[days+'일 '+label(j),e.reset?'초기화':regimes[e.state],days===10&&j===0?'기준':e.reset?'—':e.flat?'미보유':'보유',money(e.V),ratio(e.fraction||0),act(e.order,e.lim),trade(e.trade),qtyLabel(e.qty),money(e.cash),money(e.eq)]);
  const formulas=books.map(({days,j,e},idx)=>{
    const cfg=settings[j],v=t.history[i];
    const cutoff=.055*(.9909090909090909*cfg.scale)*(1+(v>.001?max(0,min(.05,v/.055-1)):0));
    const score=min(t['lv'+cfg.long][i]-.75*t['lv'+cfg.long][i]*max(0,t.xa50[i]),t['lv'+cfg.fast][i]*1.5714285714285714);
    return detail('math'+idx,days+'일 고점 · '+label(j)+' · '+(e.reset?'초기화':regimes[e.state]),e.reset?'<p>상장일입니다. 가상 계좌를 현금으로 다시 시작합니다.</p>':
      nvTable(['확인 순서','이날의 값','계산 기준'],[
        ['고점 대비',ratio(t['ld'+days][i]),days+'일 최고 지수 대비 전일 값'],
        ['긴 변동성',ratio(t['lv'+cfg.long][i]),cfg.long+' 거래일'],
        ['짧은 변동성',ratio(t['lv'+cfg.short][i]),cfg.short+' 거래일'],
        ['고변동 조건',ratio(score)+' / '+ratio(cutoff),'계산값 / 조정한 기준'],
        ['조정 고점 미회복',e.u+'거래일','252일 평균과 주문 전 평가금 혼합'],
        ['주문 전 자산',money(e.V),money(e.cashOpen)+' + '+money(e.held)],
        ['첫 계산 예산',money(e.budget0),'보유 주식과 국면으로 계산'],
        ['보정 후 예산',money(e.budget),ratio(e.fraction)+' × 주문 전 자산'],
        ['주문 가격',money(e.lim),'매수 한도 또는 매도 하한, 0은 제한 없는 매도 또는 대기'],
        ['주문 → 체결',act(e.order,e.lim),trade(e.trade)],
        ['분배금 / 납세액',money(e.div)+' / '+money(e.paid),'수수료 등 '+money(e.fee)],
        ['장 마감',money(e.eq),money(e.cash)+' + '+money(e.l)+' − '+money(e.accrued)]
      ],'신호 계좌 계산 근거')+jump('priority','국면 선택')+jump('first','최초 예산')+jump('holding','추가·매도'));
  }).join('');
  const votes=o=>o.votes[i]?o.votes[i]+'/3 · '+[0,40,70,100][o.votes[i]]+'%':'조정 첫 매수 없음';
  const planRows=[[8,s.left,a.left],[10,s,a.main],[12,s.right,a.right]].map(([days,book,p])=>[days+'일',votes(book),proposed(p,0),proposed(p,1)]);
  const moved=k=>(r.b.find(f=>f.k===k)?.q||0)-(r.s.find(f=>f.k===k)?.q||0);
  return '<p class="nr-outcome">'+hx(D.d[i]+' · '+phaseName(r)+' · '+(a.volatile?'10일 계획 사용':'8·10·12일 계획 비교'))+'</p>'+
    nvTable(['구분','전일 종가','주문','당일 종가','체결','보유','사유'],[
      ['SOXL',money(D.b.p[i-1]),act(ord.q,ord.price),money(D.b.p[i]),trade(moved('soxl')),qtyLabel(r.sh.soxl),ord.q?ord.reason:'—'],
      ['SOXX',money(D.b.x[i-1]),act(ord.qx,ord.priceX),money(D.b.x[i]),trade(moved('soxx')),qtyLabel(r.sh.soxx),ord.qx?ord.reasonX:'—']
    ],'날짜별 투자 주문')+
    '<p>주문 전 평가금 '+money(r.V)+' · 납세 준비 '+money(r.reserve)+' · 사용 가능 현금 '+money(r.available)+' · 장 마감 평가금 '+money(r.eq)+'</p>'+
    detail('plans','고점 기간에 따른 세 가지 계획','<p>10일 변동성 '+ratio(t.lv10[i])+' · 126일 변동성 '+ratio(t.lv126[i])+'</p>'+
      nvTable(['고점','조정 첫 매수 동의','SOXL 계획','SOXX 계획'],planRows,'계획별 주문')+
      '<p>합산 뒤 SOXL 매수 예산의 0.25%를 덜어 냅니다. 세금 정리 전 매수 예산은 SOXL '+money(a.beforeTax)+', SOXX '+money(a.xBeforeTax)+'입니다.</p>'+jump('votes','의견 합치기'),'open')+
    detail('booksDay','가상 계좌 아홉 개의 거래와 잔고',nvTable(['장부','국면','상태','주문 전','신호 비중','주문','체결','보유','현금','세후 평가'],rows,'가상 장부 9개')+'<p>가상 장부마다 100만 달러로 시작합니다. 신호 비중은 각 장부의 자체 계산값이며, 의견을 합치는 단계는 위 표에서 확인합니다. 보유 수량과 단가는 분할 조정 기준입니다.</p>','open')+
    detail('math','가상 계좌 계산식과 대입 값',formulas)+
    detail('account','투자 계좌의 마감 정산',nvTable(['항목','금액'],[['현금',money(r.cash)],['SOXL',money(r.sh.soxl*D.b.p[i])],['SOXX',money(r.sh.soxx*D.b.x[i])],['아직 내지 않은 세금',money(r.due)],['평가금',money(r.eq)],['마지막 날 주문 대신 전량 청산하는 경우',money(r.liq)],['오늘 납부한 세금',money(r.tax)],['입금 분배금',money(r.div)],['주문 비용',money(r.fee)]],'장 마감 계산'));
}
