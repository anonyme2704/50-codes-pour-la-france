import json, sys
def arts(f):
    d=json.load(open(f,encoding='utf-8')); r=[]
    for part in ('loi','reglement'):
        for a in d.get(part,[]) or []:
            r.append((part[0].upper()+str(a.get('num')), a.get('titre',''), a.get('texte','')))
    return r
if __name__=='__main__':
    code=sys.argv[1]; kws=[k.lower() for k in sys.argv[2:]]
    for num,titre,texte in arts(code+'.json'):
        t=(titre+' '+texte).lower()
        if any(k in t for k in kws):
            print('#####',code,num,titre); print(texte); print()
