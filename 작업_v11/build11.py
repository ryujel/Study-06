import re,sys,copy,openpyxl
from openpyxl.styles import PatternFill
sys.path.insert(0,'/tmp/w')
from dump import *
SRC='/tmp/v10.xlsx'
OUT='/home/user/Study-06/스토리_제작_샘플_수정본_v11_2026-11-30.xlsx'
wb=openpyxl.load_workbook(SRC)
ws=wb['스토리 제작 샘플']; en=wb['영어 번역(DB)']; log=wb['수정 내역']
B=PatternFill('solid',fgColor='DDEBF7')
rowof={ws.cell(r,1).value:r for r in range(2,ws.max_row+1)}
R=load(SRC)
newrows=[]; logrows=[]
for w in range(10005,10024):
    txt=open(f'/tmp/w/en_{w}.txt',encoding='utf-8').read()
    for b in re.split(r'^=',txt,flags=re.M)[1:]:
        h,*body=b.split('\n')
        i=body.index('#W')
        e=[x for x in body[:i] if x.strip()]; wd=[x for x in body[i+1:] if x.strip()]
        t,d=lines(R[h]); assert len(e)==len(t)+len(d),h
        for k,s in enumerate(t): newrows.append((h,'본문',s,e[k]))
        for k,s in enumerate(d): newrows.append((h,'대사',s,e[len(t)+k]))
        kw=[];
        for x in wd:
            kor,eng=x.split(' | ')
            hw,mean=kor.split(' — ',1)
            ehw,emean=eng.split(' : ',1)
            kw.append(f'{hw} — {mean}')
            newrows.append((h,'문장 단어',f'{hw} : {mean}',f'{ehw} : {emean}'))
        r=rowof[h]; old=ws.cell(r,7).value
        ws.cell(r,7).value='\n'.join(kw); ws.cell(r,7).fill=B
        logrows.append((h,'G열 · 문장 단어 재추출(첫 등장 기준, 성품 문장 포함)',old or '','\n'.join(kw)))
# EN sheet rebuild
rows=[tuple(c.value for c in row) for row in en.iter_rows(min_row=2)]
keep=[r for r in rows if int(r[0][:5])<10005]
sty=[copy.copy(en.cell(2,c)._style) for c in range(1,5)]
for r in range(2,en.max_row+1):
    for c in range(1,5): en.cell(r,c).value=None
allr=keep+newrows
for i,r in enumerate(allr,2):
    for c in range(4):
        cell=en.cell(i,c+1); cell.value=r[c]; cell._style=copy.copy(sty[c])
# trim extra
if en.max_row>len(allr)+1: en.delete_rows(len(allr)+2,en.max_row-len(allr)-1)
logrows.append(('10005~10023','영어 번역(DB) 전면 재작성(본문·대사·문장 단어)','고유명사·화자 오역(Duck/turkey/squirrel 등) 다수, 10014~10023 번역 없음',f'{len(newrows)}행 새로 작성(화자명 통일·단어 행은 `영어 단어 : 영어 뜻`)'))
n=log.max_row
for i,r in enumerate(logrows,n+1):
    for c in range(4): log.cell(i,c+1).value=r[c]
wb.save(OUT)
print(len(keep),len(newrows),len(allr))
