// word_hanja 설명 전수 검토 결과 수정(2026-12-02). 적용: NODE_USE_ENV_PROXY=1 node word_hanja_설명오류_수정.js apply
const {rest}=require('/tmp/mw/api/_lib/supabase.js');const fs=require('fs');
const FIX={
 '길다':{en_def:'to be far from one end to the other'},          // 기존: to say something that is not true
 '고름':{en:'hanbok jacket ties'},                              // 기존 en: pus (뜻풀이는 한복 끈)
 '수납':{en:'storage'},                                         // 기존 en: receipt (뜻풀이는 정리해 넣어 둠)
 '단면':{en:'one side'},                                         // 기존 en: cross-section (뜻풀이는 한쪽 면)
 '냉동기':{en:'freezer unit'},                                   // 기존 en: refrigerator
 '짚다':{en_def:'to rest a hand or cane on the ground'}          // 기존: to place fingers on something
};
(async()=>{const before=[];
 for(const w of Object.keys(FIX)){const q='word_hanja?word=eq.'+encodeURIComponent(w);const r=await rest(q+'&select=word,en,ko_def,en_def');before.push(r[0]);
  if(process.argv[2]==='apply')await rest(q,{method:'PATCH',headers:{Prefer:'return=minimal'},body:FIX[w]})}
 fs.writeFileSync('/home/user/Study-06/백업/word_hanja_설명오류_수정전.json',JSON.stringify(before,null,1));console.log(process.argv[2]==='apply'?'applied':'dry-run',before.length)})();
