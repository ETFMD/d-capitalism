// 3개 신호용 계좌만 먼저 계산한다. 각각 1996년과 SOXL 실거래 개시일에 초기화한다.
// 기준 계좌와 주문 폭을 달리한 두 계좌가 모두 조정 매수에 동의할 때만 기본 비중을 쓴다.
const settings=[
  {weak:0.116,cap1:0.08,cap2:0.06,cap3:-0.01,trendMark:1.03,volMark:0.03,volCost:2,addBid:0.94,addBear:0.85},
  {weak:0.10092,cap1:0.0696,cap2:0.052199999999999996,cap3:-0.0087,trendMark:1.0261,volMark:0.026099999999999998,volCost:1.74,addBid:0.9478,addBear:0.8694999999999999},
  {weak:0.13107999999999997,cap1:0.0904,cap2:0.06779999999999999,cap3:-0.0113,trendMark:1.0339,volMark:0.03389999999999999,volCost:2.26,addBid:0.9321999999999999,addBear:0.8305}
];

function guide(b,t,j,trace){
  const {n,post,start,p,lot,year,y,may,fx,ko,dl}=b,r=settings[j];
  const s={};
  for(const k of ['state','flat','exit','u','age','bid','ask','fraction'])s[k]=new Float64Array(n);
  function phase(begin,end){
    const fee=FEE, gain=new Float64Array(year[n-1]+2),due=new Float64Array(64);
    let cash=CAPITAL,peak=CAPITAL,unrecovered=0,lateCount=0,waitTax=0,state=0;
    let q=0,basis=0,invest=0,top=0,last=0,entry=0,since=0,adds=0;
    for(let i=begin;i<end;i++){
      const prev=p[i-1],close=p[i],unit=lot[i],yr=year[i];
      const div=due[i&63],beforeCash=cash;
      let paid=0;
      cash+=div;due[i&63]=0;
      if(q>0&&dl[i]>0)due[(i+35)&63]+=floor(q*dl[i]*.85*100+1e-7)/100;
      if(may[i]){waitTax+=tax(gain[yr-1])/fx[i];gain[yr-1]=0}
      if(waitTax>0&&cash+1e-7>=waitTax){cash-=waitTax;paid=waitTax;waitTax=0}
      const held=q*prev,V=cash+held;
      if(i===begin||V>=peak){unrecovered=0;peak=max(peak,V)}else unrecovered++;
      if(i===post){
        s.flat[i]=1;
        if(trace)trace[i]={reset:true,cash,V,peak,held:0,was:0,qty:0,eq:CAPITAL,accrued:0,gross:CAPITAL,fee:0,l:0,trade:0,planned:0,lim:0,div,paid};
        continue
      }
      const flat=q===0,age=flat?0:i-since,late=unrecovered>=60;
      if(!late)lateCount=0;
      if(!flat&&age===1&&state===4)lateCount++;
      const a3=t.la3[i],a5=t.la5[i],r1=t.lr1[i],r2=t.lr2[i],r5=t.lr5[i];
      const trend=t.xa100[i],mid=t.xa150[i],slow=t.xa240[i],fast=t.xa50[i],high=t.ld10[i];
      let bid=0,ask=0,budget=0,sell=false;
      if(flat){
        const trendOK=(mid>.02||mid>.02*.65&&max(fast,slow)>0)&&(mid>.02*2||max(fast,slow)>0);
        const dip=high>=-.14&&high<=-.0525&&(high<-.05464285714285714||mid>.05)&&trendOK;
        const momentum=min(t.lv250[i]-.9*t.lv250[i]*max(0,fast),t.lv40[i]*1.5714285714285714)>=.0545&&
          (t.lv15[i]<t.lv250[i]*1.125||trend>.08);
        if(trend>.002&&momentum&&t.la20[i]<=.20&&r1>-.18)state=2;
        else if(trend<=.002&&a5>-.03&&a5+.02*(a3-a5)<=.02)state=3;
        else if(dip)state=1;
        else if(late&&lateCount<2&&t.lr10[i]>-.1&&r2>=-.2&&r2<-.03&&slow<=-.02)state=4;
        else state=0;
        switch(state){
          case 1:
            bid=prev*min(1+r.cap1,r.trendMark/(1+r2));budget=V*.65;
            if(high>=-.05464285714285714)bid=min(bid,prev*(1-.05));
            bid=prev*(r5<-.055?min(bid/prev,1):bid/prev);
            break;
          case 2:
            bid=prev*min(1+r.cap2,(1+r.volMark-r.volCost*t.lv30[i])/(1+r5));budget=V*.55;break;
          case 3:{
            const v=t.la15[i];
            bid=prev*min(1+r.cap3,(1-r.weak)/(1+v+.25*(min(t.la20[i],v)-v)));budget=V*.35;
            if(t.lv30[i]>=.085||t.lv50[i]>=.085)bid=min(prev*(1+r.cap3),max(bid,prev*(1-.125)));
            break;
          }
          case 4:bid=prev*(1+.01);budget=V;break;
        }
      }else{
        const cost=adds===1?entry:invest/q;
        if(state===4){
          sell=true;ask=age>=8||prev<entry*(1-.1)||prev>entry*(1+.06)?0:1.25*entry;
        }else if(state===1?age>=8||prev<cost*(1-.105)||prev<top*(1-.15)||a5>.08:
                 state===2?age>=4:age>=30||prev<cost*(1-.24)||a3>.06&&slow<.025){
          sell=true;
        }else if(!(state===1&&age===1)&&adds<(state===2?3:2)&&
          prev<cost*(state===1?1:state===2?.96:.99)*(1-1e-12)&&cash>.01*V&&held<V&&(state!==3||a5<-.02)){
          bid=state===1?min(prev*(1+r.cap1),last*(1-.06)):state===2?prev*r.addBid:min(prev*(1+r.cap3),last*r.addBear);
          budget=min(V-held,2*V*(state===1?.65:state===2?.55:.35));
        }else{
          sell=true;ask=state===3?prev*(1+.1175)/(1+r1):cost*(1+.03);
        }
      }
      const draft=trace?{beforeCash,cashOpen:cash,V,held,peak,lateCount,was:q,basis,adds,entry,top,last,
        since:q?since:null,invest,avg:q?(adds===1?entry:invest/q):0,budget0:budget,bid0:bid,ask0:ask}:null;
      if(!sell&&state){
        if(state===3&&slow<-.15&&r5>0)bid=min(bid,prev*(1-.06));
        if(state!==4)budget=max(0,min(budget,V*min(1,.09/max(.002,t.lv50[i]))-held));
        if(trace)draft.capped=budget;
        if(late&&r2<-.08){budget=max(0,min(budget*1.3,V-held));bid=min(bid*1.01,prev*1.15)}
        if(budget>0)budget=V*(budget/V);
      }
      if(trace){draft.preTick=bid||ask;draft.unpaid=waitTax}
      if(i>=post){
        if(bid>0)bid*=1-(flat?.0005:.001);
        if(ask>0)ask*=1-.0005-(ask<=prev?.002:0);
      }
      s.state[i]=state;s.flat[i]=+flat;s.exit[i]=+sell;s.u[i]=unrecovered;s.age[i]=age;
      s.bid[i]=bid;s.ask[i]=ask;s.fraction[i]=budget/V;
      // 위 신호를 먼저 확정한 뒤 당일 종가로 신호용 계좌만 갱신한다.
      let fill=0,order=0,lim=0;
      if(waitTax>0){
        const need=max(0,waitTax-cash)/(prev*(1-fee-SEC));
        const wanted=sell&&ask===0?q:min(q,unit?ceil(need/unit-1e-11)*unit:need);
        const share=wanted>0?min(1,wanted/q*(1+(unit>0?1e-13:0))):0;
        order=fill=share>=1?-q:-qty(q*share,unit);
      }else if(sell&&q>0){
        order=-q;lim=tick(ask,unit);
        if(!ask||close>=lim*(1-1e-11))fill=-q
      }
      else if(budget>0&&bid>0&&cash>0){
        lim=tick(bid,unit);
        if(lim>0)order=qty(min(budget,cash)/(lim*(1+fee)),unit);
        if(lim>0&&close<=lim*(1+1e-11))fill=order
      }
      const planned=waitTax>0?0:budget;
      if(trace)draft.taxSale=waitTax>0;
      if(fill>0){
        if(!q){since=i;entry=top=close;adds=0}
        adds++;last=close;
        const value=close*fill,full=value*(1+fee);
        cash-=full;basis+=full*ko[i];invest+=value;q+=fill
      }else if(fill<0){
        const value=-fill*close*(1-fee-SEC),share=min(1,-fill/q);
        cash+=value;gain[y[i]]+=value*ko[i]-basis*share;
        if(-fill>=q)q=basis=invest=top=last=entry=since=adds=0;
        else {basis-=basis*share;invest*=1-share;q-=(-fill)}
      }
      if(q>0)top=max(top,close);
      if(waitTax>0&&cash+1e-7>=waitTax){cash-=waitTax;paid=waitTax;waitTax=0}
      if(abs(cash)<max(1e-8,V*1e-13))cash=0;
      if(trace){
        const accrued=waitTax+(tax(gain[yr-1])+tax(gain[yr])+tax(gain[yr+1]))/fx[i];
        const l=q*close,gross=cash+l;
        trace[i]=Object.assign(draft,{state,flat,sell,age,u:unrecovered,bid,ask,fraction:budget/V,budget,order,lim,
          div,paid,divClaim:due[(i+35)&63],unpaidEnd:waitTax,heldKR:basis,netCost:invest,
          gain0:gain[yr-1],gain1:gain[yr],gain2:gain[yr+1],trade:fill,fee:abs(fill)*close*(fill>0?fee:fee+SEC),qty:q,cash,l,gross,accrued,eq:gross-accrued,planned})
      }
    }
  }
  phase(start,post);phase(post,n);return s;
}
function signals(b,t){
  const s=guide(b,t,0),lo=guide(b,t,1),hi=guide(b,t,2);
  s.votes=new Uint8Array(b.n);
  for(let i=b.start;i<b.n;i++){
    if(s.state[i]!==1||s.fraction[i]<=0)continue;
    const same=a=>a.state[i]===1&&a.flat[i]===s.flat[i]&&a.fraction[i]>0;
    s.votes[i]=1+Number(same(lo))+Number(same(hi));
    if(s.votes[i]<3)s.fraction[i]*=.25;
  }
  return s;
}
