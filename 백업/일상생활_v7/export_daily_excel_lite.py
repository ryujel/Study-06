# DB(ebook_stories 20000번대 = 일상생활)를 사용자가 가장 최근에 준 양식(시트: 목차 / 장면 / 변경내역)의 엑셀로 내보낸다.
#   목차: no | 영역 | 소제목        장면: no | 소제목 | 장면 | 내용 | 대화        변경내역: no | 영역 전 | 영역 후 | 소제목 전 | 소제목 후
#   변경내역 = 비교 기준(--prev 엑셀 또는 이전 DB json)과 달라진 단원만. 기준을 안 주면 헤더만 둔다.
# 사용: python3.13 export_daily_excel_lite.py <DB json> <출력 xlsx> [이전 엑셀(목차 시트)]
import sys,json,openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
db=json.load(open(sys.argv[1],encoding='utf-8'));out=sys.argv[2]
prev={}
if len(sys.argv)>3:
    for r in list(openpyxl.load_workbook(sys.argv[3],read_only=True)['목차'].iter_rows(values_only=True))[1:]:
        if r[0]: prev[r[0]]=(r[1],r[2])
wb=openpyxl.Workbook();a=wb.active;a.title='목차';b=wb.create_sheet('장면');c=wb.create_sheet('변경내역')
a.append(['no','영역','소제목']);b.append(['no','소제목','장면','내용','대화']);c.append(['no','영역 전','영역 후','소제목 전','소제목 후'])
for s in db:
    no=str(s['id'])[1:]+'-00';a.append([no,s['category'],s['title']])
    for i,p in enumerate(s['pages'],1): b.append([no,s['title'],'장면%d'%i,' '.join(p.get('story') or []),'\n'.join(p.get('dialogue') or []) or None])
    if no in prev and prev[no]!=(s['category'],s['title']): c.append([no,prev[no][0],s['category'],prev[no][1],s['title']])
hf=Font(bold=True,color='FFFFFF');fill=PatternFill('solid',fgColor='203C34')
for ws,w in ((a,[11,28,50]),(b,[11,44,10,60,60]),(c,[11,26,26,50,50])):
    for cell in ws[1]: cell.font=hf;cell.fill=fill;cell.alignment=Alignment(horizontal='center')
    for i,x in enumerate(w): ws.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width=x
    ws.freeze_panes='A2'
wb.save(out);print('saved',out,len(db),'단원',b.max_row-1,'장면','변경',c.max_row-1)
