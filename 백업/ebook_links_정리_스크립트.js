const {rest}=require('/tmp/mw/api/_lib/supabase.js');const fs=require('fs');
const BAD={'긷다':['길'],'젓다':['저'],'땋다':['때'],'넣다':['내'],'듣다':['들'],'묻다':['물'],'닿다':['대'],'짓다':['지']};
const APPLY=process.argv[2]==='apply';
(async()=>{const rows=await rest('ebook_links?select=work_id,data,updated_at&limit=200');
 if(!APPLY)fs.writeFileSync('/home/user/Study-06/백업/ebook_links_정리전.json',JSON.stringify(rows));
 let removed=0,byReason={pair:0,absent:0};const out=[];
 for(const r of rows){const pages=(r.data&&r.data.pages)||{};let ch=false;
  for(const pid in pages)for(const e of pages[pid]||[]){
   const body=String(e.ko||'').replace(/^\s*[^:：\s]{1,12}\s*[:：]\s*/,'').replace(/\s+/g,'');
   const keep=(e.words||[]).filter(w=>{const wd=String(w.word).replace(/\([^)]*\)$/,'');const sf=String(w.surface||'');
     if(BAD[wd]&&BAD[wd].includes(sf)){byReason.pair++;return false}
     const stem=wd.length>1?wd.replace(/다$/,''):wd;
     const found=body.includes(wd)||body.includes(stem)||(sf&&body.includes(sf.replace(/\s+/g,'')));
     if(!found){byReason.absent++;return false}return true});
   if(keep.length!==(e.words||[]).length){removed+=(e.words||[]).length-keep.length;e.words=keep;ch=true}}
  if(ch)out.push(r)}
 console.log('removed',removed,byReason,'works',out.length);
 if(APPLY){for(const r of out){await rest('ebook_links?work_id=eq.'+encodeURIComponent(r.work_id),{method:'PATCH',body:{data:r.data,updated_at:new Date().toISOString()},headers:{Prefer:'return=minimal'}});}console.log('applied')}
})().catch(e=>console.log('ERR',e.message));
