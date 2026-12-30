const {rest}=require('/tmp/mw/api/_lib/supabase.js');const fs=require('fs');
const APPLY=process.argv[2]==='apply';
const q=w=>'"'+String(w).replace(/"/g,'')+'"';
const POS={};let HJ=null;
async function loadHJ(){if(HJ)return;HJ=new Set();let off=0;for(;;){const r=await rest('word_hanja?select=word,pos_tag&order=word.asc&limit=1000&offset='+off);r.forEach(x=>{HJ.add(x.word);HJ.add(x.word.replace(/\([^)]*\)\s*$/,''));POS[x.word]=x.pos_tag});if(r.length<1000)break;off+=1000}}
async function inDb(table,words){if(table==='word_hanja'){await loadHJ();return new Set(words.filter(w=>HJ.has(w)||HJ.has(String(w).replace(/\([^)]*\)\s*$/,''))))}const s=new Set();const u=[...new Set(words)];for(let i=0;i<u.length;i+=150){const r=await rest(table+'?select=word'+(table==='word_hanja'?',pos_tag':'')+'&word=in.('+u.slice(i,i+150).map(q).join(',')+')');r.forEach(x=>{s.add(x.word);if(x.pos_tag!==undefined)POS[x.word]=x.pos_tag})}return s}
(async()=>{
 const excl=new Set([...fs.readFileSync('/home/user/Study-06/docs/삭제단어_기억.md','utf8').matchAll(/^- (.+?) — /gm)].map(m=>m[1].trim()));
 const rows=await rest('ebook_links?select=work_id,data&limit=200');
 const ws=new Set();rows.forEach(r=>{const p=(r.data&&r.data.pages)||{};for(const k in p)for(const e of p[k]||[])for(const w of e.words||[])ws.add(w.word)});
 const bases=[...ws].filter(w=>/.{2,}하다$/.test(w)&&!/[ ]/.test(w)).map(w=>w.slice(0,-2));
 const have=await inDb('word_hanja',[...ws,...bases]);
 const map={};[...ws].forEach(w=>{if(/.{2,}하다$/.test(w)&&!/ /.test(w)&&!have.has(w)&&have.has(w.slice(0,-2))&&POS[w.slice(0,-2)]==='N'&&!['빽빽하다','이상하다'].includes(w))map[w]=w.slice(0,-2)});
 console.log('하다→명사 변환',Object.keys(map).length,JSON.stringify(map));
 let conv=0;const after=new Set();
 for(const r of rows){const p=(r.data&&r.data.pages)||{};for(const k in p)for(const e of p[k]||[]){const seen=new Set();e.words=(e.words||[]).map(w=>{if(map[w.word]){conv++;return Object.assign({},w,{word:map[w.word]})}return w}).filter(w=>{if(seen.has(w.word))return false;seen.add(w.word);return true});e.words.forEach(w=>after.add(w.word))}}
 {let off=0;for(;;){const r=await rest('video_words?select=ko&order=video_id.asc,word_id.asc&limit=1000&offset='+off);r.forEach(x=>after.add(x.ko));if(r.length<1000)break;off+=1000}}   // 유튜브 추출 단어도 같은 기준으로 신규 등록
 const aw=[...after];const have2=await inDb('word_hanja',aw);const img=await inDb('word_images',aw.filter(w=>!have2.has(w)));
 const pool=await inDb('word_pool',aw.filter(w=>!have2.has(w)));
 const cand=aw.filter(w=>!have2.has(w)&&!img.has(w)&&!excl.has(w)&&!pool.has(w)&&!/^설정$/.test(w));
 console.log('변환 태그',conv,'| 추출단어',aw.length,'| DB없음',aw.filter(w=>!have2.has(w)).length,'| 이미지있음',img.size,'| 제외단어',aw.filter(w=>excl.has(w)).length,'| 이미 풀',pool.size,'| 신규등록',cand.length);
 console.log(cand.slice(0,60).join(' '));
 if(!APPLY){fs.writeFileSync('/tmp/new_words_cand.json',JSON.stringify(cand));return}
 for(const r of rows)await rest('ebook_links?work_id=eq.'+encodeURIComponent(r.work_id),{method:'PATCH',body:{data:r.data,updated_at:new Date().toISOString()},headers:{Prefer:'return=minimal'}});
 const now=new Date().toISOString();
 await rest('word_pool?on_conflict=word',{method:'POST',headers:{Prefer:'resolution=ignore-duplicates,return=minimal'},body:cand.map(w=>({word:w,status:'new',sources:[{reason:'이북·유튜브 자막 추출(DB에 없어 신규 등록) 2026-12-02'}],created_at:now,updated_at:now}))});
 console.log('applied')
})().catch(e=>console.log('ERR',e.message));
