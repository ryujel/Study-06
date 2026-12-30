import sys,json,re,glob
sys.path.insert(0,'/tmp/ex')
from g2p import convert
seen=set();rows=[];grp=None
for f in sorted(glob.glob('/tmp/ex/p*.txt')):
    for ln in open(f,encoding='utf-8'):
        ln=ln.strip()
        if not ln: continue
        if ln.startswith('## '): grp=ln[3:]; continue
        ko,en=ln.split('|',1)
        key=re.sub(r'[?.!,]','',ko).replace(' ','')
        if key in seen: continue
        seen.add(key); rows.append([grp,ko,en])
rows=rows[:1000]
out=[]
for g,ko,en in rows:
    plain=re.sub(r'[?.!,]','',ko)
    pre=plain.replace('서울역','서울력').replace('별일','별릴').replace('겉옷','거돋')
    snd,fl=convert(pre)
    item={'g':g,'ko':ko,'en':en}
    if snd!=plain: item['s']=snd
    if fl: item['f']=fl
    out.append(item)
json.dump(out,open('/tmp/ex/exp.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(out),sum('s' in o for o in out))
if len(sys.argv)>1:
    for i,o in enumerate(out):
        if 's' in o: print(o['ko'],'→',o['s'])
