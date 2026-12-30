# 간단 표준발음 변환(규칙 기반). 불확실한 경우 flag 반환.
L=['ㄱ','ㄲ','ㄴ','ㄷ','ㄸ','ㄹ','ㅁ','ㅂ','ㅃ','ㅅ','ㅆ','ㅇ','ㅈ','ㅉ','ㅊ','ㅋ','ㅌ','ㅍ','ㅎ']
V=['ㅏ','ㅐ','ㅑ','ㅒ','ㅓ','ㅔ','ㅕ','ㅖ','ㅗ','ㅘ','ㅙ','ㅚ','ㅛ','ㅜ','ㅝ','ㅞ','ㅟ','ㅠ','ㅡ','ㅢ','ㅣ']
T=['','ㄱ','ㄲ','ㄳ','ㄴ','ㄵ','ㄶ','ㄷ','ㄹ','ㄺ','ㄻ','ㄼ','ㄽ','ㄾ','ㄿ','ㅀ','ㅁ','ㅂ','ㅄ','ㅅ','ㅆ','ㅇ','ㅈ','ㅊ','ㅋ','ㅌ','ㅍ','ㅎ']
DBL={'ㄳ':('ㄱ','ㅅ'),'ㄵ':('ㄴ','ㅈ'),'ㄶ':('ㄴ','ㅎ'),'ㄺ':('ㄹ','ㄱ'),'ㄻ':('ㄹ','ㅁ'),'ㄼ':('ㄹ','ㅂ'),'ㄽ':('ㄹ','ㅅ'),'ㄾ':('ㄹ','ㅌ'),'ㄿ':('ㄹ','ㅍ'),'ㅀ':('ㄹ','ㅎ'),'ㅄ':('ㅂ','ㅅ')}
REP={'ㄲ':'ㄱ','ㅋ':'ㄱ','ㅅ':'ㄷ','ㅆ':'ㄷ','ㅈ':'ㄷ','ㅊ':'ㄷ','ㅌ':'ㄷ','ㅍ':'ㅂ'}
TENSE={'ㄱ':'ㄲ','ㄷ':'ㄸ','ㅂ':'ㅃ','ㅅ':'ㅆ','ㅈ':'ㅉ'}
ASP={'ㄱ':'ㅋ','ㄷ':'ㅌ','ㅂ':'ㅍ','ㅈ':'ㅊ'}
def dec(c):
    o=ord(c)-0xAC00
    if 0<=o<11172: return [L[o//588],V[(o%588)//28],T[o%28]]
    return None
def enc(i,m,f):
    return chr(0xAC00+L.index(i)*588+V.index(m)*28+T.index(f))
NI={'일','이야기','여행','요리','요일','야구','연습','약속'}   # ㄴ첨가 후보
def convert(text):
    flags=[]
    words=text.split(' ')
    syl=[]  # (list, wordindex)
    for wi,w in enumerate(words):
        for ch in w:
            d=dec(ch)
            if d: syl.append([d,wi])
            else: syl.append([ch,wi])
    n=len(syl)
    # 겹받침 flag
    for s,_ in syl:
        if isinstance(s,list) and s[2] in DBL: flags.append('겹받침')
    # ㄴ첨가
    for i in range(1,n):
        s=syl[i]
        if isinstance(s[0],list) and s[1]!=syl[i-1][1] and isinstance(syl[i-1][0],list) and syl[i-1][0][2]!='':
            wd=words[s[1]]
            if any(wd.startswith(k) for k in NI) and s[0][0]=='ㅇ' and s[0][1] in ('ㅣ','ㅑ','ㅕ','ㅛ','ㅠ'):
                s[0][0]='ㄴ'; flags.append('ㄴ첨가')
    # 반복 적용
    for i in range(n):
        cur=syl[i][0]
        if not isinstance(cur,list): continue
        nxt=syl[i+1][0] if i+1<n and isinstance(syl[i+1][0],list) else None
        sameword = nxt is not None and syl[i+1][1]==syl[i][1]
        f=cur[2]
        if f=='' or nxt is None:
            if f in REP: cur[2]=REP[f]
            if f in DBL and nxt is None:
                cur[2]={'ㄳ':'ㄱ','ㄵ':'ㄴ','ㄶ':'ㄴ','ㄺ':'ㄱ','ㄻ':'ㅁ','ㄼ':'ㄹ','ㄽ':'ㄹ','ㄾ':'ㄹ','ㄿ':'ㅂ','ㅀ':'ㄹ','ㅄ':'ㅂ'}[f]
            continue
        ni=nxt[0]
        # 연음(모음 시작)
        if ni=='ㅇ':
            xw=syl[i+1][1]!=syl[i][1]   # 어절 경계
            nxtch=words[syl[i+1][1]][0] if xw else None
            if (not xw) and f in ('ㄷ','ㅌ') and nxt[1]=='ㅣ':
                cur[2]=''; nxt[0]='ㅈ' if f=='ㄷ' else 'ㅊ'
            elif f in ('ㄶ','ㅀ'):
                cur[2]=''; nxt[0]=DBL[f][0]
            elif f in DBL:
                a,b=DBL[f]; cur[2]=a; nxt[0]='ㅆ' if f in ('ㄳ','ㅄ') else b
            elif f=='ㅎ': cur[2]=''
            elif f=='ㅇ': pass
            elif xw and f!='ㅇ':
                r=REP.get(f,f)
                cur[2]=''; nxt[0]=r; syl[i+1].append('ns')
            elif f=='ㅅ' and nxt[2]=='ㅄ': cur[2]=''; nxt[0]='ㄷ'
            else:
                cur[2]=''; nxt[0]=f
            if f=='ㅆ' and not xw: nxt[0]='ㅆ'
            continue
        # 자음 앞
        if f=='ㄷ' and ni=='ㅎ' and nxt[1]=='ㅣ' and sameword: cur[2]=''; nxt[0]='ㅊ'; continue
        if f in ('ㄵ','ㄻ','ㄶ') and ni in ('ㄱ','ㄷ','ㅅ','ㅈ') and sameword:
            cur[2]={'ㄵ':'ㄴ','ㄻ':'ㅁ','ㄶ':'ㄴ'}[f]; nxt[0]=TENSE[ni]; continue
        if f in DBL:
            a,b=DBL[f]
            if f=='ㄶ' and ni in ASP: cur[2]='ㄴ'; nxt[0]=ASP[ni]; continue
            if f=='ㅀ' and ni in ASP: cur[2]='ㄹ'; nxt[0]=ASP[ni]; continue
            cur[2]={'ㄳ':'ㄱ','ㄵ':'ㄴ','ㄶ':'ㄴ','ㄺ':'ㄱ','ㄻ':'ㅁ','ㄼ':'ㄹ','ㄽ':'ㄹ','ㄾ':'ㄹ','ㄿ':'ㅂ','ㅀ':'ㄹ','ㅄ':'ㅂ'}[f]; f=cur[2]
        if f=='ㅎ' and ni=='ㅅ':
            cur[2]=''; nxt[0]='ㅆ'; continue
        if f=='ㅎ':
            if ni in ASP: cur[2]=''; nxt[0]=ASP[ni]; continue
            cur[2]='ㄷ'; f='ㄷ'
        if f in ('ㄱ','ㄷ','ㅂ','ㅈ','ㅊ','ㅌ','ㅍ','ㅅ','ㅆ','ㅋ','ㄲ') and ni=='ㅎ':
            r=REP.get(f,f); cur[2]=''; nxt[0]={'ㄱ':'ㅋ','ㄷ':'ㅌ','ㅂ':'ㅍ'}[r]; continue
        f=REP.get(f,f); cur[2]=f
        # ㄹ 비음화
        if ni=='ㄹ' and f not in ('ㄹ','ㄴ'): nxt[0]='ㄴ'; ni='ㄴ'
        if ni=='ㄹ' and f=='ㄴ': cur[2]='ㄹ'; f='ㄹ'
        if ni=='ㄴ' and f=='ㄹ': nxt[0]='ㄹ'; ni='ㄹ'
        # 비음화
        if ni in ('ㄴ','ㅁ'):
            if f=='ㄱ': cur[2]='ㅇ'
            elif f=='ㄷ': cur[2]='ㄴ'
            elif f=='ㅂ': cur[2]='ㅁ'
        # 경음화(같은 어절 안, 또는 ㄹ 관형형 뒤 '거·수·줄·것')
        elif ni in TENSE and f in ('ㄱ','ㄷ','ㅂ') and (sameword or len(words[syl[i][1]])==1):
            nxt[0]=TENSE[ni]
        elif f=='ㄹ' and sameword and ni=='ㄱ' and nxt[1]=='ㅔ' and nxt[2]=='' and i+2<n and isinstance(syl[i+2][0],list) and syl[i+2][0][1]=='ㅛ':
            nxt[0]='ㄲ'
        elif ni in TENSE and f=='ㄹ' and not sameword and words[syl[i+1][1]] in ('거예요','거야','거예요?','수','줄','것','게요'):
            nxt[0]=TENSE[ni]
        elif ni in TENSE and f=='ㄹ' and sameword and syl[i+1][0][2]=='' and False: pass
    # 구개음화는 간이: ㄷ/ㅌ + 이 → ㅈ/ㅊ (연음 단계 후)
    out=[];pw=0
    for sy in syl:
        s,wi=sy[0],sy[1]
        if wi!=pw:
            if 'ns' not in sy[2:]: out.append(' ')
            pw=wi
        out.append(enc(*s) if isinstance(s,list) else s)
    res=''.join(out)
    return res,sorted(set(flags))
if __name__=='__main__':
    import sys
    for t in ['좋아요','그렇구나','감사합니다','맛있어요','괜찮아요','잘 먹겠습니다','많이 드세요','못 알아들었어요','천만에요','같이 가요','무슨 일이에요','꽃이 예뻐요','읽어 보세요','있어요','없어요','합니다','국물','할 거예요','앉으세요']:
        print(t,convert(t))
