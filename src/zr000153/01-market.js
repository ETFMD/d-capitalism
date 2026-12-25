// ZR000153 · 가격과 환율은 공통 자료를 사용한다. 매매 기간을 바꾸어도 신호용 지표는 이전 기록에서 이어진다.
const {abs,min,max,ceil,floor,sqrt}=Math;
const dateOf=n=>new Date(n*86400000).toISOString().slice(0,10);
const STAMP='2010-03-11', FIRST='1996-01-02', ONE='2001-07-13';
const RATE=.22, DED=2500000, FEE=.001, SEC=.0000206, CAPITAL=1000000;
const lotL=d=>d<STAMP?0:d<'2015-05-20'?60:d<'2021-03-02'?15:1;
const lotX=d=>d<ONE?0:d<'2024-03-07'?9:d<'2026-11-05'?3:1;
const actual=(c,u)=>u?Math.round(c*u*100)/100/u:c;
const tick=(c,u)=>u?floor(c*u*100+.5)*.01/u:c;
const qty=(q,u)=>u?u*floor(q/u):q;
const tax=a=>max(0,a-DED)*RATE;

function dataFor(series,F){
  const L=series.soxl,X=series.soxx;
  if(!F||!F.d||!F.v||!F.d.length||F.d.length!==F.v.length)throw Error('ZR000153 신호용 원/달러 환율을 받지 못했습니다. 잠시 뒤 다시 계산해 주세요.');
  if(!L||!X||L.d[0]!==STAMP||X.d[0]!==ONE)throw Error('SOXL·SOXX 상장 첫날 자료가 없습니다.');
  for(const h of [L,X]){
    if(h.c.length!==h.d.length||!h.dv||h.dv.length!==h.d.length)throw Error('일봉 길이가 다릅니다.');
    for(let i=0;i<h.d.length;i++){
      if(!(Number.isFinite(h.c[i])&&h.c[i]>0&&Number.isFinite(h.dv[i])&&h.dv[i]>=0)||i>0&&h.d[i]<=h.d[i-1])
        throw Error(h.d[i]+' 가격·분배금 또는 거래일 순서를 확인해 주세요.');
    }
  }
  for(let i=0;i<F.d.length;i++)if(!(F.v[i]>0&&Number.isFinite(F.v[i]))||i&&F.d[i]<=F.d[i-1])throw Error('환율 자료를 확인해 주세요.');
  let nday=warmup.d0;
  const d=[dateOf(nday)];
  for(const step of warmup.dd)d.push(dateOf(nday+=+step));
  const firstX=d.length, sep=X.d.indexOf(STAMP), last=min(L.d.length,X.d.length-sep);
  if(sep<=0||last<2||d.length!==warmup.close.length||d.at(-1)>=ONE)throw Error('상장 전후 연결 자료를 확인해 주세요.');
  for(let i=0;i<last;i++)if(L.d[i]!==X.d[sep+i])throw Error('SOXL과 SOXX 거래일이 다릅니다. '+L.d[i]+' / '+X.d[sep+i]);
  d.push(...X.d.slice(0,sep+last));
  const post=firstX+sep,n=d.length,start=d.indexOf(FIRST);
  if(start<250||firstX<=start||post<=firstX)throw Error('신호를 계산할 과거 자료가 부족합니다.');
  const lot=d.map(lotL),lx=d.map(lotX);
  const p=new Array(n).fill(0),x=warmup.close.slice(),dl=new Array(n).fill(0),dx=new Array(n).fill(0);
  for(let i=firstX;i<n;i++){
    x[i]=actual(X.c[i-firstX],lx[i]);dx[i]=X.dv[i-firstX];
    if(i>=post){p[i]=actual(L.c[i-post],lot[i]);dl[i]=L.dv[i-post]}
  }
  // 합성 수익률은 1배 총수익률의 일별 3배에서 연 10% / 252를 뺀 연구식이다.
  for(let i=post;i>0;i--){
    const m=1+3*((x[i]+dx[i])/x[i-1]-1)-.10/252;
    if(!(m>=.02))throw Error('상장 전 모형 가격을 확인해 주세요.');
    p[i-1]=p[i]/m;
  }
  // 주식분할 후 공급 자료가 소급 조정되면 한 주와 틱 환산도 동시에 갱신해야 한다.
  if(p[post]!==39.63/60||x[firstX]!==72.65/9)throw Error('분할 조정 기준이 달라졌습니다. 매매 단위와 시세 기준을 확인해 주세요.');
  let j=0;
  const fx=d.map(dt=>{
    const day=SMB.dnum(dt);
    while(j+1<F.d.length&&F.d[j+1]<=day)j++;
    if(F.d[j]>day||day-F.d[j]>14)throw Error(dt+' 부근 원/달러 환율이 비어 있습니다.');
    return F.v[j]
  });
  const kr=SMB.krTab(d,F.d,F.v),year=d.map(s=>+s.slice(0,4)-1990),y=kr.y.map(v=>v-1990);
  const may=d.map((s,i)=>i&&s.slice(5,7)==='05'&&d[i-1].slice(5,7)!=='05'),res=d.map(s=>s.slice(5,10)>='04-24'&&s.slice(5,10)<'05-01');
  const b={d,p,x,dl,dx,lot,lx,fx,ko:kr.fx,y,year,may,res,n,start,firstX,post};
  let late=L.d.at(-1)===X.d.at(-1)?'':'최근 공통 거래일까지만 계산했습니다.';
  return {d,px:{soxl:p,soxx:x},dv:{soxl:dl,soxx:dx},fx,kr,lst:{soxl:post,soxx:firstX},late,lastFX:dateOf(F.d.at(-1)),kind:'real',b};
}

