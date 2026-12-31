import json, statistics
ROWS=[{"sensor":"BME280","temp":28.1,"hum":61},{"sensor":"SHT31","temp":28.4,"hum":60},
{"sensor":"DHT22","temp":None,"hum":59},{"sensor":"BME280","temp":28.1,"hum":61},
{"sensor":"BMP280","temp":95.0,"hum":58},{"sensor":"SHT31","temp":28.6,"hum":None}]
def quartiles(vals):
    s=sorted(vals); n=len(s)
    def q(p): return s[min(n-1,max(0,int(p*n)))]
    return q(0.25),q(0.75)
def audit(rows=ROWS):
    if not rows: raise ValueError("no rows")
    cols=list(rows[0]); report={}
    for c in cols:
        vals=[r.get(c) for r in rows]; missing=sum(1 for v in vals if v is None or v=="")
        entry={"missing_pct":round(100*missing/len(rows),1)}
        nums=[v for v in vals if isinstance(v,(int,float))]
        if len(nums)>=4:
            q1,q3=quartiles(nums); iqr=q3-q1
            entry["outliers"]=[v for v in nums if v<q1-1.5*iqr or v>q3+1.5*iqr]
            entry["mean"]=round(statistics.mean(nums),2)
        report[c]=entry
    seen=set(); dupes=0
    for r in rows:
        key=json.dumps(r,sort_keys=True)
        if key in seen: dupes+=1
        seen.add(key)
    miss=sum(e["missing_pct"] for e in report.values())/len(report)
    out=sum(len(e.get("outliers",[])) for e in report.values())
    score=max(0,round(100-miss-10*dupes-5*out,1))
    grade="A" if score>=90 else "B" if score>=75 else "C" if score>=60 else "D"
    return {"columns":report,"duplicates":dupes,"score":score,"grade":grade,
            "audit":["IQR outlier rule","score penalises missing/dupes/outliers"]}
def run_demo(): return json.dumps(audit(),indent=2)
