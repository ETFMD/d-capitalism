// 규칙 전체 보기 · 키보드로 이동하거나 검색할 수 있고 원금·기간 변경 뒤에도 펼친 장을 유지한다.
function hx(v){
  return String(v).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}
const chapters=handbook.split(/^#/m).filter(Boolean).map((section,index)=>{
  const [h,...lines]=section.trim().split('\n'),[key,title,lead]=h.split('|');
  return {key,title,lead,lines,n:index+1};
});
const topics=[['today','하루 순서'],['input','전일 지표'],['books','가상 계좌 9개'],['priority','신호 고르기'],['first','처음 살 때'],['holding','더 살 때와 팔 때'],['votes','의견 비교'],['mine','내 계좌'],['soxx','SOXX'],['extra','특별 주문'],['limits','비중 조절'],['cash','세금'],['fill','체결'],['result','성적표']];
const jump=(key,label)=>'<button type="button" class="nr-jump" data-nv-open="'+hx(key)+'">'+hx(label)+'</button>';
const button=(key,label)=>'<button type="button" data-nv-action="'+hx(key)+'">'+hx(label)+'</button>';
function nvTable(headers,rows,label,cls=''){
  return '<div class="nr-scroll '+cls+'" role="region" tabindex="0" aria-label="'+hx(label)+'"><table><thead><tr>'+
    headers.map(t=>'<th scope="col">'+hx(t)+'</th>').join('')+'</tr></thead><tbody>'+rows.map(row=>
      '<tr><th scope="row">'+hx(row[0])+'</th>'+row.slice(1).map(v=>'<td>'+hx(v)+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';
}
function chapterHTML(ch){
  const {key,n,title,lead,lines}=ch;
  let page='',i=0;
  while(i<lines.length){
    const line=lines[i++],c=line[0],s=hx(line.slice(1));
    if(c===':')page+='<h4>'+s+'</h4>';
    else if(c==='=')page+='<p class="nr-eq">'+s+'</p>';
    else if(c==='>')page+='<p class="nr-demo"><b>예를 들어 볼게요</b>'+s+'</p>';
    else if(c==='-'){
      page+='<ul><li>'+s+'</li>';
      while(lines[i]?.[0]==='-')page+='<li>'+hx(lines[i++].slice(1))+'</li>';
      page+='</ul>';
    }else if(c==='|'){
      const head=line.slice(1).split('|'),data=[];
      while(lines[i]?.[0]==='|')data.push(lines[i++].slice(1).split('|'));
      page+=nvTable(head,data,title);
    }else if(line)page+='<p>'+hx(line)+'</p>';
  }
  const next=chapters[n];
  return '<details id="zr000153-ch-'+key+'" class="nr-chapter"'+(n===1?' open':'')+'><summary><span class="nr-num">'+String(n).padStart(2,'0')+'</span><span><b>'+hx(title)+'</b><small>'+hx(lead)+'</small></span></summary><div class="nr-prose">'+page+
    '<div class="nr-actions">'+jump('contents','목차로')+jump('date','날짜별 계산 보기')+(['books','compare','priority','holding','first','adjust','votes'].includes(key)?jump('math','가상 계좌 계산식'):'')+(next?jump(next.key,'다음 · '+next.title):jump('top','백테스트로'))+'</div></div></details>';
}
function contentsHTML(){
  return '<section id="zr000153-contents" tabindex="-1" aria-labelledby="zr000153-detail-title">'+
    '<div class="nr-kicker">ZR000153 · 규칙 '+chapters.length+'장</div><h2 id="zr000153-detail-title">신호부터 매수와 매도까지</h2>'+
    '<p>숫자를 직접 따라 해 보려면 날짜별 계산을 열어 두세요. 각 장에는 쉬운 설명과 실제로 쓰는 조건, 계산식이 함께 있습니다.</p>'+
    '<div class="nr-actions nr-topics">'+topics.map(([k,t])=>jump(k,t)).join('')+'</div>'+
    '<div class="nr-actions nr-tools"><label for="zr000153-search">규칙 찾기</label><input type="search" id="zr000153-search" placeholder="예) 약세, 85%, 세금" autocomplete="off">'+button('clear','지우기')+button('all','모든 장 펼치기')+button('none','모든 장 접기')+'<span id="zr000153-count" role="status"></span></div>'+
    '<div id="zr000153-sections">'+chapters.map(chapterHTML).join('')+'</div></section>';
}
function selectChapters(root,query,open){
  let count=0;
  const term=query.trim().toLowerCase().replace(/\s/g,'').replaceAll('−','-');
  for(const ch of chapters){
    const el=root.querySelector('#zr000153-ch-'+ch.key);
    el.hidden=!!term&&![ch.title,ch.lead,...ch.lines].join(' ').toLowerCase().replace(/\s/g,'').replaceAll('−','-').includes(term);
    if(!el.hidden){
      count++;
      if(open!==undefined)el.open=open;
    }
  }
  root.querySelector('#zr000153-count').textContent=count?'전체 '+chapters.length+'장 중 '+count+'장':'해당하는 장이 없습니다. 다른 낱말로 찾아보세요.';
}
