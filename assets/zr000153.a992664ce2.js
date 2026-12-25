/* 자동 생성 — src/zr000153/*.js 를 이은 것 (scripts/build_pages.py [MOD]) · 직접 고치지 말고 src/zr000153/ 을 고칠 것 */
(function () {
'use strict';

/* ═══ connect.js ═══ */
/* ZR000153 관리자가 선택한 파일을 이 탭에서만 실행한다.
   공개 배포에는 승인한 파일의 지문만 둔다. PC에서 연결을 기억하는 경우에도 본문은 저장하지 않는다. */
const fingerprint='5c60474e0a41ed8cfa54c4d9a2136cf59fbff8758b0bf231347075be6479dca0';
const host=document.getElementById('zr-import'), panel=document.getElementById('zr-select');
if(!host||!panel)return;
const field=host.querySelector('input[type=file]'),remember=host.querySelector('input[type=checkbox]');
const pick=host.querySelector('#zr-pick'),again=host.querySelector('#zr-again'),forget=host.querySelector('#zr-forget');
const msg=host.querySelector('[role=status]'),direct=typeof window.showOpenFilePicker==='function'&&!!window.indexedDB;
let owner=null,handle=null,busy=false,loaded=false;
const show=text=>{msg.textContent=text;};
const ready=()=>window.dcAdmin&&window.dcAdmin.ok()&&window.dcAuth&&window.dcAuth.get()?.user?.admin===true;
async function confirmAdmin(){
  if(!ready())throw Error('로그인 정보를 확인한 뒤 다시 시도해 주세요.');
  let result;
  try{
    // 지난 로그인 정보로 먼저 화면이 열리는 경우에도 서버 주소가 준비된 뒤 확인한다.
    await window.dcAuth.ready();
    if(!window.__counterEP||!ready())throw Error();
    result=await window.dcAuth.api('GET','/auth/me');
  }
  catch(e){throw Error('관리자 권한을 확인하지 못했습니다. 로그인과 인터넷 연결을 확인해 주세요.');}
  if(!ready()||result?.user?.admin!==true||result.user.id!==window.dcAuth.get().user.id||
     (owner!==null&&owner!==result.user.id))throw Error('관리자 계정으로 다시 로그인해 주세요.');
  owner=result.user.id;
}
function localHandle(op,value){
  return new Promise((yes,no)=>{
    const req=indexedDB.open('dc-zr-local',1);
    req.onupgradeneeded=()=>req.result.createObjectStore('files');
    req.onerror=()=>no(req.error);
    req.onsuccess=()=>{
      const db=req.result;
      try{
        const tx=db.transaction('files',op==='get'?'readonly':'readwrite'),store=tx.objectStore('files'),k='owner-'+owner;
        const r=op==='put'?store.put(value,k):op==='get'?store.get(k):store.delete(k);
        tx.oncomplete=()=>{db.close();yes(r.result);};
        tx.onabort=()=>{db.close();no(tx.error);};
      }catch(e){db.close();no(e);}
    };
  });
}
function locked(v){busy=v;pick.disabled=v;again.disabled=v;field.disabled=v;remember.disabled=v;}
function fail(reason){show(reason);locked(false);panel.hidden=false;}
async function install(file,source){
  if(!file||loaded||busy)return;
  locked(true);
  try{
    if(!file.size||file.size>1024*1024)throw Error('ZR000153 전용 파일을 선택해 주세요.');
    show('관리자 권한과 파일을 확인하고 있습니다.');
    await confirmAdmin();
    const data=await file.arrayBuffer();
    const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',data)),b=>b.toString(16).padStart(2,'0')).join('');
    if(hash!==fingerprint)throw Error('파일이 다르거나 변경되었습니다. 원본 ZR000153_관리자용.zr 파일을 선택해 주세요.');
    if(source&&remember.checked){
      try{await localHandle('put',source);handle=source;}
      catch(e){handle=null;}
    }
    if(!ready()||window.dcAuth.get().user.id!==owner)throw Error('다시 로그인한 뒤 열어 주세요.');
    const script=document.createElement('script');
    script.textContent=new TextDecoder('utf-8',{fatal:true}).decode(data);
    document.head.appendChild(script);script.remove();
    if(!window.ZR000153debug)throw Error('계산 모듈을 시작하지 못했습니다. 새로고침 후 다시 시도해 주세요.');
    loaded=true;
    panel.hidden=true;
    show(source&&remember.checked&&!handle?'이 탭에 불러왔습니다. 파일 연결은 저장하지 못했습니다.':'');
    forget.hidden=!handle;
    host.hidden=!handle&&!msg.textContent;
  }catch(e){fail(e.message||'파일을 읽을 수 없습니다. 다시 선택해 주세요.');}
}
function fallback(){field.value='';field.click();}
async function choose(){
  if(busy||loaded)return;
  if(!direct||!remember.checked){fallback();return;}
  try{
    const [h]=await window.showOpenFilePicker({multiple:false,types:[{description:'ZR000153 관리자용',accept:{'application/octet-stream':['.zr']}}]});
    if(h)await install(await h.getFile(),h);
  }catch(e){if(e.name!=='AbortError'){remember.checked=false;show('이 환경에서는 파일을 직접 선택해 주세요.');fallback();}}
}
async function reconnect(userGesture){
  if(!handle||loaded||busy)return;
  try{
    const granted=await (userGesture?handle.requestPermission({mode:'read'}):handle.queryPermission({mode:'read'}));
    if(granted!=='granted'){again.hidden=false;show('연결한 파일을 다시 열려면 읽기 권한을 허용해 주세요.');return;}
    remember.checked=true;await install(await handle.getFile(),handle);
  }catch(e){fail('연결한 파일을 읽을 수 없습니다. 원본 파일을 다시 선택해 주세요.');}
}
async function begin(){
  if(loaded||busy)return;
  locked(true);
  try{await confirmAdmin();}
  catch(e){fail(e.message);return;}
  show('');locked(false);
  if(!direct)return;
  try{handle=await localHandle('get');}catch(e){return;}
  if(handle){forget.hidden=false;await reconnect(false);}
}
remember.parentElement.hidden=!direct;
pick.addEventListener('click',choose);
field.addEventListener('change',()=>install(field.files[0],null));
again.addEventListener('click',()=>reconnect(true));
forget.addEventListener('click',async()=>{
  try{await localHandle('delete');handle=null;again.hidden=forget.hidden=true;remember.checked=false;
    if(loaded){location.reload();return;}show('이 브라우저에 기억한 파일 연결을 지웠습니다.');
  }catch(e){show('연결을 지우지 못했습니다. 브라우저 저장 설정을 확인해 주세요.');}
});
function leave(){if(loaded&&(!ready()||window.dcAuth.get().user.id!==owner))location.reload();}
window.addEventListener('dc-auth',leave);
window.addEventListener('storage',e=>{if(e.key==='dc_auth'||e.key===null)leave();});
window.addEventListener('pageshow',e=>{if(e.persisted&&loaded)location.reload();});
function boot(){window.dcAdmin.when(begin);}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot,{once:true});else boot();

})();
