// 각 가상 계좌의 실제 장부에 숫자를 대입한다. 오늘의 주문과 체결은 저장된 값만 읽는다.
function bookMathPage(D,i,v,j){
  const {b,core:{t,s}}=D,day=b.d[i],unit=b.lot[i],p=b.p[i-1],c=b.p[i],k=v.state,r=settings[j];
  const num=x=>dec(x,8),pc=x=>ratio(x,7),px=x=>Number.isFinite(x)?'$'+dec(x,abs(x)<.01?10:7):'—';
  const m=money,q=shares,f=wonFX;
  const section=title=>'<h4>'+hx(title)+'</h4>';
  const line=(name,formula)=>'<div class="nr-math-line"><b>'+hx(name)+'</b><span>'+hx(formula)+'</span></div>';
  const smaller=(a,b)=>'작은 값('+a+', '+b+')';
  const stage=(a,b)=>a+' → '+b;
  const symbol=(ok,yes,no)=>ok?'맞아요. '+yes:'아니요. '+no;
  let html='<p class="nr-when">'+hx(day+' · '+ledgerTitle[j]+' 장부 · 모든 주수는 분할을 반영한 표의 단위입니다.')+'</p>';
  if(v.reset)return html+line('상장 첫날','현금 '+m(v.cash)+'과 SOXL 0주로 다시 시작합니다. 이전 연습 기록을 이어 쓰지 않고 오늘 주문은 쉽니다.');
  const prev=i===b.start?null:ledgers(D)[j][i-1],oldPeak=prev?.peak??CAPITAL;
  const earlyPaid=v.taxSale?0:v.paid,yr=b.year[i]+1990;
  const r2=t.lr2[i],r5=t.lr5[i],vol=t.lv30[i],slow=t.xa240[i];
  html+=section('1. 아침에 가진 돈을 세어요');
  if(v.div)html+=line('오늘 받은 분배금',b.d[i-35]+'에 생긴 '+m(v.div)+'가 35거래일 뒤인 오늘 들어왔습니다.');
  if(b.dl[i]>0)html+=line('오늘 생긴 분배금',q(v.was)+' × '+px(b.dl[i])+' × 85%에서 센트 미만을 버리면 '+m(v.divClaim)+'입니다. '+
    (v.was?(b.d[i+35]?b.d[i+35]+'에':'35거래일 뒤에')+' 입금합니다.':'어제까지 가진 주식이 없었습니다. 오늘 사는 주식은 이번 분배금을 받지 않습니다.'));
  if(b.may[i]&&prev){
    const owing=tax(prev.gain1||0);
    html+=line('5월 첫 거래일',String(yr-1)+'년 손익 '+won(prev.gain1||0)+'에서 250만 원을 뺀 뒤 양수만 남겨 22%를 곱합니다. '+won(owing)+' ÷ '+f(b.fx[i])+' = '+m(owing/b.fx[i])+'를 밀린 세금에 더합니다.');
  }
  html+=line('주문 전 현금',m(v.beforeCash)+' + 입금 '+m(v.div)+' − 먼저 낸 세금 '+m(earlyPaid)+' = '+m(v.cashOpen))+
    line('어제 값으로 본 주식',q(v.was)+' × '+px(p)+' = '+m(v.held))+
    line('주문 전 재산',m(v.cashOpen)+' + '+m(v.held)+' = '+m(v.V))+
    line('전고점을 되찾았나요?',!prev?'첫날이므로 '+m(v.V)+'부터 기록합니다.':m(v.V)+'와 이전 최고 '+m(oldPeak)+'를 비교합니다. '+symbol(v.V>=oldPeak,'오늘을 새 기준으로 삼고 0일부터 셉니다.','미회복 '+days(prev.u)+' + 1일 = '+days(v.u)+'.'))+
    line('장기 미회복 때 산 횟수',(v.u<60?'60일 미만이라 0회부터 시작':'직전 '+dec(prev?.lateCount||0)+'회에서 시작')+(v.age===1&&k===4?' · 어제 첫 체결 1회 추가':'')+' → '+dec(v.lateCount)+'회');
  if(v.was)html+=line('이 장부가 산 날',b.d[v.since]+'부터 '+days(v.age)+' 경과 · 첫 매수가 '+px(v.entry)+' · 직전 매수가 '+px(v.last)+' · 최고 종가 '+px(v.top))+
    line('팔 때 기준으로 삼는 평균값',v.adds===1?'한 번만 사서 첫 매수가 '+px(v.entry)+'를 씁니다.':m(v.invest)+' ÷ '+q(v.was)+' = '+px(v.avg)+' · 매수 수수료 제외');
  html+=section('2. 오늘은 어떤 규칙을 쓰나요?');
  html+='<p>'+hx(v.flat?'주식이 없어 처음 살 조건부터 봅니다. 처음으로 맞는 묶음에서 멈춥니다.':'이미 보유 중이라 처음 샀던 ‘'+regimes[k]+'’ 규칙을 이어 갑니다.')+'</p>';
  for(const group of bookExam(D,i,v)){
    html+='<h5>'+hx(group.name+' · '+(group.all?'모두 맞아야 함':'하나만 맞아도 됨')+' · '+(group.ok?'통과':'미충족'))+'</h5>';
    for(const [ok,term,values]of group.items)html+='<div class="nr-check"><strong class="'+(ok?'nr-yes':'nr-no')+'">'+(ok?'맞음':'아님')+'</strong><span>'+hx(term)+'<small>'+hx(values)+'</small></span></div>';
  }
  const choice=!k?'오늘은 대기':v.sell?v.ask0?'반등 목표를 정해 전량 매도':'가격을 정하지 않고 전량 매도':v.flat?'첫 매수':'추가 매수';
  html+=line('오늘의 첫 결정',(k?regimes[k]+' · ':'')+choice+(v.taxSale?' · 세금 정리 주문이 먼저입니다.':''));
  if(k)html+=section('3. 살 가격과 예산 또는 팔 가격을 구해요');
  else html+=section('3. 조건이 맞는 날까지 기다려요')+line('기다리는 날','주식이 없고 네 가지 첫 매수 중 어느 것도 고르지 않았습니다. 매수 예산과 주문 수량은 0입니다.');
  const firstRate=[0,.65,.55,.35,1][k];
  if(k&&!v.sell){
    if(v.flat){
      if(k===4)html+=line('장기 미회복용 가격',px(p)+' × 1.01 = '+px(v.bid0));
      else{
        const cap=[0,r.cap1,r.cap2,r.cap3][k],a=p*(1+cap);
        let second,other;
        if(k===1){
          other=p*(r.trendMark/(1+r2));
          second=px(p)+' × '+num(r.trendMark)+' ÷ (1 + '+pc(r2)+')';
        }else if(k===2){
          other=p*((1+r.volMark-r.volCost*vol)/(1+r5));
          second=px(p)+' × (1 + '+pc(r.volMark)+' − '+num(r.volCost)+' × '+pc(vol)+') ÷ (1 + '+pc(r5)+')';
        }else{
          const d15=t.la15[i],d20=t.la20[i],low=min(d20,d15),adj=d15+.25*(low-d15);
          html+=line('15일 거리를 고쳐요',pc(d15)+' + 0.25 × ('+smaller(pc(d20),pc(d15))+' − '+pc(d15)+') = '+pc(adj));
          other=p*((1-r.weak)/(1+d15+.25*(low-d15)));
          second=px(p)+' × (1 − '+pc(r.weak)+') ÷ (1 + '+pc(adj)+')';
        }
        html+=line('첫 번째 후보',px(p)+' × '+num(1+cap)+' = '+px(a))+line('두 번째 후보',second+' = '+px(other))+
          line('싼 쪽을 고릅니다',smaller(px(a),px(other))+' = '+px(min(a,other)));
        if(k===1){
          const shallow=t.ld10[i]>=-.05464285714285714,cut=shallow?min(a,other,p*.95):min(a,other);
          html+=line('낙폭이 얕나요?',pc(t.ld10[i])+' ≥ −5.464285714285714% 인지 확인합니다. '+symbol(shallow,'어제 값의 95%인 '+px(p*.95)+'까지만 허용합니다.','이 단계에서 바꾸지 않습니다.')+' 결과 '+px(cut))+
            line('5일 수익률이 −5.5% 미만인가요?',pc(r5)+'입니다. '+symbol(r5<-.055,'어제 값 '+px(p)+'까지만 허용합니다.','그대로 둡니다.')+' 결과 '+px(v.bid0));
        }
        if(k===3)html+=line('30일이나 50일 변동성이 8.5% 이상인가요?',pc(vol)+' · '+pc(t.lv50[i])+'. '+symbol(vol>=.085||t.lv50[i]>=.085,'어제 값의 87.5%인 '+px(p*.875)+'와 첫 번째 후보 사이로 맞춥니다.','그대로 둡니다.')+' 결과 '+px(v.bid0));
      }
      html+=line('처음 살 예산',m(v.V)+' × '+pc(firstRate)+' = '+m(v.budget0));
    }else{
      const a=k===1?px(p)+' × '+num(1+r.cap1):px(p)+' × '+num(1+r.cap3);
      const z=k===1?'0.94':num(r.addBear);
      html+=line('더 살 가격',(k===2?px(p)+' × '+num(r.addBid):smaller(a,px(v.last)+' × '+z))+' = '+px(v.bid0))+
        line('더 살 예산',smaller(m(v.V)+' − '+m(v.held),m(v.V)+' × '+pc(2*firstRate))+' = '+m(v.budget0));
    }
    const bear=k===3&&slow<-.15&&r5>0;
    const raw= bear?min(v.bid0,p*(1-.06)):v.bid0;
    if(k===3)html+=line('장기 약세 중 반등인가요?','SOXX 240일 거리 '+pc(slow)+'가 −15% 미만이고 SOXL 5일 수익률 '+pc(r5)+'가 양수인지 봅니다. '+symbol(bear,'어제 값의 94%인 '+px(p*.94)+'까지만 허용합니다.','그대로 둡니다.')+' 결과 '+px(raw));
    const ceiling=min(1,.09/max(.002,t.lv50[i]));
    if(k!==4)html+=line('가져도 되는 최대 비율','50일 변동성 '+pc(t.lv50[i])+'와 0.2% 중 큰 값을 씁니다. 9% ÷ '+pc(max(.002,t.lv50[i]))+'에서 100%가 넘는 부분을 빼면 '+pc(ceiling)+'입니다.')+
      line('이미 가진 주식을 빼요',smaller(m(v.budget0),m(v.V)+' × '+pc(ceiling)+' − '+m(v.held))+'에서 음수면 0으로 둡니다. 결과 '+m(v.capped));
    else html+=line('변동성 제한','장기 미회복 첫 매수에서는 건너뜁니다. 예산 '+m(v.capped));
    const late=v.u>=60&&r2<-.08;
    html+=line('미회복 60일 이상이고 2일 수익률이 −8% 미만인가요?',days(v.u)+' · '+pc(r2)+'. '+symbol(late,'예산과 한도를 한 번 더 계산합니다.','예산과 한도를 그대로 둡니다.'));
    if(late)html+=line('넓힌 예산',smaller(m(v.capped)+' × 1.3',m(v.V)+' − '+m(v.held))+' = '+m(v.budget))+
      line('높인 가격',smaller(px(raw)+' × 1.01',px(p)+' × 1.15')+' = '+px(v.preTick));
    html+=line('마지막 매수 한도',unit?px(v.preTick)+' × '+(v.flat?'0.9995':'0.999')+' = '+px(v.bid):'합성 구간은 가격 보정 없이 '+px(v.bid))+
      line('이 장부가 내는 신호',m(v.budget)+' ÷ '+m(v.V)+' = '+pc(v.fraction));
  }else if(v.sell){
    if(v.ask0){
      const target=k===4?px(v.entry)+' × 1.25':k===3?px(p)+' × 1.1175 ÷ (1 + '+pc(t.lr1[i])+')':px(v.avg)+' × 1.03';
      html+=line('처음 세운 매도 목표',target+' = '+px(v.ask0))+
        line('마지막 매도 목표',unit?px(v.ask0)+(v.ask0<=p?' ≤ ':' > ')+px(p)+'이므로 '+px(v.ask0)+' × '+(v.ask0<=p?'0.9975':'0.9995')+' = '+px(v.ask):'합성 구간은 보정 없이 '+px(v.ask));
    }else html+=line('종가 매도','가격 제한 없이 오늘 종가에 전부 팔기로 정했습니다.');
  }
  html+=section('4. 주문서에 적을 주수와 체결을 확인해요');
  const lim=v.sell?v.ask:v.bid;
  if(v.taxSale){
    const short=max(0,v.unpaid-v.cashOpen),need=short/(p*(1-FEE-SEC));
    html+=line('세금부터 내야 합니다',m(v.unpaid)+' − '+m(v.cashOpen)+' = 부족한 돈 '+m(short));
    if(v.sell&&!v.ask)html+=line('이미 전량 매도 예정','가격 제한 없이 '+q(v.was)+'를 모두 팝니다.');
    else html+=line('세금을 마련할 주수',m(short)+' ÷ ['+px(p)+' × (1 − 0.1% − 0.00206%)] = '+q(need)+'. '+(unit?'당시 1주인 표의 '+q(unit)+' 단위로 올립니다. ':'')+'보유량 안에서 '+q(abs(v.order))+'를 팝니다.');
  }else{
    if(lim>0&&unit&&v.lim>0){
      const original=floor(lim*unit*100+.5)*.01;
      html+=line('당시 주문 가격으로 환산',px(lim)+' × '+num(unit)+'을 센트 단위로 반올림 → '+m(original)+' · 다시 '+num(unit)+'로 나누면 표의 한도는 '+px(v.lim)+'입니다.');
    }
    if(v.sell)html+=line('매도 수량','이 장부에 있는 '+q(v.was)+' 전부입니다.');
    else if(v.budget>0&&v.lim>0){
      const available=min(v.budget,v.cashOpen),approx=available/(v.lim*(1+FEE));
      html+=line('수수료까지 쓸 수 있는 돈',smaller(m(v.budget),m(v.cashOpen))+' = '+m(available))+
        line('매수 수량',m(available)+' ÷ ('+px(v.lim)+' × 1.001) = '+q(approx)+'. '+(unit?'표의 '+q(unit)+' 단위로 내리면 당시 '+q(v.order/unit)+'입니다.':'합성 구간은 소수 주수도 허용합니다.')+' 최종 '+q(v.order));
    }else if(k)html+=line('매수 수량','남은 예산, 현금, 주문 가격 중 하나가 0 이하이므로 사지 않습니다.');
  }
  const test=v.order?v.lim?'오늘 종가 '+px(c)+(v.order>0?' ≤ ':' ≥ ')+px(v.lim)+' 조건을 확인합니다. ':'가격 제한 없이 오늘 종가 '+px(c)+'를 씁니다. ':'주문 수량이 0입니다. ';
  html+=line('체결됐나요?',test+dealName(v.trade,v.order));
  const val=abs(v.trade)*c,buy=v.trade>0,part=v.trade<0?min(1,-v.trade/v.was):0;
  if(v.trade){
    html+=line('주식 값',q(abs(v.trade))+' × '+px(c)+' = '+m(val))+
      line('비용',m(val)+' × '+(buy?'0.1%':'(0.1% + 0.00206%)')+' = '+m(v.fee));
    if(buy)html+=line('원화 매입 원가',won(v.basis)+' + ('+m(val)+' + '+m(v.fee)+') × '+f(b.ko[i])+' = '+won(v.heldKR))+
      line('다음 날에 기억할 기록',(v.was?'처음 산 날 '+b.d[v.since]+' 유지':'오늘을 첫 매수일로 기록')+' · 지금까지 '+dec(v.adds+1)+'번 · 마지막 매수가 '+px(c)+' · 수수료 제외 매입액 합계 '+m(v.netCost));
    else{
      const sold=v.basis*part,realized=val*(1-FEE-SEC)*b.ko[i]-sold;
      html+=line('팔아 낸 몫',q(-v.trade)+' ÷ '+q(v.was)+' = '+pc(part)+' · 원화 매입 원가 '+won(v.basis)+' 중 '+won(sold)+'를 쓰고 '+won(v.heldKR)+'이 남습니다.')+
        line((1990+b.y[i])+'년 손익에 더할 돈','('+m(val)+' − '+m(v.fee)+') × '+f(b.ko[i])+' − '+won(sold)+' = '+won(realized))+
        line('다음 날에 기억할 기록',v.qty?'남은 수수료 제외 매입액 '+m(v.netCost)+' · 첫 매수일과 매수 횟수 유지':'전량을 팔아 매수가와 최고 종가, 보유일, 매수 횟수를 비웁니다.');
    }
  }
  html+=section('5. 내일로 넘길 돈을 확인해요')+
    line('현금',m(v.beforeCash)+' + 입금 '+m(v.div)+(buy?' − 매수액 ':' + 매도액 ')+m(val)+' − 비용 '+m(v.fee)+' − 오늘 낸 세금 '+m(v.paid)+' = '+m(v.cash))+
    line('남은 주식',q(v.was)+(buy?' + ':' − ')+q(abs(v.trade))+' = '+q(v.qty)+' · '+q(v.qty)+' × '+px(c)+' = '+m(v.l));
  if(v.qty)html+=line('보유 중 최고 종가',v.was?'이전 '+px(v.top)+'와 오늘 '+px(c)+' 중 큰 '+px(max(v.top,c)):'오늘 종가 '+px(c)+'부터 기록합니다.');
  const years=[v.gain0,v.gain1,v.gain2];
  html+=line('미리 세는 양도세','연도별로 원화로 확정된 손익에서 250만 원을 빼고, 남는 금액이 양수일 때만 22%를 곱합니다. 납부할 금액으로 이미 옮긴 해는 다시 세지 않습니다.');
  for(const [a,value]of years.entries())html+=line((yr+a-1)+'년 미정산 손익',stage(won(value),won(tax(value))));
  const est=years.reduce((sum,a)=>sum+tax(a),0);
  html+=line('아직 안 낸 세금',m(v.unpaidEnd)+' + '+won(est)+' ÷ '+f(b.fx[i])+' = '+m(v.accrued))+
    line('오늘 마감 평가금',m(v.cash)+' + '+m(v.l)+' − '+m(v.accrued)+' = '+m(v.eq));
  if(s.votes[i]){
    const base=ledgers(D)[0][i];
    html+=section('6. 내 모의 계좌에 보낼 비율을 정해요')+
      line('이 장부의 대답',decision(v,true,base)+' · '+regimes[k]+' · '+(v.flat?'아직 0주':'이미 보유')+' · 예산 '+m(v.budget))+
      line('세 장부를 비교한 결과',s.votes[i]+'개가 동의해 기본 장부의 '+pc(base.fraction)+(s.votes[i]===3?' × 1':' × 0.25')+' = '+pc(s.fraction[i])+'를 넘깁니다. 여기서 각 연습 장부의 주문과 잔액은 유지합니다.');
  }else html+=section('6. 오늘은 의견을 세지 않아요')+line('내 모의 계좌에 보낼 신호','기본 장부의 매수 비율 '+pc(s.fraction[i])+'와 매도 계획을 그대로 넘깁니다.');
  return html;
}
function bookMath(D,i,records){
  const shortcut=j=>'<div class="nr-actions">'+ledgerTitle.map((name,l)=>j===l?'':jump('math'+l,name+' 계산')).join('')+jump('date','거래일 바꾸기')+'</div>';
  const list=records.map((v,j)=>{
    const desc=v.reset?'다시 출발':v.was?'이미 '+shares(v.was)+' 보유':'0주로 시작';
    const name=ledgerTitle[j]+' · '+desc+' · '+dealName(v.trade,v.order);
    return summaryBox(name,'<div class="nr-math">'+bookMathPage(D,i,v,j)+'</div>'+shortcut(j),'math'+j);
  }).join('');
  const note='<p>장부 이름을 눌러 보세요. 먼저 장부에 적힌 현금과 주식 수를 보고, 조건에 맞으면 얼마까지 살지 정합니다. ‘&gt;’는 더 크다, ‘&lt;’는 더 작다입니다. 밑에 줄이 있는 ‘≥’와 ‘≤’는 같은 값도 포함합니다.</p>'+
    '<p>표시할 때만 숫자를 줄였습니다. 조건은 반올림 전 값으로 확인합니다. 분배금과 세금은 이 백테스트에서 정한 방식으로 계산합니다.</p>';
  const links='<div class="nr-actions">'+ledgerTitle.map((name,j)=>jump('math'+j,name+' 계산')).join('')+jump('date','거래일 바꾸기')+'</div>';
  return summaryBox('숫자를 넣어 계산하기 · 기본과 비교 A·B의 풀이',links+note+list+
    '<div class="nr-actions">'+jump('compare','장부마다 다른 숫자')+jump('cash','세금 계산')+jump('fill','체결과 반올림')+'</div>','math');
}
