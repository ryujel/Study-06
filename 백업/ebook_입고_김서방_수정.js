// ebook_links: '입고'(창고 입고)로 잘못 붙은 "입고 있어요(입다)"를 '입다'로, 김+서방은 '김 서방' 한 단어로(없으면 word_pool 신규). 적용: node ... apply
const {rest}=require('/tmp/mw/api/_lib/supabase.js');const fs=require('fs');const APPLY=process.argv[2]==='apply';
(async()=>{const rows=await rest('ebook_links?select=work_id,data&limit=200');
 if(!APPLY)fs.writeFileSync('/home/user/Study-06/백업/ebook_links_입고김서방수정전.json',JSON.stringify(rows));
 let n1=0,n2=0;const changed=[];
 for(const r of rows){let ch=false;const pages=(r.data&&r.data.pages)||{};
  for(const k in pages)for(const e of pages[k]||[]){const ws=e.words||[];
   ws.forEach(w=>{if(w.word==='입고'&&/입고\s*(있|머리|검은|녹색|갈색|짚신|둘렀|맨|쓴|신)|을 입고|를 입고|에 입고/.test(e.ko||'')||w.word==='입고'&&/입고/.test(e.ko||'')&&!/입고(가|를|량)/.test(e.ko||'')){w.word='입다';n1++;ch=true}});
   const hasKim=ws.findIndex(w=>w.word==='김'),hasSb=ws.findIndex(w=>w.word==='서방');
   if(hasKim>=0&&hasSb>=0&&/김 서방/.test(e.ko||'')){ws[hasKim]={word:'김 서방',surface:'김 서방'};ws.splice(ws.findIndex(w=>w.word==='서방'),1);n2++;ch=true}
   // 같은 줄에서 중복 제거
   const seen=new Set();e.words=ws.filter(w=>{if(seen.has(w.word))return false;seen.add(w.word);return true})}
  if(ch)changed.push(r)}
 console.log('입고→입다',n1,'| 김 서방 합침',n2,'| 작품',changed.length);
 if(APPLY){for(const r of changed)await rest('ebook_links?work_id=eq.'+r.work_id,{method:'PATCH',headers:{Prefer:'return=minimal'},body:{data:r.data,updated_at:new Date().toISOString()}});
  const ex=await rest('word_hanja?select=word&word=eq.'+encodeURIComponent('김 서방'));if(!ex.length){const now=new Date().toISOString();await rest('word_pool?on_conflict=word',{method:'POST',headers:{Prefer:'resolution=ignore-duplicates,return=minimal'},body:[{word:'김 서방',status:'new',sources:[{reason:'이북 자막 추출(고유 호칭) 2026-12-02'}],created_at:now,updated_at:now}]})}console.log('applied')}
})().catch(e=>console.log('ERR',e.message));
