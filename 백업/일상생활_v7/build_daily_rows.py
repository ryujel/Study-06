# 일상생활 최종 파일(korlec_354_v2.xlsx) → ebook_stories 행(JSON). 작품번호 = '2' + 단원번호 4자리 (1033-00 → 21033).
# 쪽 번호 = 작품번호-01 ~ -NN (장면), 그림 이름 규칙 = 21033/21033-01-F01.webp (그림은 나중에 올린다).
# 사용: python3.13 build_daily_rows.py <xlsx> <out.json>
import sys,json,collections,openpyxl
wb=openpyxl.load_workbook(sys.argv[1],read_only=True)
cat={};order=[]
for r in list(wb['목차'].iter_rows(values_only=True))[4:]:
    if r[1]: cat[r[1]]=(r[2],r[3]);order.append(r[1])
units=collections.OrderedDict()
for r in list(wb['장면표'].iter_rows(values_only=True))[1:]:
    if r[0]: units.setdefault(r[0],[]).append(r)
rows=[]
for no in order:
    wid='2'+no[:4];area,title=cat[no]
    pages=[{'id':'%s-%02d'%(wid,i),'heading':'장면 %d'%i,'story':[r[3]],'dialogue':[],'imageWords':[],'words':[]} for i,r in enumerate(units.get(no,[]),1)]
    rows.append({'id':wid,'title':title,'category':area,'style':'수채화풍 생활 삽화','cover_path':'','pages':pages,'scene_count':len(pages),'sort_order':int(wid),'published':False})
json.dump(rows,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False)
print(len(rows),sum(len(r['pages']) for r in rows))
