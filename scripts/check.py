#!/usr/bin/env python3
"""Official-source change detector. Never treats page changes as validated rate changes."""
import json, pathlib, hashlib, datetime, re, time, io
import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader

D=pathlib.Path(__file__).resolve().parent.parent/"data"
JST=datetime.timezone(datetime.timedelta(hours=9))
NOW=datetime.datetime.now(JST).isoformat(timespec="seconds")
KEYS=("住宅ローン","金利","変動","固定","団信","保証料","借入","融資","疾病","新商品","手数料","優遇")
def read(name, fallback):
    try:return json.loads((D/name).read_text("utf-8"))
    except (FileNotFoundError,ValueError):return fallback
def write(name, obj):
    (D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def scan(url):
    r=requests.get(url,timeout=15,headers={"User-Agent":"Mozilla/5.0 (compatible; mortgage-source-check/1.0)"})
    r.raise_for_status()
    if "pdf" in r.headers.get("Content-Type","").lower() or r.content.startswith(b"%PDF"):
        pdf=PdfReader(io.BytesIO(r.content))
        body="\n".join((p.extract_text() or "") for p in pdf.pages[:12])
    else:
        soup=BeautifulSoup(r.content,"html.parser")
        for tag in soup(["script","style","footer","nav","noscript","svg","header"]):tag.decompose()
        body=soup.get_text("\n")
    lines=[" ".join(line.split()) for line in body.splitlines()]
    lines=list(dict.fromkeys(s for s in lines if 3<=len(s)<=240 and any(k in s for k in KEYS)))[:280]
    if not lines:raise ValueError("No mortgage-related text extracted")
    digest=hashlib.sha256("\n".join(lines).encode()).hexdigest()
    return digest, lines
def main():
    sources=read("sources.json",[])
    previous=read("snapshots.json",{})
    history=read("history.json",[])
    rows=[]
    updated=[]
    new=dict(previous)
    success=0
    for item in sources:
        key=item["id"]; name=item["name"]; url=item["url"]
        row={"id":key,"name":name,"url":url,"checked_at":NOW,"status":"failed"}
        try:
            digest,lines=scan(url)
            success+=1
            old=previous.get(key)
            if old and old.get("hash")!=digest:
                previous_lines=set(old.get("line_hashes",[]))
                evidence=[s[:150] for s in lines if hashlib.sha256(s.encode()).hexdigest()[:16] not in previous_lines][:5]
                updated.append({"name":name,"url":url,"observed_at":NOW,"status":"review_required","evidence":evidence})
                row["status"]="changed"
            else:row["status"]="baseline" if not old else "unchanged"
            new[key]={"hash":digest,"line_hashes":[hashlib.sha256(s.encode()).hexdigest()[:16] for s in lines],"checked_at":NOW}
        except Exception as exc:
            row["error"]=str(exc)[:180]
        rows.append(row)
        time.sleep(.15)
    write("snapshots.json",new)
    write("history.json",(updated+history)[:120])
    write("state.json",{"last_scan":NOW,"checked":success,"total":len(sources),"changes_detected":len(updated),"rows":rows})
    print(f"Scanned {success}/{len(sources)} sources, {len(updated)} changed; time={NOW}")
    if success==0:raise SystemExit(1)
if __name__=="__main__":main()