// 분배락을 보정한 전일 총수익지수로 계산한다. 당일 종가와 분배락은 다음 거래일부터 지표에 들어간다.
function indicators(b){
  const {n,p,x,dl,dx}=b, L=new Float64Array(n),X=new Float64Array(n);
  L[0]=X[0]=100;
  for(let i=1;i<n;i++){L[i]=L[i-1]*(p[i]+dl[i])/p[i-1];X[i]=X[i-1]*(x[i]+dx[i])/x[i-1]}
  const out={};
  for(const key of 'xa50 xa100 xa120 xa150 xa240 xr1 ld8 ld10 ld12 la3 la5 la10 la15 la20 lv8 lv10 lv15 lv28 lv30 lv32 lv38 lv40 lv42 lv50 lv63 lv126 lv235 lv250 lv265 lr1 lr2 lr4 lr5 lr10'.split(' ')){
    const a=out[key]=new Float64Array(n),path=key[0]==='l'?L:X,op=key[1],w=+key.slice(2);
    for(let i=w+1;i<n;i++){
      let high=0,z=0,z2=0,prev=path[i-1];
      if(op==='r'){a[i]=prev/path[i-w-1]-1;continue}
      for(let j=i-w;j<i;j++){
        if(op==='a')z+=path[j];
        else if(op==='d')high=max(high,path[j]);
        else {const r=path[j]/path[j-1]-1;z+=r;z2+=r*r}
      }
      a[i]=op==='a'?prev/(z/w)-1:op==='d'?prev/high-1:sqrt(max(0,(z2-z*z/w)/w));
    }
  }
  // i일 거래의 입력은 i-1일까지다. 직전 756개 지표에 오늘 지표를 보태지 않는다.
  const baseline=out.history=new Float64Array(n);
  let sum=0;
  for(let i=2;i<n;i++){
    if(i>757)baseline[i]=sum/756;
    sum+=3*(1.2533141373155*abs(out.xr1[i]));
    if(i>757)sum-=3*(1.2533141373155*abs(out.xr1[i-756]));
  }
  return out
}
