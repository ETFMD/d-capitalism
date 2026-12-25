/* node tests/zr000153_test.cjs [관리자용 파일] */
'use strict';
const assert=require('node:assert/strict'), fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const root=path.resolve(__dirname,'..');
const read=f=>fs.readFileSync(path.join(root,f),'utf8');
const page=read('src/index.html'), loader=read('src/zr000153/connect.js');
const routes=JSON.parse(read('scripts/routes.json')).routes;
const hit=routes.filter(r=>r.tab==='zr000153'||r.path==='zr000153-backtest');
assert.equal(hit.length,1);
assert.equal(hit[0].admin,true);
assert.equal(hit[0].short,'ZR000153 백테스트');
assert.ok(!routes.some(r=>r.path==='nv28-backtest'||r.tab==='nv28'));
assert.ok(page.includes('#page-zr000153:not(.adm-ok)') && page.includes("['zr000153-backtest/', 'ZR000153 백테스트']"));
assert.ok(page.includes('<!--MOD:zr000153-->') && !page.includes('<!--MOD:nv28-->'));
assert.ok(!page.includes('20거래일 넘게')&&!page.includes('MIN_GAP = 20')&&!page.includes('to - from < 20'));
assert.ok(loader.includes('await window.dcAuth.ready()')&&loader.indexOf('await window.dcAuth.ready()')<loader.indexOf("api('GET','/auth/me')"));
assert.ok(loader.includes("api('GET','/auth/me')")&&loader.includes('window.dcAdmin.when'));
assert.ok(loader.indexOf('if(hash!==fingerprint)')>0&&loader.indexOf('document.head.appendChild(script)')>loader.indexOf('if(hash!==fingerprint)'));
assert.ok(!loader.includes('localStorage.')&&!loader.includes('sessionStorage.')&&!loader.includes('fetch('));
assert.deepEqual(fs.readdirSync(path.join(root,'src/zr000153')).sort(),['connect.js','reader.css']);
const pin=loader.match(/const fingerprint='([a-f0-9]{64})'/)[1];
if(process.argv[2]){
  const raw=fs.readFileSync(process.argv[2]);
  assert.equal(crypto.createHash('sha256').update(raw).digest('hex'),pin);
  new (require('node:vm').Script)(raw.toString('utf8'));
  console.log('PASS · 관리자용 파일 일치');
}
console.log('PASS · 관리자 경로와 기간 제한, 파일 확인 순서');
