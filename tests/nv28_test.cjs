/* node tests/nv28_test.cjs · 외부 요청 없음. 연구 원장의 일별 결과와 대조한다. */
'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const root=path.resolve(__dirname,'..');
const read=f=>fs.readFileSync(path.join(root,f),'utf8');
const html=read('src/index.html'),folder=path.join(root,'src','nv28');
const shared=html.slice(html.indexOf('var SMB = (function'),html.indexOf("if (typeof module !== 'undefined') module.exports = SMB;"));
const engine=fs.readdirSync(folder).filter(f=>f.endsWith('.js')).sort().map(f=>read('src/nv28/'+f)).join('\n');
const {SMB,N,ledgers,chapters,dayHTML,chapterHTML,bookSteps,bookExam,bookMathPage,money}=new Function(shared+'\nreturn (function(){\n'+engine+'\nreturn {SMB,N:NV28,ledgers,chapters,dayHTML,chapterHTML,bookSteps,bookExam,bookMathPage,money};})();')();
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
const route=JSON.parse(read('scripts/routes.json')).routes.filter(r=>r.tab==='nv28'||r.path==='nv28-backtest');
assert.equal(route.length,1);assert.equal(route[0].admin,true);assert.equal(route[0].short,'NV28 백테스트');
assert.ok(html.includes('#page-nv28:not(.adm-ok)')&&html.includes("['nv28-backtest/', 'NV28 백테스트']")&&html.includes('<!--MOD:nv28-->'));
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
for(const [from,to,fills,longest,digest]of [
  [420,3991,628,83,'622f4e958d2338da898085d79113cd44d6ae2ea49659a8c59881fb720022b557'],
  [3992,8212,670,85,'00ac04757223d0e3753c1cda0a19da67330324c934d4e63407f80e0bd09f215c'],
  [420,8212,1299,85,'34556293c6e9e06c38284cf020bd8f74616ddb969978983521b39a1473a54e5c']
]){
  const r=N.run(D,'nv28',opts,from,to,true);
  const result=Buffer.alloc(r.n*32);
  r.rows.forEach((row,i)=>[row.eq,row.liq,signed(row,'soxl'),signed(row,'soxx')].forEach((v,k)=>result.writeDoubleLE(v,i*32+k*8)));
  assert.equal(crypto.createHash('sha256').update(result).digest('hex'),digest);
  assert.equal(r.maxU,longest);assert.equal(r.nTrades,fills);assert.equal(r.waitDays,0);
  verify(r,D);
  if(from===3992){
    const days=r.rows.filter(w=>w.votes>0),less=days.filter(w=>w.votes<3);
    assert.equal(days.length,389);assert.equal(less.length,7);
    assert.equal(less.filter(w=>signed(w,'soxl')>0).length,3);
  }
  const a=N.one(D,'nv28',opts,from,to),s=SMB.stats(r);
  near(a.cagr,s.cagr);near(a.liq,s.cagrLiq);near(a.mdd,r.mdd);
}
for(const cap of [100,10000,100000,1000000])for(const method of [null,'fifo','avg']){
  const fee=cap===10000?.05:.0025;
  const o={...opts,capital:cap,fee,tax:method?{...opts.tax,method}:null};
  const z=N.run(D,'nv28',o,3992,8212,true);
  verify(z,D);
  if(!method)assert.equal(z.taxPaid+z.taxDue,0);
  const y=N.one(D,'nv28',o,3992,8212);
  near(y.cagr,SMB.stats(z).cagr);near(y.mdd,z.mdd);
}
// 양 종목의 당일 종가만 다르게 넣어 기준 신호와 주문 한도가 바뀌지 않는지 확인한다.
const day='2020-03-16',i=D.d.indexOf(day),a=structuredClone(G.X);
for(const k of ['soxl','soxx'])a[k].c[a[k].d.indexOf(day)]*=1.18;
const alt=N.getData({X:a,F:G.F},'study');
const prior=N.run(D,'nv28',opts,3992,i,true).rows.at(-1);
const changed=N.run(alt,'nv28',opts,3992,i,true).rows.at(-1);
assert.deepEqual(prior.ord,changed.ord);
const gap=structuredClone(G.X);
gap.soxl.d.splice(200,1);gap.soxl.c.splice(200,1);gap.soxl.dv.splice(200,1);
assert.throws(()=>N.getData({X:gap,F:G.F},'real'),/거래일/);
assert.throws(()=>N.getData({X:G.X,F:null},'real'),/환율/);
const latest=N.getData(G,'real');
assert.equal(latest.d.at(-1),[G.X.soxl.d.at(-1),G.X.soxx.d.at(-1)].sort()[0]);
assert.ok(latest.d.at(-1)>=D.d.at(-1));
console.log('NV28 검증 완료 · 세 구간의 일별 원장, 원금과 비용 12개 조합, 당일 종가 변경, 자료 누락, 관리자 등록');
// 3개 장부는 독립적으로 체결하고, 동의 비교는 내 계좌로 넘기는 신호 비율만 바꾼다.
const books=ledgers(D);
assert.equal(chapters.length,16);
assert.equal(new Set(chapters.map(ch=>ch.key)).size,16);
for(const ch of chapters)assert.ok(ch.lines.length>=6&&chapterHTML(ch).includes(ch.title));
const dayIndex=D.d.indexOf('2018-06-19'),post=N.run(D,'nv28',opts,3992,8212,true);
const L={D,R:post,from:post.from,to:post.to};
for(let i=420;i<=8212;i++){
  const cur=books.map(rows=>rows[i]),z=cur[0],s=D.core.s;
  for(const [j,r] of cur.entries()){
    const exam=bookExam(D,i,r),math=bookMathPage(D,i,r,j);
    assert.ok(!/NaN|undefined|null|Infinity|\$—|\bERROR\b/.test(math),D.d[i]+' '+j);
    if(r.reset)assert.equal(exam.length,0);
    else{
      assert.ok(math.includes('오늘 마감 평가금')&&math.includes(money(r.eq)));
      for(const group of exam)assert.equal(group.ok,group.all?group.items.every(w=>w[0]):group.items.some(w=>w[0]));
      if(r.flat){
        assert.equal(exam.find(g=>g.ok)?.state||0,r.state);
        assert.equal(exam.length,r.state?[2,3,1,4].indexOf(r.state)+1:4);
      }else{
        assert.equal(exam[0].ok,r.sell&&r.ask0===0);
        assert.equal(exam.length,exam[0].ok||r.state===4?1:2);
        assert.equal(!!exam[1]?.ok,!r.sell);
      }
      assert.ok(math.includes('체결됐나요?'));
      if(r.trade)assert.ok(math.includes('주식 값'));
      if(r.taxSale)assert.ok(math.includes('세금부터 내야 합니다'));
    }
    const steps=bookSteps(D,i,r,j).join(' ');
    assert.ok(!/NaN|undefined|null|Infinity|이유는 입니다/.test(steps));
    if(r.flat&&!r.reset)assert.equal(steps.includes('조건을 모두 통과해'),r.state!==0);
    if(r.flat&&r.state)assert.ok(steps.includes(['','상승 중 조정','고변동 상승','약세','장기 미회복'][r.state]+' 조건을 모두 통과해'));
    assert.ok(r.qty>=0&&r.eq>0);
    near(r.cash+r.qty*D.b.p[i]-r.accrued,r.eq);
    near(r.was+r.trade,r.qty);
    if(i!==420&&i!==3992)near(r.was,books[j][i-1].qty);
    if(!r.reset){
      near(r.beforeCash+r.div-r.paid-r.trade*D.b.p[i]-r.fee,r.cash);
      near(r.budget/r.V,r.fraction);
      assert.ok(r.trade===0||r.trade===r.order);
    }
  }
  const count=z.state===1&&z.fraction>0?cur.filter(c=>c.state===1&&c.flat===z.flat&&c.fraction>0).length:0;
  assert.equal(s.votes[i],count);
  assert.equal(s.fraction[i],(z.fraction||0)*(count&&count<3?.25:1));
}
assert.equal(books[0][dayIndex].fraction,.65);
assert.equal(books[2][dayIndex].flat,false);
assert.equal(D.core.s.fraction[dayIndex],.1625);
near(post.rows[dayIndex-post.from].audit.budget/post.rows[dayIndex-post.from].V,.26);
assert.equal(post.rows[dayIndex-post.from].b[0].q,524550);
for(const i of [3992,dayIndex,8212]){
  const str=dayHTML(L,i);
  assert.ok(!/NaN|undefined|null|Infinity/.test(str));
  if(i===dayIndex)assert.ok(str.includes('숫자를 넣어 계산하기')&&str.includes('23.5536%')&&str.includes('16.25%')&&str.includes('2/3 동의'));
}
console.log('NV28 설명서 · 16개 장, 7,793일에 걸친 세 가상 계좌와 하루별 판단 근거와 계산식 검증');
