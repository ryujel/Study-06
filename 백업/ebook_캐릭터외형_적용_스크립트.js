const {rest}=require('/tmp/mw/api/_lib/supabase.js');const fs=require('fs');
const {A,B}=require('/tmp/ap/data.js');const APPLY=process.argv[2]==='apply';
(async()=>{
 const stories=await rest('ebook_stories?select=*&order=id.asc&limit=100');
 const links=await rest('ebook_links?select=work_id,data&limit=100');
 if(!APPLY){fs.writeFileSync('/home/user/Study-06/백업/ebook_stories_캐릭터외형전.json',JSON.stringify(stories));fs.writeFileSync('/home/user/Study-06/백업/ebook_links_캐릭터외형전.json',JSON.stringify(links))}
 // 사전: word_hanja 단어(괄호 제거)
 const HJ=new Set();for(let off=0;;off+=1000){const r=await rest('word_hanja?select=word&order=word.asc&limit=1000&offset='+off);r.forEach(x=>{HJ.add(x.word);HJ.add(x.word.replace(/\([^)]*\)\s*$/,''))});if(r.length<1000)break}
 const PART=['에서','으로','이라고','이','가','을','를','은','는','와','과','의','도','에','로','만','나','고','며'];
 const tag=ko=>{const out=[],seen=new Set();(ko.match(/[가-힣]+/g)||[]).forEach(t=>{const c=[t];for(const p of PART)if(t.length>p.length&&t.endsWith(p))c.push(t.slice(0,-p.length));for(const w of c)if(HJ.has(w)&&!seen.has(w)){seen.add(w);out.push({word:w,surface:w});break}});return out};
 const rep={};let nrows=0;
 for(const s of stories){const id=s.id,p=s.pages[0],en=p.translations.en,ss=en.storySentences;
  const starts=[];ss.forEach((x,i)=>{if(x[0].includes(' — '))starts.push(i)});
  const groups=starts.map((a,k)=>ss.slice(a,k+1<starts.length?starts[k+1]:ss.length).map(x=>[x[0],x[1]]));
  if(groups.length!==p.story.length){console.log('GROUP MISMATCH',id,groups.length,p.story.length);continue}
  const old=[],neu=[];let ok=true;
  if(B[id]){const L=B[id];let ai=0;groups.forEach((g,gi)=>{const k=g.findIndex(r=>/^외형·설정/.test(r[0]));if(k<0)return;const nw=L[ai++];if(!nw){ok=false;return}old.push(g[k][0]);g.splice(k,1,...nw)});if(ai!==L.length)ok=false}
  else if(id==='10002'){groups.forEach((g,gi)=>{old.push(g[1][0]);g.splice(1,1,...A[id].appearanceRows[gi])})}
  else{groups.forEach((g,gi)=>{old.push(g[0][0]);g.splice(0,1,...A[id].rows[gi])})}
  if(!ok){console.log('COUNT MISMATCH',id);continue}
  const flat=[].concat(...groups);p.translations.en.storySentences=flat;
  p.story=groups.map(g=>g.map(r=>r[0]).join(' '));p.translations.en.story=groups.map(g=>g.map(r=>r[1]).join(' '));
  rep[id]={old,flat:flat.map(x=>x[0])};nrows+=old.length;
 }
 // 연결(단어·문법): 바뀐 문장은 새 문장에서 단어만 다시 붙인다(문법은 비움)
 let lk=0;const newLinks=[];
 for(const L of links){const r=rep[L.work_id];if(!r)continue;const pid=L.work_id+'-00',arr=(L.data.pages||{})[pid];if(!arr)continue;
  const oldSet=new Set(r.old);const oldHdr=new Set();
  // 10001/10002/10003: 바뀐 원래 행 + 새 행
  const keepKo=new Set(r.flat);const out=[];const byKo=new Map(arr.map(e=>[e.ko,e]));
  r.flat.forEach(ko=>{const e=byKo.get(ko);if(e)out.push(e);else{out.push({ko,gram:[],words:tag(ko)});lk++}});
  L.data.pages[pid]=out;newLinks.push(L)}
 console.log('외형 문장 교체',nrows,'| 연결 새로 태그한 문장',lk);
 const s2=stories.find(x=>x.id==='10002').pages[0].translations.en.storySentences.slice(0,8).map(x=>x[0]);console.log(s2.join('\n'));
 const l19=newLinks.find(x=>x.work_id==='10019').data.pages['10019-00'].slice(0,4);console.log(JSON.stringify(l19).slice(0,500));
 fs.writeFileSync('/tmp/ap/new_stories.json',JSON.stringify(stories.filter(s=>rep[s.id])));fs.writeFileSync('/tmp/ap/new_links.json',JSON.stringify(newLinks));
 if(APPLY){for(const s of stories.filter(s=>rep[s.id]))await rest('ebook_stories?id=eq.'+s.id,{method:'PATCH',headers:{Prefer:'return=minimal'},body:{pages:s.pages,updated_at:new Date().toISOString()}});
  for(const L of newLinks)await rest('ebook_links?work_id=eq.'+L.work_id,{method:'PATCH',headers:{Prefer:'return=minimal'},body:{data:L.data,updated_at:new Date().toISOString()}});console.log('applied')}
})().catch(e=>console.log('ERR',e.message,e.stack&&e.stack.split('\n')[1]));
