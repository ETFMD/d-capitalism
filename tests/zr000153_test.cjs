/* node tests/zr000153_test.cjs • 관리자 화면 연결, 장부 및 단기 구간 검산 */
'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
const read=f=>fs.readFileSync(path.join(root,f),'utf8');
const html=read('src/index.html'),folder=path.join(root,'src','zr000153');
const shared=html.slice(html.indexOf('var SMB = (function'),html.indexOf("if (typeof module !== 'undefined') module.exports = SMB;"));

const engine=fs.readdirSync(folder).filter(f=>f.endsWith('.js')).sort().map(f=>read('src/zr000153/'+f)).join('\n');
const {SMB,N}=new Function(shared+'\nreturn (function(){\n'+engine+'\nreturn {SMB,N:SLVRG};})();')();
const raw=JSON.parse(read('data/etfcagr.json')).series;
const dates=x=>{let n=x.d0;return [n,...x.dd.map(j=>n+=j)]};
function series(s){
  const ns=dates(s),d=ns.map(n=>new Date(n*864e5).toISOString().slice(0,10)),dv=d.map(()=>0);
  for(const [day,amt] of s.div||[]){const k=ns.indexOf(day);if(k>=0)dv[k]+=amt}
  return {d,c:s.c.slice(),dv}
}
const f=JSON.parse(read('data/usdkrw.json'));
const G={X:{soxl:series(raw.SOXL),soxx:series(raw.SOXX)},F:{d:dates(f),v:f.c.slice()}};
const D=N.getData(G,'study'),opts={mode:'real',capital:1000000,fee:.001,sec:.0000206,divTax:.15,tax:{method:'avg',kr:D.kr,fx:i=>D.fx[i]}};
assert.equal(N.prepare(D,'study').first,3992);
assert.equal(N.prepare(D,'studyPre').first,420);
assert.equal(D.d.at(-1),'2026-12-18');
assert.equal(D.lastFX,'2026-12-18');
assert.equal(D.d[3992],'2010-03-11');
assert.equal(D.d[420],'1996-01-02');
const route=JSON.parse(read('scripts/routes.json')).routes.filter(r=>r.tab==='zr000153'||r.path==='zr000153-backtest');
assert.equal(N.title(), 'SLVRG');
assert.equal(route[0].title, 'SLVRG 백테스트');
assert.ok(html.includes('SLVRG는 SOXL 레버리지를 뜻합니다.'));
assert.equal(route.length,1);assert.equal(route[0].admin,true);assert.equal(route[0].short,'SLVRG 백테스트');
assert.ok(html.includes('#page-zr000153:not(.adm-ok)')&&html.includes("['zr000153-backtest/', 'SLVRG 백테스트']")&&html.includes('<!--MOD:zr000153-->'));
const signed=(r,k)=>(r.b.find(f=>f.k===k)?.q||0)-(r.s.find(f=>f.k===k)?.q||0);
const near=(v,y)=>assert.ok(Math.abs(v-y)<=Math.max(1e-7,Math.abs(y)*1e-12),v+' / '+y);
function verify(r,d){
  let cash=r.cap,positions={soxl:0,soxx:0},sum=0;
  for(const item of r.rows){
    cash+=item.div-item.tax;
    for(const k of ['soxl','soxx']){
      const price=d.px[k][item.i],b=item.b.find(f=>f.k===k),s=item.s.find(f=>f.k===k);
      assert.ok(!b||!s);
      if(b){assert.ok(price<=b.limit*(1+1e-11));cash-=b.amt+b.fee;sum+=b.fee}
      if(s){assert.ok(!s.limit||price>=s.limit*(1-1e-11));cash+=s.amt-s.fee;sum+=s.fee}
      positions[k]+=signed(item,k);
      near(positions[k],item.sh[k]);assert.ok(item.sh[k]>=0);
    }
    near(cash,item.cash);cash=item.cash;
    near(item.cash+positions.soxl*d.px.soxl[item.i]+positions.soxx*d.px.soxx[item.i]-item.due,item.eq);
    assert.ok(item.cash>=0&&item.eq>0&&item.liq>0);
  }
  near(sum,r.fees);
}


const authCheck=engine.indexOf("await window.dcAuth.api('GET','/auth/me')");
assert.ok(authCheck>=0&&authCheck<engine.indexOf('S2PAGE({'));
assert.ok(!html.includes('id="zr-import"')&&!html.includes('id="page-nv28"'));
assert.ok(!html.includes('20거래일 넘게')&&!html.includes('MIN_GAP = 20')&&!html.includes('to - from < 20'));
for(const [from,to] of [[420,3991],[3992,8212],[420,8212],[6500,6500],[6501,6502],[8203,8212]]){
  const r=N.run(D,'zr000153',opts,from,to,true);
  assert.equal(r.n,to-from+1);
  assert.equal(r.rows.length,r.n);
  assert.ok(Number.isFinite(r.final)&&Number.isFinite(r.mdd)&&r.mdd<=0);
  assert.ok(r.maxU>=0&&r.maxU<=r.n);
  verify(r,D);
  const short=N.run(D,'zr000153',opts,from,to,false);
  near(r.final,short.final);near(r.liq,short.liq);near(r.mdd,short.mdd);
  assert.equal(r.nTrades,short.nTrades);
}
assert.throws(()=>N.run(D,'zr000153',opts,5001,5000,true));
assert.throws(()=>N.run(D,'zr000153',opts,200,201,true));
console.log('PASS · SLVRG 관리자 화면과 상장 전후 일별 장부, 하루·이틀·열흘');
