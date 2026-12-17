# Ebook 누적 엑셀을 korlec.com DB(ebook_stories·ebook_links) 현재 상태로 갱신한다.
# 먼저 node 로 DB 를 /tmp/ebdb.json 에 내려받는다(rest('ebook_stories?select=*') + rest('ebook_links?select=*')).
import json,re,copy,os,datetime
import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
SRC='Ebook_누적엑셀_최신_2026-11-30.xlsx'
OUT='Ebook_누적엑셀_최신_2026-12-03.xlsx'
d=json.load(open('/tmp/ebdb.json',encoding='utf-8'))
st={s['id']:s for s in d['st']};lk={l['work_id']:l['data'] for l in d['lk']}
wb=openpyxl.load_workbook(SRC)
def sentences(t):
    return [x.strip() for x in re.findall(r'[^.!?。！？]+[.!?。！？]*\s*[”’"]*|[.!?。！？]+',t) if x.strip()] or [t]
def rows_of(p):
    tr=(p.get('translations') or {}).get('en') or {}
    out=[]
    if tr.get('storySentences'):
        out+=[(a,b,False) for a,b in tr['storySentences']]
    else:
        story=p.get('story') or [];single=len(story)==1
        for i,l in enumerate(story):
            ts=tr.get('story') or []
            if single:
                ss=sentences(l);out+=[(s,(ts[0] if ts and len(ss)==1 else ''),False) for s in ss]
            else: out.append((l,ts[i] if i<len(ts) else '',False))
    ds=tr.get('dialogue') or []
    for i,l in enumerate(p.get('dialogue') or []):
        out.append((l,ds[i] if i<len(ds) else '',True))
    return out
def img_name(p):
    f=p.get('image_file') or ''
    if not f and p.get('image_path'): f=os.path.basename(p['image_path'])
    return f
# ---------- 작품별·쪽별 집계 ----------
work={};pages=[]
for wid,s in st.items():
    L=(lk.get(wid) or {}).get('pages') or {}
    n_lines=n_en=n_img=wlink=gram=wlist=0
    for p in s['pages']:
        r=rows_of(p);en=sum(1 for a,b,_ in r if b)
        pl=L.get(p['id']) or []
        wl=sum(len(x.get('words') or []) for x in pl);gr=sum(len(x.get('gram') or []) for x in pl)
        wls=len((p.get('words') or [])+(p.get('imageWords') or []))
        has=bool(p.get('image_path'))
        n_lines+=len(r);n_en+=en;wlink+=wl;gram+=gr;wlist+=wls;n_img+=1 if has else 0
        pages.append([p['id'],s['title'],p.get('heading') or ('캐릭터 시트' if p['id'].endswith('-00') else ''),len(r),en,'있음' if has else '없음',p.get('image_path') or '',wls,wl,gr,len(p.get('extra_images') or [])])
    work[wid]=dict(title=s['title'],cat=s['category'],style=s.get('style'),pages=len(s['pages']),img=n_img,lines=n_lines,en=n_en,wlink=wlink,gram=gram,wlist=wlist,upd=(s.get('updated_at') or '')[:16].replace('T',' '),pub=s.get('published'),note=s.get('ai_note'),ag=s.get('ai_gram'),aw=s.get('ai_words'))
# ---------- 동화 통합 목록 ----------
ws=wb['동화 통합 목록']
hdr=[c.value for c in ws[1]]
col={h:i+1 for i,h in enumerate(hdr)}
new=['DB 쪽수','DB 이미지 있는 쪽','DB 줄 수','DB 영어번역 줄','DB 연결 단어','DB 연결 문법','DB 단어목록','DB 최종수정','공개']
base=len(hdr)
for j,h in enumerate(new):
    c=ws.cell(1,base+1+j,h);src=ws.cell(1,col['처리 결과']);c.font=copy.copy(src.font);c.fill=copy.copy(src.fill);c.alignment=copy.copy(src.alignment);c.border=copy.copy(src.border)
    ws.column_dimensions[openpyxl.utils.get_column_letter(base+1+j)].width=14
for r in range(2,ws.max_row+1):
    wid=str(ws.cell(r,1).value or '')[:5]
    if wid in work:
        w=work[wid]
        ws.cell(r,col['등록대상'],'등록완료');ws.cell(r,col['DB 등록'],'O')
        ws.cell(r,col['AI조치 문법'],'완료' if w['ag']=='done' else (w['ag'] or ''))
        ws.cell(r,col['AI조치 단어'],'완료' if w['aw']=='done' else (w['aw'] or ''))
        ws.cell(r,col['처리 결과'],w['note'] or '')
        vals=[w['pages'],f"{w['img']}/{w['pages']}",w['lines'],w['en'],w['wlink'],w['gram'],w['wlist'],w['upd'],'공개' if w['pub'] else '비공개']
        for j,v in enumerate(vals): ws.cell(r,base+1+j,v)
    else:
        for k in ('등록대상','DB 등록','AI조치 문법','AI조치 단어','처리 결과'):
            if ws.cell(r,col[k]).value: pass
