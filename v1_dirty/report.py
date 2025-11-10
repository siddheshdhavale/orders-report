# this script makes a report from a csv but it's kinda messy on purpose
# run: python v1_dirty/report.py data/orders.csv

import sys, csv, math, collections

if len(sys.argv)<2:
    print("need file")
    sys.exit(1)

f=sys.argv[1]
r=csv.DictReader(open(f))
tot=0
cat={}
item={}
rows=[]
for x in r:
    try:
        q=int(x['quantity'])
    except:
        q=0
    try:
        p=float(x['price'])
    except:
        p=0.0
    amt=q*p
    tot=tot+amt
    c=x['category']
    it=x['item']
    if c in cat: cat[c]=cat[c]+amt
    else: cat[c]=amt
    if it in item: item[it]=item[it]+amt
    else: item[it]=amt
    rows.append(x)

print("REPORT")
print("======")
print("Total Revenue:", tot)
print("Orders:", len(rows))
print("Average Order Value:", (tot/len(rows)) if len(rows)>0 else 0)

print("\nRevenue by Category:")
for k in sorted(cat.keys()):
    print(" -",k,":",cat[k])

print("\nTop Items by Revenue:")
tmp=list(item.items())
tmp.sort(key=lambda t: t[1], reverse=True)
for i,(k,v) in enumerate(tmp[:5]):
    print(str(i+1)+".",k,"=>",v)
