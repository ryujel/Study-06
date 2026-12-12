# DB(ebook_stories 20000번대 = 일상생활)를 사용자가 가장 최근에 준 양식의 엑셀로 내보낸다. (2026-12-06 양식: 목차+장면 합침, 그림 파일·프롬프트 포함)
#   장면: no(LifeStory-1001-00-F01) | 영역 | 소제목 | 장면 | 내용 | 대화 | 이미지파일(.webp) | 이미지프롬프트        변경내역: no | 영역 전 | 영역 후 | 소제목 전 | 소제목 후
#   이미지파일·이미지프롬프트는 DB 쪽(page.image_file / page.prompt)에 있으면 그것을, 없으면 비교 기준 엑셀에서 가져온다.
#   변경내역 = 비교 기준 엑셀과 영역·소제목이 달라진 단원(기준 없으면 헤더만).
# 사용: python3.13 export_daily_excel_lite.py <DB json> <출력 xlsx> [비교 기준 엑셀]
import sys,json,re,openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
db=json.load(open(sys.argv[1],encoding='utf-8'));out=sys.argv[2]
prev={};bprompt={}
if len(sys.argv)>3:
    bw=openpyxl.load_workbook(sys.argv[3],read_only=True)
    if '목차' in bw.sheetnames:
        for r in list(bw['목차'].iter_rows(values_only=True))[1:]:
            if r[0]: prev[r[0]]=(r[1],r[2])
    if '장면' in bw.sheetnames:
        for r in list(bw['장면'].iter_rows(values_only=True))[1:]:
            if not r[0]: continue
            m=re.match(r'LifeStory-(\d{4}-00)-F\d{2}$',str(r[0]))
            if m:
                prev.setdefault(m.group(1),(r[1],r[2]))
                if len(r)>7 and r[7]: bprompt[str(r[0])]=r[7]
wb=openpyxl.Workbook();b=wb.active;b.title='장면';c=wb.create_sheet('변경내역')
b.append(['no','영역','소제목','장면','내용','대화','이미지파일','이미지프롬프트']);c.append(['no','영역 전','영역 후','소제목 전','소제목 후'])
for s in db:
    no=str(s['id'])[1:]+'-00'
    for i,p in enumerate(s['pages'],1):
        sid='LifeStory-%s-F%02d'%(no,i)
        b.append([sid,s['category'],s['title'],'장면%d'%i,' '.join(p.get('story') or []),'\n'.join(p.get('dialogue') or []) or None,p.get('image_file') or sid+'.webp',p.get('prompt') or bprompt.get(sid)])
    if no in prev and prev[no]!=(s['category'],s['title']): c.append([no,prev[no][0],s['category'],prev[no][1],s['title']])
hf=Font(bold=True,color='FFFFFF');fill=PatternFill('solid',fgColor='203C34')
for ws,w in ((b,[24,26,44,10,60,60,30,80]),(c,[11,26,26,50,50])):
    for cell in ws[1]: cell.font=hf;cell.fill=fill;cell.alignment=Alignment(horizontal='center')
    for i,x in enumerate(w): ws.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width=x
    ws.freeze_panes='A2'
wb.save(out);print('saved',out,len(db),'단원',b.max_row-1,'장면','변경',c.max_row-1)
