from kiwipiepy import Kiwi
kiwi=Kiwi()
def J(stem,tag,*ends):
    return kiwi.join([(stem,tag)]+list(ends))
def tagof(word,pos):
    # Kiwi 분석으로 불규칙(-I)/규칙(-R) 여부를 알아낸다
    base='VV' if pos=='V' else 'VA'
    try:
        for t in kiwi.analyze(word)[0][0]:
            if t.tag.startswith(base) and t.form+'다'==word[-len(t.form)-1:]:
                return t.tag, word[:len(word)-len(t.form)-1], t.form
    except Exception: pass
    return base, '', word[:-1]
V_KEYS=['과','관','데','면','미','변','부','수','요','원','합','해','현','과요','관과','관미','까요','높임','니까','려고','면서','명령','명사','미요','부정','약속','연고','연서','지만','지않','진행','청유','청유합','합과','합의','해과','희망']
A_KEYS=['과','관','데','면','미','변','부','요','원','합','해','현','과요','관과','관미','높임','니까','면서','명사','미요','부정','연고','연서','지만','지않','합과','합의','해과']
def forms(word,pos):
    tag,pre,st=tagof(word,pos)
    j=lambda *e:pre+J(st,tag,*e)
    f={}
    f['원']=word
    f['과']=j(('었','EP'),('다','EF')); f['과요']=j(('었','EP'),('어요','EF')); f['합과']=j(('었','EP'),('습니다','EF')); f['해과']=j(('었','EP'),('어','EF'))
    f['합']=j(('ᆸ니다','EF')) if False else j(('습니다','EF')); f['합의']=j(('습니까','EF'))
    f['요']=j(('어요','EF')); f['해']=j(('어','EF'))
    f['면']=j(('으면','EC')); f['니까']=j(('으니까','EC')); f['면서']=j(('으면서','EC'))
    f['미']=j(('을','ETM'))+' 거다'; f['미요']=j(('을','ETM'))+' 거예요'; f['관미']=j(('을','ETM'))
    f['데']=j(('는데','EC')) if pos=='V' else j(('은데','EC'))
    f['관']=j(('는','ETM')) if pos=='V' else j(('은','ETM'))
    f['관과']=j(('었','EP'),('던','ETM'))
    f['현']=j(('는다','EF')) if pos=='V' else word
    f['부']=j(('게','EC')); f['명사']=j(('기','ETN')); f['연고']=j(('고','EC')); f['연서']=j(('어서','EC')); f['지만']=j(('지만','EC'))
    f['지않']=j(('지','EC'),('않','VX'),('다','EF'))
    f['부정']=(word[:-2]+'하지 않다' if (pos=='A' and word.endswith('하다')) else '안 '+word); f['높임']=j(('시','EP'),('다','EF'))
    f['변']=j(('게','EC'),('되','VV'),('다','EF')) if pos=='V' else J(st,tag,('어','EC'),('지','VX'),('다','EF'))
    if pos=='V':
        f['수']=j(('을','ETM'))+' 수 있다'
        f['까요']=j(('을까요','EF')); f['려고']=j(('으려고','EC')); f['명령']=j(('어라','EF')); f['약속']=j(('을게요','EF'))
        f['진행']=j(('고','EC'),('있','VX'),('다','EF')); f['청유']=j(('자','EF')); f['청유합']=j(('읍시다','EF')); f['희망']=j(('고','EC'),('싶','VX'),('다','EF'))
    return f
