// 고점 기간 8·10·12일마다 기준, -6%, +6%를 따로 운용한다. 실제 투입 원금과 무관한 신호용 장부다.
const settings=[1,.94,1.06].map((scale,j)=>({
  scale,weak:.116,cap1:.08,cap2:.06,cap3:-.01,trendMark:1.03,volMark:.03,volCost:2,addBid:.94,addBear:.85,
  long:[250,235,265][j],short:[30,28,32][j],fast:[40,38,42][j]
}));
function guide(b,t,j,trace,window=10){
  const {n,post,start,p,lot,year,y,may,fx,ko,dl}=b,r=settings[j];
  const s={},hi=t['ld'+window],vLong=t['lv'+r.long],vShort=t['lv'+r.short],vFast=t['lv'+r.fast];
  const near=.049*(1.0714285714285714*r.scale),safe=.051*(1.0714285714285714*r.scale),trendLevel=.02*r.scale;
  for(const k of ['state','flat','exit','u','age','bid','ask','fraction'])s[k]=new Float64Array(n);
  function phase(begin,end){
    const fee=FEE, gain=new Float64Array(year[n-1]+2),due=new Float64Array(64);
    let smooth=0,clockHigh=0;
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
      peak=max(peak,V);
      if(i===begin||clockHigh<=0){clockHigh=smooth=V;unrecovered=0}
      else{
        const band=.1*min(2,max(.5,t.lv63[i]/.05));
        smooth+=(V-smooth)*2/253;
        const adjusted=V*(1-band)+smooth*band;
        clockHigh=max(clockHigh,adjusted);
        unrecovered=adjusted>=clockHigh?0:unrecovered+1;
      }
      if(i===post){
        s.flat[i]=1;
        if(trace)trace[i]={reset:true,cash,V,peak,held:0,was:0,qty:0,eq:CAPITAL,accrued:0,gross:CAPITAL,fee:0,l:0,trade:0,planned:0,lim:0,div,paid};
        continue
      }
      const flat=q===0,age=flat?0:i-since,late=unrecovered>=60;
      if(!late)lateCount=0;
      if(!flat&&age===1&&state===4)lateCount++;
      const a3=t.la3[i],a5=t.la5[i],r1=t.lr1[i],r2=t.lr2[i],r5=t.lr5[i];
      const trend=t.xa100[i],mid=t.xa150[i],slow=t.xa240[i],fast=t.xa50[i],high=hi[i];
      let bid=0,ask=0,budget=0,sell=false;
      if(flat){
        const trendOK=(mid>trendLevel||mid>trendLevel*.65&&max(fast,slow)>0)&&(mid>trendLevel*2||max(fast,slow)>0);
        const dip=high>=-.14&&high<=-near&&(high<-safe||mid>.05)&&trendOK;
        const level=t.history[i],cut=.055*(.9909090909090909*r.scale)*(1+(level>.001?max(0,min(.05,level/.055-1)):0));
        const momentum=min(vLong[i]-.75*vLong[i]*max(0,fast),vFast[i]*1.5714285714285714)>=cut&&
          (t.lv15[i]<vLong[i]*1.125||trend>.08);
        if(trend>.002&&momentum&&t.la20[i]<=.20&&r1>-.18)state=2;
        else if(trend<=.002&&a5+.025*(a3-a5)>-.03&&a5+.025*(a3-a5)<=.02)state=3;
        else if(dip)state=1;
        else if(late&&lateCount<2&&t.lr10[i]>-.1&&r2>=-.2&&r2<-.03&&slow<=-.02)state=4;
        else state=0;
        switch(state){
          case 1:
            bid=prev*min(1+r.cap1,r.trendMark/(1+r2));budget=V*.65;
            if(high>=-safe)bid=min(bid,prev*(1-.05));
            bid=prev*(r5<-.055?min(bid/prev,1):bid/prev);
            break;
          case 2:
            bid=prev*min(1+r.cap2,(1+r.volMark-r.volCost*vShort[i])/(1+r5));budget=V*.55;break;
          case 3:{
            const v=t.la15[i];
            bid=prev*min(1+r.cap3,(1-r.weak)/(1+v+.125*(t.la20[i]-v)));budget=V*.35;
            if(vShort[i]>=.09)bid=min(prev*(1+r.cap3),max(bid,prev*(1-.12)));
            break;
          }
          case 4:bid=prev*(1+.01);budget=V;break;
        }
      }else{
        const cost=adds===1?entry:invest/q;
        if(state===4){
          sell=true;ask=age>=8||prev<entry*(1-.1)||prev>entry*(1+.06)?0:1.25*entry;
        }else if(state===1?age>=8||prev<cost*(1-.105)||prev<top*(1-.15)||a5>.08:
                 state===2?age>=4:age>=30||prev<cost*(1-.24)||a3>.06&&(prev/cost-1>=.15||age>4)){
          sell=true;
        }else if(!(state===1&&age===1)&&adds<(state===2?3:2)&&
          prev<cost*(state===1?1:state===2?.96:.99)*(1-1e-12)&&cash>.01*V&&held<V&&(state!==3||a5<-.015)){
          bid=state===1?min(prev*(1+r.cap1),last*(1-.06)):state===2?prev*r.addBid:min(prev*(1+r.cap3),last*r.addBear);
          budget=min(V-held,2*V*(state===1?.65:state===2?.55:.35));
        }else{
          sell=true;ask=state===3?prev*(1+.1175)/(1+r1):cost*(1+.03);
        }
      }
      const draft=trace?{beforeCash,cashOpen:cash,V,held,peak,lateCount,was:q,basis,adds,entry,top,last,
        since:q?since:null,invest,avg:q?(adds===1?entry:invest/q):0,budget0:budget,bid0:bid,ask0:ask}:null;
      if(!sell&&state){
        if(state===3&&slow<0&&r5>.06)bid=min(bid,prev*(1-.06));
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
function consensus(b,t,w){
  const s=guide(b,t,0,null,w),lo=guide(b,t,1,null,w),hi=guide(b,t,2,null,w);
  s.votes=new Uint8Array(b.n);
  for(let i=b.start;i<b.n;i++){
    if(s.state[i]!==1||!s.flat[i]||s.fraction[i]<=0)continue;
    const same=a=>a.state[i]===1&&a.flat[i]===s.flat[i]&&a.fraction[i]>0;
    const n=Number(same(lo))+Number(same(hi));
    s.votes[i]=1+n;
    s.fraction[i]*=n===2?1:n===1?.7:.4;
  }
  return s;
}
function signals(b,t){
  const main=consensus(b,t,10);
  main.left=consensus(b,t,8);
  main.right=consensus(b,t,12);
  return main;
}
