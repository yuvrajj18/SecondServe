"""Generate transparent demonstration data, a blank field schedule and a paired audit."""
import csv, random, statistics as st, sys
from pathlib import Path
root=Path(__file__).parent
head='pair,day,arm,diners,plate_kg,unserved_kg,ingredients_inr,extra_inr,unfilled,wait_min'.split(',')
def generate():
    r=random.Random(71)
    order=['usual','choice']*7
    r.shuffle(order)
    rows=[]
    for i,first in enumerate(order):
        base=r.randint(380,520)
        cost=r.uniform(29,39)
        plate=r.uniform(28,42)
        pot=r.uniform(6,15)
        for j,arm in enumerate([first,'choice' if first=='usual' else 'usual']):
            day=1+i%7+14*(i//7)+7*j
            n=base+r.randint(-30,30)
            t=arm=='choice'
            p=plate+r.uniform(-3,3)-t*r.uniform(7,15)
            k=pot+r.uniform(-2,2)+t*r.uniform(1,9)
            c=cost+r.uniform(-.55,.55)-t*r.uniform(.35,1.05)
            rows.append([i+1,day,arm,n,round(n*p/1000,2),round(n*k/1000,2),
                         round(n*c),r.randint(80,155) if t else 0,0,
                         round(3+r.uniform(-.4,.4)+.35*t,1)])
    for name,blank in [('demo',False),('field_plan',True)]:
        with (root/(name+'.csv')).open('w',newline='') as f:
            w=csv.writer(f); w.writerow(head)
            for row in sorted(rows,key=lambda x:x[1]):
                w.writerow(row[:3]+['']*7 if blank else row)

def audit(path):
    with open(path,encoding='utf-8-sig') as f:
        reader=csv.DictReader(f)
        if reader.fieldnames!=head: raise ValueError('Unexpected columns')
        rows=list(reader)
    if len(rows)!=28 or sorted(int(x['day']) for x in rows)!=list(range(1,29)):
        raise ValueError('Need days 1 through 28 once each')
    pairs={}
    for x in rows:
        i=int(x['pair']); a=x['arm']; d=int(x['day'])
        if i!=1+(d-1)%7+7*((d-1)//14) or a not in ('usual','choice') or (i,a) in pairs:
            raise ValueError('Invalid pair or arm')
        n,p,u,c,e,m,w=[float(x[k]) for k in head[3:]]
        if not (n>0 and n.is_integer() and m.is_integer() and c>0 and all(0<=v<1e12 for v in (n,p,u,c,e,m,w))):
            raise ValueError('Check measurements')
        pairs[i,a]=[p*1000/n,u*1000/n,(p+u)*1000/n,c/n,e/n,(c+e)/n,w,m]
    for k,label in enumerate(['plate','pot','total','ingredients','extra','net','wait','unfilled']):
        a=[pairs[i,'usual'][k] for i in range(1,15)]
        b=[pairs[i,'choice'][k] for i in range(1,15)]
        dif=[x-y for x,y in zip(a,b)]
        avg=st.mean(dif); radius=2.16037*st.stdev(dif)/14**.5
        print(label,*[round(v,4) for v in (st.mean(a),st.mean(b),avg,avg-radius,avg+radius)])
if __name__=='__main__':
    if len(sys.argv)==1: generate()
    audit(sys.argv[1] if len(sys.argv)>1 else root/'demo.csv')
