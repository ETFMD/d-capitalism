const regimes=['대기','상승 중 조정','고변동 상승','약세','장기 미회복'];
const initialLimit=[0,.925,.50,1,.40];

// 전일 종가와 당일 주문 전 장부만 사용한다. 가격 한도와 주문 수량을 확정한 뒤 종가와 대조한다.
function orders(b,t,s,i,a,l,x,V,available,ug,draw,awaiting,cash,reserve,fee,sec,audit){
  const dp=b.p[i-1],dx=b.x[i-1],lot=b.lot[i],lx=b.lx[i],L=l.q*dp;
  const empty=l.q===0,flat=!!s.flat[i],state=s.state[i],fraction=s.fraction[i],bid=s.bid[i];
  const bear=t.xa100[i],short=t.lv15[i],vol=t.lv30[i],trend=t.xa50[i],r4=t.lr4[i];
  let sl=0,sx=0,ask=0,bl=0,bx=0,lim=0,limx=0,extra=false,relief=false;
  let reason=regimes[state],reasonX='SOXX 대기 매수';
  if(!empty){
    if(flat){sl=1;reason='기준 계좌 청산'}
    else if(s.exit[i]){sl=1;ask=s.ask[i];reason=ask?'반등 지정가':'보유·위험 조건'}
  }
  if(fraction>0&&(empty||!flat)){
    const factor=vol<.04?(flat?1.60:.85):(flat?1.15:1);
    bl=max(0,min(V*fraction*factor,V*(r4<-.30?.65:.999)-L));
    if(flat){
      if(bid>=dp*(1+.045))bl=min(bl,V*max(.585,.02/max(.002,short)));
      else if(bid<=dp*(1-.0275))bl=min(bl,V*max(.45,.02/max(.002,short)));
    }
    lim=bid;
  }
  if(audit)Object.assign(audit,{L,heldX:x.q*dx,was:l.q,wasX:x.q,entry:l.entry,entryX:x.entry,since:l.q?l.since:null,sinceX:x.q?x.since:null,
    aux:l.aux,special:l.special,sold:l.sold,flat,base:bl,awaiting,cash});
  if(i>b.firstX){
    const near=bl>0&&lim>dp*.98,on=trend>-.02;
    if(x.q>0){
      const life=i-x.since;
      if(near||life>=12||dx<x.entry*(1-.02)||life>=2&&(!on||!empty)){
        sx=1;reasonX=near?'SOXL 매수 준비':life>=12?'보유 기한':dx<x.entry*(1-.02)?'하락 방어':'추세·보유 조건'
      }
    }else if(!near&&empty&&on&&t.xr1[i]>=-.10-1e-12&&t.xr1[i]<=1e-12){
      const room=min(V*.95,available-bl);
      if(room>.01*V){bx=room;limx=dx*(1-.04)}
    }
  }
  if(audit)audit.idle=bx;
  if(state===3&&!l.aux&&bl>0&&t.lr2[i]>=-.20&&t.lr2[i]<=-.02)bl*=1.8;
  if(audit)audit.increased=bl;
  if(l.q>0&&l.aux){
    const end=i-l.since>=3||fraction>0&&bid>dp*.99||!flat;
    sl=1;ask=end?0:l.entry*(1+.015);bl=0;reason=end?'보조 매수 종료':'보조 매수 반등'
  }else if(!l.q&&!x.q&&!sl&&!sx&&flat&&!bx&&!bl){
    const z=t.lv8[i],d=t.lr1[i];
    if(z>=.015&&z<=.12&&d>=-.35&&d<=-.05){
      const offer=min(1+.01,(1-.05-3*z)/(1+t.la15[i]));
      if(offer>=.68){bl=.6*V;lim=dp*offer;extra=true;reason='급락 보조 매수'}
    }
  }
  if(ug>=63){
    if(extra&&!l.q&&bl>0)bl=.7*V;
    else if(l.aux&&l.q>0&&flat&&!(fraction>0&&bid>dp*.99)){
      const life=i-l.since;
      if(ug>=63+life){ask=life>=3||dp<l.entry*(1-.10)?0:l.entry*(1+.06);bl=0;sl=1;reason=ask?'미회복 반등':'미회복 보조 매수 종료'}
    }
  }
  if(audit)audit.auxiliary=bl;
  const basis=l.q>0?(l.add===1?l.entry:l.usd/l.q):0;
  if(l.special){
    const done=i-l.since>=12||dp<l.entry*(1-.10)||!flat||fraction>0&&bid>dp*(1-.07)||t.la5[i]>0;
    sl=1;ask=done?0:l.entry*(1+.015);bl=0;reason=done?'회복 매수 종료':'회복 매수 반등'
  }else if(flat&&!l.q&&!x.q&&!sl&&!sx&&s.u[i]>=20&&draw>=.08&&short<=.12&&
    !(bl>0&&lim>dp*(1-.07))&&t.xa120[i]<=.05){
    const priceRate=min(1-.07,(1-.14)/(1+t.la10[i])),cashUse=min(available,V*.8);
    if(priceRate>=.5&&cashUse>=.01*V&&!(bl>0&&dp*priceRate<=lim)){
      bl=cashUse;lim=dp*priceRate;relief=true;extra=false;reason='회복 매수';
      bx=min(bx,max(0,available-cashUse))
    }
  }
  if(audit)Object.assign(audit,{recovery:bl,basis});
  if(bl>0){
    bl=max(0,min(min(available,bl),V-L));
    const bound=extra||state<1||relief ? .55:initialLimit[state],target=i-a<70?min(1,max(.2,bound)):1;
    bl=max(0,min(bl,V*target-L));
  }
  if(audit)audit.bounded=bl;
  if(state===2&&!relief&&!extra&&L>0&&bear>=.09&&bear<=8&&!l.sold&&l.since+2<=i&&dp<basis*(1-.035)&&!sl){
    bl=0;sl=.85;ask=0;reason='고변동 비중 축소'
  }
  if(bl>0&&state===3&&!relief&&!extra&&L===0){
    if(t.lv250[i]<=.04)lim=min(lim,dp*(1-.055));
    bl*=.7
  }
  if(state<=2&&vol<=.03&&L>0&&!l.sold&&l.since+1<=i&&dp<basis*(1-.02)&&!sl){
    bl=0;sl=.35;ask=0;reason='저변동 비중 축소'
  }
  if(ug>=42&&draw>=0&&!x.q&&!l.q&&!sl&&!sx&&!bl&&flat&&available>0&&bear<0&&short>=vol&&!bx){
    const price=dp*(1-.4*max(0,-r4));
    if(price>0){bl=min(available,V*.1);lim=price;extra=relief=false;reason='미회복 소액 매수'}
  }
  if(i<=b.firstX)bx=sx=0;
  if(audit)Object.assign(audit,{beforeTax:bl,xBeforeTax:bx});
  if(awaiting>0){
    let Lq=sl>=1&&!ask?l.q:0,Xq=sx>=1?x.q:0;
    let need=awaiting-cash-(Lq*dp+Xq*dx)*(1-fee-sec);
    const desired=max(0,need)/(dp*(1-fee-sec)),more=min(l.q-Lq,lot>0?ceil(desired/lot-1e-11)*lot:desired);
    need-=more*dp*(1-fee-sec);Lq+=more;
    const needX=max(0,need)/(dx*(1-fee-sec));
    Xq+=min(x.q-Xq,lx>0?ceil(needX/lx-1e-11)*lx:needX);
    sl=Lq>0?min(1,Lq/l.q*(1+(lot>0?1e-13:0))):0;
    sx=Xq>0?min(1,Xq/x.q*(1+(lx>0?1e-13:0))):0;
    bl=bx=ask=lim=limx=0;extra=relief=false;reason=reasonX='양도세 납부'
  }
  if(i===b.post&&a===b.post)bl=bx=sl=sx=0;
  if(b.res[i]&&cash<reserve&&reserve>0){bl=bx=ask=0;sl=sx=1;reason=reasonX='납세 현금 확보'}
  if(audit)Object.assign(audit,{budget:bl,budgetX:bx,offer:lim,offerX:limx,sell:sl,sellX:sx});
  if(bl>0&&sl>0||bx>0&&sx>0)throw Error('동일 종목 매수·매도 충돌');
  let left=available,q=0,qx=0,price=0,priceX=0;
  if(sl>0&&l.q>0){
    price=tick(ask,lot);q=sl>=1?-l.q:-qty(l.q*sl,lot)
  }else if(bl>0&&lim>0&&left>0){
    price=tick(lim,lot);
    if(price>0){q=qty(min(bl,left)/(price*(1+fee)),lot);left=max(0,left-q*price*(1+fee))}
  }
  if(sx>0&&x.q>0)qx=sx>=1?-x.q:-qty(x.q*sx,lx);
  else if(bx>0&&limx>0&&left>0){
    priceX=tick(limx,lx);
    if(priceX>0)qx=qty(min(bx,left)/(priceX*(1+fee)),lx)
  }
  return {q,qx,price,priceX,extra,relief,reason,reasonX};
}
function match(q,limit,close){
  if(q<0)return !limit||close>=limit*(1-1e-11)?q:0;
  return q>0&&limit&&close<=limit*(1+1e-11)?q:0;
}
