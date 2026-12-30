import sys,json,re,glob
sys.path.insert(0,'/tmp/ex')
from g2p import convert
def snd(ko):
    plain=re.sub(r'[?.!,\'"]','',ko)
    pre=plain.replace('서울역','서울력').replace('별일','별릴').replace('겉옷','거돋')
    s,fl=convert(pre)
    return (s if s!=plain else None)
groups=[];idx={};pairs=0;seen=set()
for f in sorted(glob.glob('/tmp/ex/q*.txt')):
    g=None
    for ln in open(f,encoding='utf-8'):
        ln=ln.strip()
        if not ln: continue
        if ln.startswith('## '): g=ln[3:]; continue
        a,b=ln.split('>>',1)
        ak,ae=a.split('|',1);bk,be=b.split('|',1)
        key=re.sub(r'[?.!,\s]','',ak)+'>>'+re.sub(r'[?.!,\s]','',bk)
        if key in seen: continue
        seen.add(key)
        if pairs>=500: continue
        def mk(k,e):
            d={'ko':k,'en':e}; s=snd(k)
            if s: d['s']=s
            return d
        if g not in idx: idx[g]=len(groups); groups.append({'name':g,'items':[]})
        groups[idx[g]]['items'].append({'a':mk(ak,ae),'b':mk(bk,be)}); pairs+=1
print(pairs,len(groups))
uniq=set()
for g in groups:
    for it in g['items']:
        uniq.add(it['a']['ko']);uniq.add(it['b']['ko'])
print('unique expressions',len(uniq))
js="/* 일상표현 대화 500쌍(1000 표현) — 말 → 대답. s = 실제 소리(규칙으로 만든 표기, 검수 필요) */\nwindow.DAILY_EXPRESSIONS = "+json.dumps({'pairs':pairs,'count':pairs*2,'groups':groups},ensure_ascii=False,separators=(',',':'))+";\n"
open('/tmp/mw/Textbook/KorLecture/Lev1-02-04/expressions.js','w',encoding='utf-8').write(js)
json.dump(groups,open('/tmp/ex/pairs.json','w',encoding='utf-8'),ensure_ascii=False)