# ---------- 스토리 제작 샘플 (DB 기준 재작성: 기존 이미지 프롬프트는 유지) ----------
ws=wb['스토리 제작 샘플']
h=[c.value for c in ws[1]]
old={str(ws.cell(r,1).value):[ws.cell(r,c).value for c in range(1,len(h)+1)] for r in range(2,ws.max_row+1)}
sty=[copy.copy(ws.cell(2,c)._style) for c in range(1,len(h)+1)]
ws.delete_rows(2,ws.max_row)
if '이미지 DB' not in h:
    c=ws.cell(1,len(h)+1,'이미지 DB');c.font=copy.copy(ws.cell(1,len(h)).font);c.fill=copy.copy(ws.cell(1,len(h)).fill);c.alignment=copy.copy(ws.cell(1,len(h)).alignment);c.border=copy.copy(ws.cell(1,len(h)).border)
    h.append('이미지 DB')
rr=2
for wid,s in st.items():
    for p in s['pages']:
        o=old.get(p['id'])
        head=p.get('heading') or ('캐릭터 시트' if p['id'].endswith('-00') else '')
        story=f"{s['title']} · {head}\n"+"\n".join(p.get('story') or [])
        dial="\n".join(p.get('dialogue') or [])
        iw="\n".join(p.get('imageWords') or []);sw="\n".join(p.get('words') or [])
        prompt=o[7] if o else ''
        name=img_name(p) or (o[10] if o else '')
        vals=[p['id'],s['category'],s['title'],story,dial,iw,sw,prompt,s.get('style') or '','등록완료',name,'있음' if p.get('image_path') else '없음']
        for c,v in enumerate(vals,1):
            cell=ws.cell(rr,c,v)
            if c<=len(sty): cell._style=copy.copy(sty[c-1])
        rr+=1
# ---------- 영어 번역(DB) 재작성 ----------
ws=wb['영어 번역(DB)']
sty=[copy.copy(ws.cell(2,c)._style) for c in range(1,5)]
ws.delete_rows(2,ws.max_row)
rr=2
def put(a,b,c_,d_):
    global rr
    for c,v in enumerate((a,b,c_,d_),1):
        cell=ws.cell(rr,c,v);cell._style=copy.copy(sty[c-1])
    rr+=1
for wid,s in st.items():
    for p in s['pages']:
        tr=(p.get('translations') or {}).get('en') or {}
        for ko,en,dlg in rows_of(p):
            if en: put(p['id'],'대사' if dlg else '본문',ko,en)
        for kind,k in (('문장 단어','words'),('이미지 포함 단어','imageWords')):
            ko_l=p.get(k) or [];en_l=tr.get(k) or []
            for i,ko in enumerate(ko_l):
                if i<len(en_l) and en_l[i]: put(p['id'],kind,ko.replace(' — ',' : '),en_l[i])
# ---------- 새 시트: DB 현황 ----------
for name in ('DB 현황(작품별)','DB 현황(쪽별)'):
    if name in wb.sheetnames: del wb[name]
w1=wb.create_sheet('DB 현황(작품별)',1)
H1=['작품번호','작품명','분류','그림체','쪽수','이미지 있는 쪽','줄 수','영어번역 줄','연결 단어','연결 문법','단어목록','AI조치 문법','AI조치 단어','처리 결과','공개','DB 최종수정']
w1.append(H1)
for wid,w in work.items():
    w1.append([wid,w['title'],w['cat'],w['style'],w['pages'],f"{w['img']}/{w['pages']}",w['lines'],w['en'],w['wlink'],w['gram'],w['wlist'],'완료' if w['ag']=='done' else (w['ag'] or ''),'완료' if w['aw']=='done' else (w['aw'] or ''),w['note'],'공개' if w['pub'] else '비공개',w['upd']])
tot=['합계','','','',sum(w['pages'] for w in work.values()),f"{sum(w['img'] for w in work.values())}/{sum(w['pages'] for w in work.values())}",sum(w['lines'] for w in work.values()),sum(w['en'] for w in work.values()),sum(w['wlink'] for w in work.values()),sum(w['gram'] for w in work.values()),sum(w['wlist'] for w in work.values())]
w1.append(tot)
w2=wb.create_sheet('DB 현황(쪽별)',2)
w2.append(['쪽 번호','작품명','소제목','줄 수','영어번역 줄','이미지','이미지 경로(Storage)','단어목록','연결 단어','연결 문법','추가 그림'])
for p in pages: w2.append(p)
hf=Font(bold=True,color='FFFFFF');hfill=PatternFill('solid',fgColor='203C34')
for w in (w1,w2):
    for c in w[1]: c.font=hf;c.fill=hfill;c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    w.freeze_panes='A2'
    for i,col_ in enumerate(w.columns,1):
        m=max((len(str(c.value)) if c.value is not None else 0) for c in col_)
        w.column_dimensions[openpyxl.utils.get_column_letter(i)].width=min(max(8,m*1.2+2),60)
w1.cell(w1.max_row,1).font=Font(bold=True)
# ---------- 안내 ----------
ws=wb['안내 및 근거']
ws.cell(1,2,'기준일 2026-11-29 · DB 반영 갱신 2026-12-03')
ws.append(['DB 반영 상태(2026-12-03)',f"korlec.com DB 등록 {len(work)}편 · 쪽 {sum(w['pages'] for w in work.values())} · 이미지 있는 쪽 {sum(w['img'] for w in work.values())} · 줄 {sum(w['lines'] for w in work.values())}(영어번역 {sum(w['en'] for w in work.values())}). 시트 「DB 현황(작품별/쪽별)」과 「동화 통합 목록」의 DB 열이 이 기준."])
wb.save(OUT)
print('saved',OUT,len(work),sum(w['pages'] for w in work.values()),sum(w['img'] for w in work.values()))
