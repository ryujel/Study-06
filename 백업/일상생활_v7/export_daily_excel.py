# DB(ebook_stories, 작품번호 20000번대 = 일상생활)를 사용자가 준 자료 양식(korlec_354_v2.xlsx: 목차·장면표·생성목록·수정내역·수정요약)의 엑셀로 내보낸다.
#  - 목차·장면표(no, 소제목, 장면, 내용, 이미지프롬프트)는 DB 현재 값으로 다시 쓴다. 이미지프롬프트는 DB에 없으므로 원본 엑셀에서 (no, 장면)으로 찾아 그대로 둔다.
#  - 장면표 오른쪽에 '영어번역(DB)', '그림(DB)' 열을 덧붙인다(원래 5열은 그대로).
#  - 생성목록의 '상태'는 DB에 그림이 올라와 있으면 '완료', 아니면 '대기'.
#  - 수정내역·수정요약은 원본 그대로 복사한다.
# 사용: node 로 /tmp/daily_db.json 을 만든 뒤(rest('ebook_stories?select=*&id=gte.20000&order=id')) →
#   python3.13 export_daily_excel.py <원본 korlec_354_v2.xlsx> <DB json> <출력 xlsx>
import sys,json,copy,openpyxl
src,dbf,out=sys.argv[1:4]
db=json.load(open(dbf,encoding='utf-8'))
wb=openpyxl.load_workbook(src)
# 원본 프롬프트·장면 순서
ws=wb['장면표'];prompt={}
for r in range(2,ws.max_row+1):
    prompt[(ws.cell(r,1).value,ws.cell(r,3).value)]=ws.cell(r,5).value
def rewrite(ws,rows,start,ncol):
    sty=[copy.copy(ws.cell(start,c)._style) for c in range(1,ncol+1)]
    ws.delete_rows(start,ws.max_row)
    for i,vals in enumerate(rows):
        for c,v in enumerate(vals,1):
            cell=ws.cell(start+i,c,v)
            if c<=len(sty): cell._style=copy.copy(sty[c-1])
# 목차 (헤더 4행째: None,no,영역,소제목)
toc=wb['목차']
toc_rows=[]
for s in db:
    no=str(s['id'])[1:]+'-00'
    toc_rows.append([None,no,s['category'],s['title']])
rewrite(toc,toc_rows,5,4)
# 장면표 + 생성목록
scene_rows=[];gen_rows=[];n=0
for s in db:
    no=str(s['id'])[1:]+'-00'
    for i,p in enumerate(s['pages'],1):
        tr=((p.get('translations') or {}).get('en') or {}).get('story') or []
        story=' '.join(p.get('story') or [])
        sc='장면%d'%i
        scene_rows.append([no,s['title'],sc,story,prompt.get((no,sc)),' '.join(x for x in tr if x),'있음' if p.get('image_path') else '없음'])
        n+=1
        gen_rows.append([n,no,sc,'%s_%02d.png'%(no,i),'images/%s/'%no,prompt.get((no,sc)),'완료' if p.get('image_path') else '대기',None])
ws=wb['장면표']
hdr_style=copy.copy(ws.cell(1,5)._style)
rewrite(ws,scene_rows,2,5)
for c,name in ((6,'영어번역(DB)'),(7,'그림(DB)')):
    cell=ws.cell(1,c,name);cell._style=copy.copy(hdr_style)
    ws.column_dimensions[openpyxl.utils.get_column_letter(c)].width=40 if c==6 else 12
for r in range(2,ws.max_row+1):
    for c in (6,7): ws.cell(r,c)._style=copy.copy(ws.cell(r,4)._style)
rewrite(wb['생성목록'],gen_rows,2,8)
wb.save(out)
print('saved',out,len(toc_rows),'단원',len(scene_rows),'장면','그림',sum(1 for r in scene_rows if r[6]=='있음'),'영어',sum(1 for r in scene_rows if r[5]))
