// 기준 자료 생성 당시 거래일 배열로 확정된 지급 간격. 새 분배락은 기본 35거래일을 적용한다.
const payShift={'2006-12-21':34,'2012-09-25':33,'2024-12-17':34,'2024-12-23':34};
// ZR000153의 고객 계좌. 기본값은 연구 기준인 이동평균, 각 기간 첫날 보유 없이 시작한다.
function position(){
  return {q:0,cost:0,usd:0,est:0,entry:0,since:0,add:0,sold:0,aux:false,special:false,parts:[],period:null};
}
function fifoSell(pos,qty){
  let book=0,est=0,left=qty;
  while(left>0&&pos.parts.length){
    const part=pos.parts[0],n=min(left,part.q),w=n/part.q;
    book+=part.cost*w;est+=part.est*w;left-=n;
    if(n===part.q)pos.parts.shift();
    else{part.q-=n;part.cost*=1-w;part.est*=1-w}
  }
  if(left>max(1e-8,qty*1e-12))throw Error('선입선출 원가에 대응하는 수량 부족');
  return {book,est};
}
function prepare(D,mode){
  if(!D.core){const t=indicators(D.b);D.core={t,s:signals(D.b,t)}}
  return {first:mode==='pre'||mode==='studyPre'?D.b.start:D.b.post};
}
function run(D,id,o,a,z,detail){
  const b=D.b;
  if(id!=='zr000153'||!Number.isInteger(a)||!Number.isInteger(z)||a<b.start||z>=b.n||a>z)throw Error('ZR000153 기간을 확인해 주세요.');
  if(!D.core)prepare(D);
  const {t,s}=D.core,cap=o.capital,fee=o.fee,sec=o.sec,rate=o.divTax;
  if(!(cap>=100&&cap<=1e12&&fee>=0&&fee<=.05&&sec>=0&&sec<=.01&&rate>=0&&rate<=1))throw Error('원금·수수료 설정을 확인해 주세요.');
  const levy=o.tax?tax:()=>0,fifo=o.tax&&o.tax.method==='fifo';
  const after=amount=>amount*(1-fee-sec);
  let l=position(),x=position(),grossPeak=cap,knownPeak=cap,ug=0,cash=cap,remainDiv=0,awaiting=0,paid=0,bills=0;
  let eq=cap,liq=cap,high=cap,U=0,u=0,m=0,nTrades=0,divs=0,inDays=0,due=0,waitYear=0,waitDays=0;
  const gains=new Float64Array(b.year[z]+2),seen=new Float64Array(gains.length),queue=new Float64Array(64);
  const nav=detail?[]:null,rows=[],periods=[],taxes=[];
  for(let i=a;i<=z;i++){
    const dp=b.p[i-1],dx=b.x[i-1],px=b.p[i],xx=b.x[i],xr=b.fx[i],kr=b.ko[i],lag=b.fx[i-1],yr=b.year[i],y=b.y[i];
    const div=queue[i&63],paidBefore=paid;
    queue[i&63]=0;cash+=div;remainDiv-=div;divs+=div;
    let accrued=0;
    if(l.q>0&&b.dl[i]>0)accrued+=floor(l.q*b.dl[i]*(1-rate)*100+1e-7)/100;
    if(x.q>0&&b.dx[i]>0)accrued+=floor(x.q*b.dx[i]*(1-rate)*100+1e-7)/100;
    if(accrued>0){queue[(i+(payShift[b.d[i]]||35))&63]+=accrued;remainDiv+=accrued}
    let prior=levy(gains[yr-1]);
    if(b.may[i]){
      seen[yr-1]=0;
      if(detail&&o.tax&&gains[yr-1]!==0)taxes.push({y:yr-1+1990,tax:prior,paid:'-'});
      if(prior>0)waitYear=yr-1+1990;
      awaiting+=prior/xr;gains[yr-1]=0;prior=0
    }
    if(awaiting>0&&cash+1e-7>=awaiting){cash-=awaiting;paid+=awaiting;awaiting=0}
    // 만기 인출액은 마지막 날의 정규 주문을 대신해 직전 보유분을 모두 판 경우다.
    if(detail||i===z){
      const sale=after(l.q*px)+after(x.q*xx),real=sale*kr-l.cost-x.cost;
      const taxFinal=(prior+levy(gains[yr]+(yr===y?real:0))+levy(gains[yr+1]+(yr!==y?real:0)))/xr;
      liq=cash+sale-awaiting-taxFinal+max(0,remainDiv);
    }
    const V=cash+l.q*dp+x.q*dx;
    if(i===a||V>=grossPeak){ug=0;grossPeak=max(grossPeak,V)}else ug++;
    const reserve=(levy(seen[yr-1])+(levy(seen[yr])+levy(seen[yr+1])))*1.08/lag;
    const available=max(0,cash-reserve);
    const known=V-awaiting-(levy(seen[yr-1])+levy(seen[yr])+levy(seen[yr+1]))/lag;
    knownPeak=max(known,knownPeak);
    const draw=1-known/knownPeak;
    if(awaiting>0)waitDays++;
    const audit=detail?{grossPeak,knownPeak}:null;
    const ord=orders(b,t,s,i,a,l,x,V,available,ug,draw,awaiting,cash,reserve,fee,sec,audit);
    const q=match(ord.q,ord.price,px),qx=match(ord.qx,ord.priceX,xx);
    const tradeEquity=cash+l.q*px+x.q*xx;
    const buys=detail?[]:null,sells=detail?[]:null;
    let charges=0;
    if(q!==0||qx!==0)for(let j=0;j<2;j++){
      const amount=j===0?q:qx;if(amount===0)continue;
      const pos=j===0?l:x,price=j===0?px:xx,nominal=abs(amount)*price;
      const k=j?'soxx':'soxl',limit=j?ord.priceX:ord.price,why=j?ord.reasonX:ord.reason;
      nTrades++;
      if(amount>0){
        const total=nominal*(1+fee);
        if(pos.q===0){
          pos.since=i;pos.entry=price;pos.aux=!j&&ord.extra;pos.special=!j&&ord.relief;
          if(detail)pos.period={k,from:i,spend:0,net:0}
        }
        if(fifo)pos.parts.push({q:amount,cost:total*kr,est:total*lag});
        pos.est+=total*lag;pos.add++;cash-=total;pos.cost+=total*kr;pos.usd+=nominal;pos.q+=amount;charges+=nominal*fee;
        if(detail){pos.period.spend+=total;buys.push({k,q:amount,amt:nominal,fee:nominal*fee,limit,step:why+(pos.add>1?' 추가':'')})}
      }else{
        const share=-amount/pos.q,net=after(nominal);
        const sold=fifo?fifoSell(pos,-amount):null;
        const cost=fifo?sold.book:pos.cost*min(1,share);
        seen[y]+=net*lag-(fifo?sold.est:pos.est*share);
        pos.est=amount===-pos.q?0:fifo?pos.est-sold.est:pos.est*(1-share);
        cash+=net;gains[y]+=net*kr-cost;charges+=nominal*(fee+sec);
        if(detail){
          pos.period.net+=net;sells.push({k,q:-amount,amt:nominal,fee:nominal*(fee+sec),limit,why});
          if(-amount>=pos.q)periods.push({...pos.period,to:i,why})
        }
        if(-amount>=pos.q){if(!j)l=position();else x=position()}
        else{pos.cost-=cost;pos.usd*=1-share;pos.q-=(-amount);pos.sold++}
      }
    }
    if(awaiting>0&&cash+1e-7>=awaiting){cash-=awaiting;paid+=awaiting;awaiting=0}
    if(detail&&waitYear&&!awaiting){
      for(const item of taxes)if(item.tax>0&&item.paid==='-'&&item.y<=waitYear)item.paid=b.d[i];
      waitYear=0
    }
    bills+=charges;
    if(abs(cash)<max(1e-8,V*1e-13))cash=0;
    due=awaiting+(prior+levy(gains[yr])+levy(gains[yr+1]))/xr;
    eq=cash+l.q*px+x.q*xx-due;
    if(!(eq>0&&cash>=0&&l.q>=0&&x.q>=0&&liq>0&&Number.isFinite(eq)))throw Error('잔액 검증 실패 '+b.d[i]);
    if(eq>=high){high=eq;u=0}else{m=min(m,eq/high-1);u++;U=max(U,u)}
    if(l.q||x.q)inDays++;
    if(detail){
      nav.push(eq);
      rows.push({i,eq,liq,tradeEquity,b:buys,s:sells,cash,sh:{soxl:l.q,soxx:x.q},tax:paid-paidBefore,div,dx:accrued||null,int:0,
        due,draw:eq/high-1,fee:charges,ma:b.x[i-1]/(1+t.xa100[i]),vol:t.lv30[i],phase:regimes[s.state[i]],votes:s.votes[i],V,reserve,available,ug,known,drawBefore:draw,ord,audit})
    }
  }
  if(detail){
    for(const [pos,close] of [[l,b.p[z]],[x,b.x[z]]])if(pos.period)periods.push({...pos.period,to:z,open:true,why:'open',val:pos.q*close});
    periods.sort((a,b)=>a.from-b.from);
    if(o.tax)for(let g=b.year[z]-1;g<=b.year[z]+1;g++)if(gains[g])taxes.push({y:g+1990,tax:levy(gains[g]),paid:'-'});
  }
  return {K:{ul:'soxl',sig:'soxx',win:100},id,cap,eq:nav,rows,periods,from:a,to:z,d0:b.d[a],d1:b.d[z],n:z-a+1,
    inDays,fees:bills,divs,divPend:max(0,remainDiv),taxes,taxPaid:paid,taxDue:due,final:eq,liq,waitDays,nTrades,mdd:m,maxU:U,endU:u};
}
function one(D,id,o,s,to){
  const R=run(D,id,o,s,to,false),h=SMB.bh(D,'soxl',s,to,o.capital,o);
  const days=SMB.dnum(D.d[to])-SMB.dnum(D.d[s]);
  return {s,d:D.d[s],days,cagr:SMB.cagr(R.cap,R.final,days),liq:SMB.cagr(R.cap,R.liq,days),mdd:R.mdd,bh:h.cagr,bhN:h.net,bhMdd:h.mdd,inF:R.inDays/R.n};
}
