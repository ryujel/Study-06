import openpyxl,re,sys
SP=re.compile(r'(?<=[.?!])\s+')
def L(x): return [l.strip() for l in (x or '').split('\n') if l.strip()]
def load(path='/tmp/v10.xlsx'):
    ws=openpyxl.load_workbook(path)['스토리 제작 샘플']
    return {r[0]:r for r in ws.iter_rows(min_row=2,values_only=True)}
def lines(r):
    t=[]
    for l in L(r[3])[1:]: t+= [s for s in SP.split(l) if s]
    d=L(r[4])
    return t,d
if __name__=='__main__':
    R=load()
    for k,r in R.items():
        if k[:5]!=sys.argv[1]: continue
        t,d=lines(r)
        print('=',k, '| imgwords:',(r[5] or '').replace('\n','; ')[:120])
        for i,s in enumerate(t,1): print(f'T{i} {s}')
        for i,s in enumerate(d,1): print(f'D{i} {s}')
