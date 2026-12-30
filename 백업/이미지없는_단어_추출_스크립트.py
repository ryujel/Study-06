import json,re,collections,openpyxl
from openpyxl.styles import Font,PatternFill
hj=json.load(open('/tmp/ex_hj.json'));im=set(json.load(open('/tmp/ex_im.json')));pool={x['word'] for x in json.load(open('/tmp/pool.json'))}
hjw={x['word'] for x in hj}
base=lambda w:re.sub(r'\(.*\)$','',w)
imb={base(w) for w in im};hjb={base(w) for w in hjw}|{base(p) for p in pool}
dele=set()
import os
if os.path.exists('docs/합성어_복합동사_기억.md'):   # 합성어·복합동사는 새 그림 단어로 올리지 않는다(따로 모아 둠)
    for w in re.split(r'[,\n]',open('docs/합성어_복합동사_기억.md',encoding='utf-8').read()):
        w=w.strip()
        if w and not w.startswith(('#','-')) and re.fullmatch(r'[가-힣A-Za-z0-9()]+',w): dele.add(w)
for l in open('docs/삭제단어_기억.md',encoding='utf-8'):
    m=re.match(r'^\s*[-*]\s*([^\s—:]+)\s*[—:-]',l)
    if m: dele.add(m.group(1).strip())
F=['유사어','반대어','파생어','이미지 포함 단어','예문','설명']
cnt={f:collections.Counter() for f in F};src={f:collections.defaultdict(set) for f in F}
# 어근 후보: 하다/한/히/하게 로 끝나는 말만, 어근이 2글자 이상일 때(억지로 줄이지 않는다)
def root(q):
    for suf in ('적으로','적인','적','없다','있다','없는','있는','없이','없음','있음','하게','하다','히','한'):
        if q.endswith(suf) and len(q)-len(suf)>=2:
            r=q[:-len(suf)]
            if suf in ('없다','있다','없는','있는','없이','없음','있음') and r[-1] in '아어워여': continue
            if suf in ('히','한','적','적인','적으로') and not re.search(r'[가-힣]{2,}$',r): continue
            return r
    return q
ALLTOK=set()
var=collections.defaultdict(lambda:collections.defaultdict(set))
def kindof(q,r):
    suf=q[len(r):]
    return {'적':'관','적인':'관','한':'형','적으로':'부','히':'부','하게':'부','되다':'동','없다':'형','있다':'형','없는':'관','있는':'관','없이':'부','없음':'명','있음':'명'}.get(suf)
def norm(t):
    out=[]
    for p in re.split(r'\s+',t.strip()):
        if not p: continue
        q=re.sub(r'\(.*\)$','',p);suf=p[len(q):]
        if suf: out.append(p);continue
        r0=root(q);out.append(r0)
        if r0!=q:
            k=kindof(q,r0)
            if k: var[r0][k].add(q)
    return out
def add(f,t,w):
    for u in norm(t):
        if u and u!=w and u!=root(w): cnt[f][u]+=1;src[f][u].add(w)
for x in hj:
    w=x['word']
    for t in re.split(r'\s*,\s*',x['synonyms'] or ''):add('유사어',t,w)
    for t in re.split(r'\s*,\s*',x['antonyms'] or ''):add('반대어',t,w)
    for d in (x['derived'] or []):
        if d.get('word'):add('파생어',d['word'],w)
    for t in re.split(r'\s*,\s*',x['img_words'] or ''):add('이미지 포함 단어',t,w)
