// 읽기 보조용 설명이다. 화면의 거래 내역과 계산은 guide가 정한 신호를 그대로 사용한다.
function bookSteps(D,i,v,j){
  const {b,core:{t}}=D,p=b.p[i-1],rule=settings[j];
  if(v.reset)return ['상장 첫날에 연습 장부를 다시 만들었습니다. 오늘은 쉽니다.'];
  const steps=[];
  if(v.flat){
    const r2=t.lr2[i],r5=t.lr5[i],fast=t.xa50[i],trend=t.xa100[i],mid=t.xa150[i],slow=t.xa240[i];
    const high=t.ld10[i],a5=t.la5[i],w=t.la15[i],long=t.lv250[i];
    const swing=min(long-.9*long*max(0,fast),t.lv40[i]*1.5714285714285714);
    const conds=[
      [2,[[trend>.002,'SOXX 100일 거리가 +0.2%를 넘지 않았습니다.'],[swing>=.0545,'변동성을 비교해 고른 값이 5.45%에 못 미쳤습니다.'],
        [t.lv15[i]<long*1.125||trend>.08,'단기 변동성도 높고 SOXX 100일 거리가 +8%를 넘지 않았습니다.'],
        [t.la20[i]<=.2,'SOXL 20일 거리가 +20%를 넘었습니다.'],[t.lr1[i]>-.18,'SOXL 하루 수익률이 −18% 이하입니다.']]],
      [3,[[trend<=.002,'SOXX 100일 거리가 +0.2%보다 높습니다.'],[a5>-.03,'SOXL 5일 거리가 −3% 이하입니다.'],
        [a5+.02*(t.la3[i]-a5)<=.02,'3일 거리로 보정한 5일 거리가 +2%보다 높습니다.']]],
      [1,[[high>=-.14&&high<=-.0525,'고점에서 내려온 폭이 5.25% 이상 14% 이하 범위를 벗어났습니다.'],
        [high<-.05464285714285714||mid>.05,'추가 하락 폭 또는 SOXX 150일 거리 +5% 초과 조건을 충족하지 않았습니다.'],
        [(mid>.02||mid>.02*.65&&max(fast,slow)>0)&&(mid>.02*2||max(fast,slow)>0),'SOXX 50·150·240일 거리 조합이 맞지 않습니다.']]],
      [4,[[v.u>=60,'이 장부의 미회복 기간이 60일 미만입니다.'],[v.lateCount<2,'미회복 매수 횟수를 다 썼습니다.'],
        [t.lr10[i]>-.1,'SOXL 10일 수익률이 −10% 이하입니다.'],[r2>=-.2&&r2<-.03,'SOXL 2일 수익률이 −20% 이상 −3% 미만 범위를 벗어났습니다.'],
        [slow<=-.02,'SOXX 240일 거리가 −2%보다 높습니다.']]]
    ];
    for(const [state,checks] of conds){
      const fail=checks.find(pair=>!pair[0]);
      if(fail)steps.push(regimes[state]+' 조건은 맞지 않습니다. '+fail[1]);
      else{steps.push(regimes[state]+' 조건을 모두 통과해 여기서 선택을 마칩니다.');break}
    }
    let a=0,c=0;
    if(v.state===1){a=p*(1+rule.cap1);c=p*(rule.trendMark/(1+r2))}
    else if(v.state===2){a=p*(1+rule.cap2);c=p*((1+rule.volMark-rule.volCost*t.lv30[i])/(1+r5))}
    else if(v.state===3){a=p*(1+rule.cap3);c=p*((1-rule.weak)/(1+w+.25*(min(t.la20[i],w)-w)))}
    if(v.state>0&&v.state<4)steps.push('한도 후보는 '+price(a)+'와 '+price(c)+'입니다. 싼 쪽을 고르고 첫 조정을 거친 값은 '+price(v.bid0)+'입니다.');
    if(v.state===4)steps.push('어제 종가 '+price(p)+'에 1.01을 곱해 '+price(v.bid0)+'를 정합니다.');
    if(!v.state)steps.push('네 조건을 모두 지나왔으므로 기다립니다.');
  }else{
    steps.push(b.d[v.since]+'에 처음 샀습니다. 그때의 ‘'+regimes[v.state]+'’ 규칙을 이어 갑니다. 오늘은 '+v.age+'거래일째입니다.');
    if(!v.sell)steps.push('먼저 팔아야 할 조건이 없고 더 살 조건이 모두 맞습니다. 처음 구한 한도는 '+price(v.bid0)+'입니다.');
    else if(v.ask0>0)steps.push('가격 제한 없이 팔 조건에 해당하지 않아 '+price(v.ask0)+'를 첫 반등 목표로 삼습니다.');
    else{
      const checks=v.state===4?[[v.age>=8,'8거래일 경과'],[p<v.entry*(1-.1),'첫 가격의 90% 미만'],[p>v.entry*(1+.06),'첫 가격의 106% 초과']]:
        v.state===1?[[v.age>=8,'8거래일 경과'],[p<v.avg*(1-.105),'평균 가격의 89.5% 미만'],[p<v.top*(1-.15),'최고 가격의 85% 미만'],[t.la5[i]>.08,'5일 거리 +8% 초과']]:
        v.state===2?[[v.age>=4,'4거래일 경과']]:
        [[v.age>=30,'30거래일 경과'],[p<v.avg*(1-.24),'평균 가격의 76% 미만'],[t.la3[i]>.06&&t.xa240[i]<.025,'SOXL 3일 거리 +6% 초과와 SOXX 240일 거리 +2.5% 미만']];
      steps.push('오늘 종가에 전량 매도를 고른 이유는 '+checks.filter(k=>k[0]).map(k=>k[1]).join(', ')+'입니다.');
    }
  }
  if(v.budget0>0)steps.push('처음 예산 '+money(v.budget0)+'에서 보유 한도와 미회복 조정을 거치면 '+money(v.budget)+'입니다. 이 장부 재산의 '+ratio(v.fraction,6)+'입니다.');
  if(v.taxSale)steps.push('밀린 세금을 내기 위한 매도가 먼저입니다.');
  if(v.order>0&&v.lim>0)steps.push('예산과 현금 중 적은 '+money(min(v.budget,v.cashOpen))+'를 한도 '+price(v.lim)+'와 수수료를 합친 한 주 비용으로 나눠 '+shares(v.order)+'를 신청합니다.');
  if(v.order)steps.push('오늘 종가 '+price(b.p[i])+'에서 '+(v.trade?shares(abs(v.trade))+(v.trade>0?'를 샀습니다.':'를 팔았습니다.'):'한도와 가격이 맞지 않아 한 주도 체결되지 않았습니다.'));
  if(v.trade||v.div||v.paid)steps.push('전일 현금 '+money(v.beforeCash)+' + 분배금 '+money(v.div)+(v.trade>=0?' − 매수액 ':' + 매도액 ')+money(abs(v.trade)*b.p[i])+' − 비용 '+money(v.fee)+' − 납부액 '+money(v.paid)+' = 남은 현금 '+money(v.cash)+'입니다.');
  return steps;
}
function ledgerWalk(D,i,records){
  const list=records.map((r,j)=>'<div><h4>'+ledgerTitle[j]+'</h4><ol>'+bookSteps(D,i,r,j).map(s=>'<li>'+hx(s)+'</li>').join('')+'</ol></div>').join('');
  return summaryBox('오늘 왜 이 신호가 나왔나요? · 세 장부를 한 줄씩 따라가기','<div class="nr-walk">'+list+'</div><p>처음 맞지 않은 조건부터 살펴봅니다. 금액을 보여 줄 때만 반올림해 화면에서 더한 값에 몇 센트 차이가 날 수 있습니다.</p>'+jump('priority','신호 순서')+jump('holding','보유 중 규칙'),'steps');
}
