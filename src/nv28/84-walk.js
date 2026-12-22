// 읽기 보조용 설명이다. 화면의 거래 내역과 계산은 guide가 정한 신호를 그대로 사용한다.
function bookSteps(D,i,v,j){
  const {b,core:{t}}=D,p=b.p[i-1],rule=settings[j];
  if(v.reset)return ['상장 첫날에 연습 장부를 다시 만들었습니다. 오늘은 쉽니다.'];
  const steps=[];
  if(v.flat){
    const r2=t.lr2[i],r5=t.lr5[i],w=t.la15[i];
    for(const g of bookExam(D,i,v)){
      if(!g.ok)steps.push(g.name+' 조건은 맞지 않습니다. '+g.items.find(row=>!row[0])[3]);
      else steps.push(g.name+' 조건을 모두 통과해 여기서 선택을 마칩니다.');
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
    else if(v.ask0>0){
      const more=bookExam(D,i,v)[1];
      if(more)steps.push(more.items.find(row=>!row[0])?.[3]||'추가 매수 조건을 확인했습니다.');
      steps.push('가격 제한 없이 팔 조건에 해당하지 않아 '+price(v.ask0)+'를 첫 반등 목표로 삼습니다.');
    }else{
      const checks=bookExam(D,i,v)[0].items;
      steps.push('오늘 종가에 전량 매도를 고른 이유는 '+checks.filter(k=>k[0]).map(k=>k[3]).join(', ')+'입니다.');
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
  return summaryBox('오늘 왜 이 신호가 나왔나요? · 세 장부를 한 줄씩 따라가기','<div class="nr-walk">'+list+'</div><p>처음 맞지 않은 조건부터 살펴봅니다. 금액을 보여 줄 때만 반올림해 화면에서 더한 값에 몇 센트 차이가 날 수 있습니다.</p>'+jump('priority','신호 순서')+jump('holding','보유 중 규칙'),'steps')+bookMath(D,i,records);
}