# ---- 예문·설명에 나온 단어 (형태소 분석: 명사·동사·형용사·부사·관형사) ----
from kiwipiepy import Kiwi
_kw=Kiwi()
def kiwi_words(text):
    text=re.sub(r'\[\[|\]\]','',text or '')
    out=[]
    STOP={'어떤','여러','모든','이런','그런','저런','다른','아무','무슨','어느','온갖','갖은','하나','여기','거기','저기','때문','정도','사이','동안','가운데','매우','아주','너무','다시','또한','그리고','하지만'}
    for t in _kw.tokenize(text):
        tag=t.tag.split('-')[0]
        w=None
        if tag=='NNG': w=t.form
        elif tag in ('VV','VA'): w=t.form+'다'
        elif tag in ('MAG','MM'): w=t.form
        if not w or len(re.sub('다$','',w))<2 and tag in ('VV','VA') and len(w)<3: continue
        if len(w)<2 or w in STOP: continue
        if not w.endswith('다') and w[-1] in '아어워와' and len(w)<=3: continue   # 활용형 조각(좋아·즐거워)은 뺀다
        out.append(w)
    return out
def add_plain(f,t,w):
    for u in norm(t):
        if u and u!=w and re.fullmatch(r'[가-힣]+',u): cnt[f][u]+=1;src[f][u].add(w)
for x in json.load(open('/tmp/ex_sent.json')):
    for t in kiwi_words(x['ko']): add_plain('예문',t,x['word'])
for x in json.load(open('/tmp/ex_def.json')):
    for t in kiwi_words(x['ko_def']): add_plain('설명',t,x['word'])
