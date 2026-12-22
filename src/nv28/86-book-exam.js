// 화면에서만 쓰는 질문 목록. 신호와 주문은 guide의 기록에서 읽는다.
// 위에서 고른 조건 뒤의 질문은 그대로 건너뛴다. 하루 요약과 자세한 풀이가 같은 목록을 쓴다.
function bookExam(D,i,v){
  const {b,core:{t}}=D,p=b.p[i-1],g=[],pc=x=>ratio(x,7);
  if(v.reset)return g;
  const group=(state,name,all,items)=>{
    const ok=all?items.every(row=>row[0]):items.some(row=>row[0]);
    g.push({state,name,all,items,ok});
    return ok;
  };
  if(v.flat){
    const r2=t.lr2[i],fast=t.xa50[i],trend=t.xa100[i],mid=t.xa150[i],slow=t.xa240[i];
    const high=t.ld10[i],a5=t.la5[i],long=t.lv250[i],short=t.lv40[i];
    const x=long-.9*long*max(0,fast),y=short*1.5714285714285714,z=a5+.02*(t.la3[i]-a5);
    const up=max(fast,slow)>0,caption='SOXX 150일 '+pc(mid)+' · 50일 '+pc(fast)+' · 240일 '+pc(slow);
    if(group(2,regimes[2],true,[
      [trend>.002,'SOXX 100일 거리 > 0.2%','거리 '+pc(trend),'SOXX 100일 거리가 +0.2%를 넘지 않았습니다.'],
      [min(x,y)>=.0545,'두 값 중 작은 값 ≥ 5.45%',
        '① '+pc(long)+' × (1 − 0.9 × '+pc(max(0,fast))+') = '+pc(x)+' · ② '+pc(short)+' × 11 ÷ 7 = '+pc(y)+' · 작은 값 '+pc(min(x,y)),
        '두 변동성 중 고른 값이 5.45%에 못 미쳤습니다.'],
      [t.lv15[i]<long*1.125||trend>.08,'SOXL 15일 변동성 < 250일 변동성의 1.125배 또는 SOXX 100일 거리 > 8%',
        pc(t.lv15[i])+'와 '+pc(long*1.125)+' 비교 · 거리 '+pc(trend),'단기 변동성도 높고 SOXX 100일 거리가 +8%를 넘지 않았습니다.'],
      [t.la20[i]<=.2,'SOXL 20일 거리 ≤ 20%',pc(t.la20[i]),'SOXL 20일 거리가 +20%를 넘었습니다.'],
      [t.lr1[i]>-.18,'SOXL 1일 수익률 > −18%',pc(t.lr1[i]),'SOXL 하루 수익률이 −18% 이하입니다.']
    ]))return g;
    if(group(3,regimes[3],true,[
      [trend<=.002,'SOXX 100일 거리 ≤ 0.2%',pc(trend),'SOXX 100일 거리가 +0.2%보다 높습니다.'],
      [a5>-.03,'SOXL 5일 거리 > −3%',pc(a5),'SOXL 5일 거리가 −3% 이하입니다.'],
      [z<=.02,'SOXL 5일 거리에 3일 거리와의 차이 중 2%를 더한 값 ≤ 2%',
        pc(a5)+' + 0.02 × ('+pc(t.la3[i])+' − '+pc(a5)+') = '+pc(z),'3일 거리로 보정한 5일 거리가 +2%보다 높습니다.']
    ]))return g;
    if(group(1,regimes[1],true,[
      [high>=-.14&&high<=-.0525,'−14% ≤ SOXL 10일 고점 대비 하락률 ≤ −5.25%',pc(high),'고점에서 내려온 폭이 5.25% 이상 14% 이하 범위를 벗어났습니다.'],
      [high<-.05464285714285714||mid>.05,'하락률 < −5.464285714285714% 또는 SOXX 150일 거리 > 5%',
        pc(high)+' · '+pc(mid),'추가 하락 폭 또는 SOXX 150일 거리 +5% 초과 조건을 충족하지 않았습니다.'],
      [mid>.02||mid>.02*.65&&up,'SOXX 150일 거리가 2%를 넘거나, 1.3%를 넘으면서 50일과 240일 중 하나라도 양수',caption,'SOXX 150일 거리와 두 보조 거리의 첫 조합이 맞지 않습니다.'],
      [mid>.02*2||up,'SOXX 150일 거리가 4%를 넘거나 50일과 240일 중 하나라도 양수',caption,'SOXX 150일 거리와 두 보조 거리의 두 번째 조합이 맞지 않습니다.']
    ]))return g;
    group(4,regimes[4],true,[
      [v.u>=60,'미회복 ≥ 60거래일',days(v.u),'이 장부의 미회복 기간이 60일 미만입니다.'],
      [v.lateCount<2,'장기 미회복 매수 < 2회',dec(v.lateCount)+'회','미회복 매수 횟수를 다 썼습니다.'],
      [t.lr10[i]>-.1,'SOXL 10일 수익률 > −10%',pc(t.lr10[i]),'SOXL 10일 수익률이 −10% 이하입니다.'],
      [r2>=-.2&&r2<-.03,'−20% ≤ SOXL 2일 수익률 < −3%',pc(r2),'SOXL 2일 수익률이 −20% 이상 −3% 미만 범위를 벗어났습니다.'],
      [slow<=-.02,'SOXX 240일 거리 ≤ −2%',pc(slow),'SOXX 240일 거리가 −2%보다 높습니다.']
    ]);
  }else{
    const s=v.state,age=n=>[v.age>=n,'보유 ≥ '+n+'거래일',days(v.age),n+'거래일 경과'];
    const below=(x,n,k)=>[p<x*n,'어제 종가 < '+k+'의 '+pc(n),price(p)+'와 '+price(x*n)+' 비교',k+'의 '+pc(n)+' 미만'];
    const checks=s===4?[age(8),below(v.entry,.9,'첫 매수가'),
      [p>v.entry*(1+.06),'어제 종가 > 첫 매수가의 106%',price(p)+'와 '+price(v.entry*(1+.06))+' 비교','첫 매수가의 106% 초과']]:
      s===1?[age(8),below(v.avg,1-.105,'평균 매입가'),below(v.top,1-.15,'보유 중 최고 종가'),
        [t.la5[i]>.08,'SOXL 5일 거리 > 8%',pc(t.la5[i]),'5일 거리 +8% 초과']]:
      s===2?[age(4)]:
      [age(30),below(v.avg,1-.24,'평균 매입가'),[t.la3[i]>.06&&t.xa240[i]<.025,
        'SOXL 3일 거리 > 6%이고 SOXX 240일 거리 < 2.5%',pc(t.la3[i])+' · '+pc(t.xa240[i]),'SOXL 3일 거리 +6% 초과와 SOXX 240일 거리 +2.5% 미만']];
    if(group(s,'가격을 정하지 않고 전부 팔기',false,checks)||s===4)return g;
    const count=s===2?3:2,k=s===1?1:s===2?.96:.99;
    const add=[
      [v.adds<count,'첫 매수를 합쳐 지금까지 산 횟수 < '+count+'회',dec(v.adds)+'회','살 수 있는 횟수를 채웠습니다.'],
      [p<v.avg*k*(1-1e-12),'어제 종가 < 평균 매입가의 '+pc(k),price(p)+'와 '+price(v.avg*k)+' 비교 · 경계 오차 보정 적용','추가 매수에 필요한 만큼 가격이 떨어지지 않았습니다.'],
      [v.cashOpen>.01*v.V,'현금 > 재산의 1%',money(v.cashOpen)+'와 '+money(.01*v.V)+' 비교','남은 현금이 재산의 1% 이하입니다.'],
      [v.held<v.V,'SOXL 보유액 < 재산',money(v.held)+'와 '+money(v.V)+' 비교','보유액이 재산 이상입니다.']
    ];
    if(s===1)add.unshift([v.age!==1,'첫 매수 바로 다음 거래일을 피하기',days(v.age)+' 경과','처음 산 바로 다음 거래일입니다.']);
    if(s===3)add.push([t.la5[i]<-.02,'SOXL 5일 거리 < −2%',pc(t.la5[i]),'5일 거리가 −2% 미만이 아닙니다.']);
    group(s,'더 사기',true,add);
  }
  return g;
}
