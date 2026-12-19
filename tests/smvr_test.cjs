/* node tests/smvr_test.cjs — 기존 SMVR 모형의 고정 기간 결과와 비교. 외부 요청 없음. */
'use strict';
const fs = require('node:fs'), assert = require('node:assert/strict');
const path = require('node:path');
const base=path.resolve(__dirname,'..');
const src = fs.readFileSync(path.join(base,'src/index.html'),'utf8');
const engine = src.slice(src.indexOf('var SMB = (function'),src.indexOf("if (typeof module !== 'undefined') module.exports = SMB;"));
const smvr = src.slice(src.indexOf('var SMVR = (function'),src.indexOf('/* [/SMVR-ENG] */'));
const {SMB,V} = new Function(engine+smvr+'\nreturn {SMB,V:SMVR}')();
const read=f=>JSON.parse(fs.readFileSync(path.join(base,'data',f+'.json'),'utf8'));
function series(x){
 let i=x.d0; const d=[0,...x.dd].map(dt=>new Date((i+=dt)*864e5).toISOString().slice(0,10));
 const dv=d.map(()=>0);
 for (const [t,v] of x.div||[]) {const ix=d.indexOf(new Date(t*864e5).toISOString().slice(0,10));if(ix>=0)dv[ix]+=v;}
 return {d,c:x.c,dv};
}
const raw=read('etfcagr').series, D=SMB.fromSeries({soxl:series(raw.SOXL),soxx:series(raw.SOXX)});
const f=series(read('usdkrw')), kr=SMB.krTab(D.d,f.d,f.c);
let j=0;
const fx=D.d.map(d=>{while(j+1<f.d.length&&f.d[j+1]<=d)j++;return f.c[j]});
const opt={capital:100000,mode:'check',tax:null,fee:.0007,sec:0,divTax:0};
const a=D.d.indexOf('2010-04-01'), b=D.d.indexOf('2026-11-30');
assert.equal(V.prepare(D).first,a);

const expected = [
  [5018741.33,-.22836457676,2240417.64],
  [16595767.13,-.29913176044,5524949.01],
  [30071907.95,-.34536843326,9366253.85],
  [71750626.69,-.39431323300,19224459.41],
  [131907556.10,-.45426688739,34185846.93]
];
function near(x,y,tol=.02){assert.ok(Math.abs(x-y)<tol,x+' vs '+y);}
assert.deepEqual(V.ids,['smvr_v1','smvr_v2','smvr_v3','smvr_v4','smvr_v5']);
assert.equal(require('../scripts/routes.json').routes.find(r=>r.tab==='smvr').admin,true);
assert.ok(src.includes('#page-smvr:not(.adm-ok)'));
const start=D.d.indexOf('2011-04-01');
for(const [i,id] of V.ids.entries()){
  const r=V.run(D,id,opt,a,b,true), st=SMB.stats(r);
  near(st.fin,expected[i][0]);
  near(st.mdd,expected[i][1],1e-8);
  assert.equal(r.eq.length,4192);
  for (const method of ['avg','fifo']){
    const o={capital:100000,mode:'real',fee:.001,sec:.0000206,divTax:.15,tax:{kr,fx:k=>fx[k],method}};
    const t=V.run(D,id,o,start,b,true);
    if (method==='avg') near(t.final-t.taxDue,expected[i][2]);
    const sample=V.one(D,id,o,start,b);
    near(sample.cagr,SMB.stats(t).cagr,1e-10);
    near(sample.liq,SMB.stats(t).cagrLiq,1e-10);
    let usd=o.capital,n=0;
    for (const row of t.rows) {
      near(row.tradeEquity, usd + row.div + n*D.px.soxl[row.i], .0001);
      usd+=row.div-row.tax;
      for (const x of row.s) {usd+=x.amt-x.fee;n-=x.q;}
      for (const x of row.b) {
        assert.ok(D.px.soxl[row.i]<=x.limit);
        usd-=x.amt+x.fee;n+=x.q;
      }
      near(usd,row.cash);
      near(usd+n*D.px.soxl[row.i],row.eq);
      assert.ok(row.cash>-.001 && n>=0 && n===row.sh.soxl && row.tier<=6);
    }
    // 종가가 결정되기 전에 정한 주문 조건은 당일 가격에 영향을 받지 않는다.
    const k=b-31;
    const changed={d:D.d,px:{soxl:D.px.soxl.slice(),soxx:D.px.soxx.slice()},dv:D.dv};
    changed.px.soxl[k]*=1.5; changed.px.soxx[k]*=.8;
    assert.deepEqual(V.prepare(changed).bars[k],V.prepare(D).bars[k]);
  }
}
console.log('SMVR V1~V5 검증 완료 · 기본 모형, 실전 원장, 두 취득가 방식, 시작일별 결과, 전일 신호');