allw=set()
for f in F: allw|=set(cnt[f])
LINKED=set(json.load(open('/tmp/linked_words2.json')))   # 이미 구성어 카드에 조합어·복합동사 등으로 붙은 말
dup=lambda t: t in im or base(t) in imb or t in dele or base(t) in dele or t in hjw or base(t) in hjb
miss=[t for t in allw if not dup(t)]
from kiwipiepy import Kiwi
_kw=Kiwi()
# ---- 조합어 분리: 조개껍데기 → 조개 + 껍데기 ----
vocab={base(w) for w in hjw}|imb|{base(p) for p in pool}
missset=set(miss)
# ---- 활용형·명사형·반복어 정리 (형태소 분석) ----
def _lemma_map(t):
    """관형사형(마른·붉은)·활용 조각(좋아·괴로워)·명사형(갚음·부름)은 기본형으로, 반복어는 버린다. 바꿀 것이 없으면 t 그대로."""
    if t.endswith('다') or not re.fullmatch(r'[가-힣]+',t): return t
    if len(t)>=3 and t.endswith('들') and t[:-1] in vocab: return t[:-1]            # 사람들·아이들 = 복수 → 사람·아이
    if len(t)>=4 and len(t)%2==0 and t[:len(t)//2]==t[len(t)//2:]: return None          # 반복어(구불구불·지글지글)는 그림 단어로 보지 않는다
    tk=_kw.tokenize(t+' 것')[:-1]        # 문맥을 붙여 분석한다(마른 것 → 마르+ㄴ)
    tags=[x.tag.split('-')[0] for x in tk]
    if len(tags)>=2 and tags[0] in ('VV','VA') and all(g.startswith('E') for g in tags[1:]):
        return tk[0].form+'다'                                                          # 마른→마르다, 붉은→붉다, 좋아→좋다
    return t
_map={}
for t in list(missset):
    m=_lemma_map(t)
    if m!=t: _map[t]=m
for t,m in _map.items():
    missset.discard(t)
    if m:
        for f in F:
            if cnt[f][t]:
                cnt[f][m]+=cnt[f][t];src[f][m]|=src[f][t]
        if not dup(m): missset.add(m)
def _is_class_term(t):
    """분류·학과 말(고양잇과·견과류·의학과)은 그림으로 만들 단어가 아니다."""
    if re.fullmatch(r'[가-힣]{2,}류',t): return True
    m=re.fullmatch(r'([가-힣]{2,}?)(잇과|과)',t)
    if m:
        stem=m.group(1)
        return stem in vocab or (stem+'이') in vocab
    return False
_class={t for t in missset if _is_class_term(t)}
# 복수 ~들 은 새 단어 목록에서 뺀다(기본 단어 카드의 복수/검색에서 처리)
_class|={t for t in missset if re.fullmatch(r'[가-힣]{2,}들',t)}
print('분류어 제외',sorted(_class))
missset-=_class
TYPO={'질판'}
missset-=TYPO
miss=list(missset)
cands=[t for t in missset if re.fullmatch(r'[가-힣]{3,}',t)]
_pre=[t for t in missset if re.fullmatch(r'[가-힣]{2,5}',t) and not t.endswith('다')]
comp={}
# 형태소 분석기가 명사 둘로 나누는 말(밀짚모자·문손잡이·공구함·보석함)과 '~고'로 이은 동사(사고팔다)만 합성어로 나눈다. 외래어·한 덩어리 말(바리스타, 핸드크림)은 나누지 않는다.
_two={}
for t in cands:
    tk=_kw.tokenize(t);tags=[x.tag.split('-')[0] for x in tk]
    if t.endswith('다'):
        if len(tk)==4 and tags[:3]==['VV','EC','VV'] and tk[1].form=='고' and tk[3].tag.startswith('E'):
            comp[t]=(tk[0].form+'다',tk[2].form+'다')
        elif t.endswith('되다') and len(t)>=3 and not t.endswith('하되다'):
            comp[t]=(t[:-2],'되다')   # 참되다·계속되다 = 참/계속 + 되다
        continue
    if len(tk)==2 and all(g=='NNG' for g in tags) and ''.join(x.form for x in tk)==t:
        _two[t]=(tk[0].form,tk[1].form)
_one=collections.Counter(p for a,b in _two.values() for p in (a,b) if len(p)==1)   # 함·통·판처럼 여러 합성어에 붙는 한 글자 말
for t in _pre:
    for p in ('참','헛','옛','풋'):
        if t.startswith(p) and len(t)>len(p) and t[len(p):] in vocab and t not in comp:
            comp[t]=(p,t[len(p):]);break
for t in cands:
    if t in comp or t in _two or t.endswith('다'): continue
    for i in range(1,len(t)):
        a,b=t[:i],t[i:]
        if a in vocab and b in vocab and ((len(a)>=2 and len(b)>=2) or a=='옛') and not t.endswith(('으로','까지','에서','부터')):
            comp[t]=(a,b);break
for t,(a,b) in _two.items():
    ok=(len(a)>=2 and len(b)>=2) or (a in vocab and b in vocab)
    if not ok:
        one=[p for p in (a,b) if len(p)==1]
        ok=bool(one) and all(_one[p]>=3 or p in vocab for p in one)
    if ok:
        SUFW={'상':'상인'}   # 보석상 → 보석 + 상인 (한 글자 접미 말은 뜻이 같은 낱말로 바꿔 보인다)
        comp[t]=(SUFW.get(a,a),SUFW.get(b,b))
BADCOMP={'참혹','헛간','꼬박꼬박','빙글빙글','오물오물','우물우물','징글징글','그때그때','차례차례','조심조심','치카치카','이쪽저쪽','바리스타','인터스쿨','소시오패스','러닝머신','고고학자','까다로운','하루빨리','가능하면'}
for t in list(comp):
    a,b=comp[t]
    if t in BADCOMP or a==b: del comp[t]
newmiss=set(miss)
compcount={}
for t,(a,b) in comp.items():
    for p in (a,b):
        if not dup(p): newmiss.add(p)
    for f in F: pass
# 분리한 조합어의 횟수는 구성어에 더한다
for f in F:
    for t,(a,b) in comp.items():
        c=cnt[f][t]
        if c:
            for p in (a,b):
                cnt[f][p]+=c;src[f][p]|=src[f][t]
miss=list(newmiss)
compOf=collections.defaultdict(list)
for t,(a,b) in comp.items():
    for p in (a,b): compOf[p].append(t)
g=collections.defaultdict(list)
for t in miss: g[re.sub(r'\((레시피|식재료)\)','',t)].append(t)
rows=[]
for k,v in g.items():
    keep=k if k in v else v[0]
    c=[sum(cnt[f][t] for t in v) for f in F];rows.append((keep,*c,sum(c)))
rows=[r for r in rows if r[0] not in comp and r[0] not in LINKED]   # 조합어는 새 그림을 만들지 않고 구성어 카드의 조합어 칸으로 연결한다
rows.sort(key=lambda r:(-r[-1],r[0]))
wb=openpyxl.Workbook();ws=wb.active;ws.title='전체 통합'
ws.append(['단어','구분','그림','관형사·형용사','부사','유사어','반대어','파생어','이미지 포함 단어','예문','설명','합계','조합어'])
def kind(w):
    if w in compOf and (w not in vocab): return '구성어','이 단어로 그림 생성 (조합어: '+', '.join(sorted(compOf[w])[:4])+(' …' if len(compOf[w])>4 else '')+')'
    return '단어','이 단어로 그림 생성'
def comps(w):
    return ', '.join(sorted(compOf[w])[:12])+(' …' if len(compOf[w])>12 else '') if w in compOf else None
for r in rows:
    k,pic=kind(r[0]);v=var.get(r[0],{})
    adj=', '.join(sorted(v.get('관',set())|v.get('형',set()))) or None
    adv=', '.join(sorted(v.get('부',set()))) or None
    ws.append([r[0],k,pic,adj,adv]+[x or None for x in r[1:]]+[comps(r[0])])
keep={r[0] for r in rows}
for f in F:
    s=wb.create_sheet(f);s.append(['단어','횟수','나온 단어(출처)'])
    for t in sorted([t for t in keep if cnt[f][t]],key=lambda t:(-cnt[f][t],t)):
        srcs=sorted(src[f][t]);s.append([t,cnt[f][t],', '.join(srcs[:30])+(' …' if len(srcs)>30 else '')])
for s in wb:
    for c in s[1]:c.font=Font(bold=True);c.fill=PatternFill('solid',fgColor='DDE8F0')
    s.freeze_panes='A2';s.column_dimensions['A'].width=22
    for col in 'BCDEFGHIJKL':s.column_dimensions[col].width=14
    if s.title=='전체 통합':
        s.column_dimensions['C'].width=34;s.column_dimensions['D'].width=24;s.column_dimensions['E'].width=22
    elif s.title!='조합어': s.column_dimensions['C'].width=90
# 조합어 시트: 구성어별로 묶어 보여 준다(조개 + 껍데기 / 돼지 + 껍데기 …)
sc=wb.create_sheet('조합어');sc.append(['조합어','구성 1','구성 2','구성 1이 DB에 있음','구성 2가 DB에 있음','합계(나온 횟수)','종류'])
for t,(a,b) in sorted(comp.items(),key=lambda kv:(kv[1][1],kv[1][0])):
    sc.append([t,a,b,'O' if a in vocab else None,'O' if b in vocab else None,sum(cnt[f][t] for f in F) or None,'복합동사' if t.endswith('다') else '복합명사'])
# 복합동사(DB 구성 동사 카드에 이미 연결된 것)도 조합어 시트에 '복합동사'로 표기한다
_cv=json.load(open('/tmp/cv_pairs.json'))
_have={sc.cell(row=i,column=1).value for i in range(2,sc.max_row+1)}
for w,cards in sorted(_cv.items()):
    if w in _have: continue
    cs=sorted(set(cards))
    sc.append([w,cs[0],cs[1] if len(cs)>1 else None,'O','O' if len(cs)>1 else None,None,'복합동사'])
for cc in sc[1]:cc.font=Font(bold=True);cc.fill=PatternFill('solid',fgColor='DDE8F0')
sc.freeze_panes='A2';sc.column_dimensions['A'].width=20
wb.save('신규단어-클로드추출-1216-V001.xlsx')
print('조합어',len(comp),list(comp.items())[:25])
print(len(rows),[(s.title,s.max_row-1) for s in wb])
n={r[0] for r in rows};print([w for w in n if re.search(r'(하다|하게|히|한)$',w)][:30])
