import json,sys,html,re
DOMAINS={"light","switch","sensor","binary_sensor","climate","media_player"}
def esc(v):return html.escape(str(v),quote=True)
def records(data):
    if not isinstance(data,list) or len(data)>10000:raise ValueError("invalid input")
    out=[];seen=set()
    for x in data:
        if not isinstance(x,dict):continue
        ident=x.get("entity_id")
        if not isinstance(ident,str) or not re.fullmatch(r"[a-z0-9_]+\.[a-z0-9_]+",ident) or ident in seen:continue
        domain=ident.split(".")[0]
        if domain not in DOMAINS:continue
        seen.add(ident);a=x.get("attributes");a=a if isinstance(a,dict) else {}
        name=a.get("friendly_name",ident);state=x.get("state")
        if not isinstance(name,str):name=ident
        if not isinstance(state,str) or state in ("unknown","unavailable"):state="Unavailable"
        unit=a.get("unit_of_measurement","");unit=unit if domain=="sensor" and isinstance(unit,str) else ""
        out.append({"domain":domain,"name":name[:100],"state":state[:100],"unit":unit[:20]})
    return sorted(out,key=lambda r:(r["domain"],r["name"].casefold()))
def render(data):
    groups={}
    for r in records(data):groups.setdefault(r["domain"],[]).append(r)
    sections=[]
    for domain,rows in groups.items():
        cards="".join(f"<article><small>{esc(domain)}</small><h3>{esc(r['name'])}</h3><b>{esc(r['state'])} {esc(r['unit'])}</b></article>" for r in rows)
        sections.append(f"<h2>{esc(domain.replace('_',' ').title())}</h2><section>{cards}</section>")
    css="*{box-sizing:border-box}body{margin:0;padding:24px;color:#f1f5ff;background:radial-gradient(ellipse at top left,#26395a,#0d1626 60%);font:16px system-ui;min-height:100vh}main{max-width:1100px;margin:auto}header small{letter-spacing:.24em;color:#79dcb5}h1{font-size:clamp(28px,5vw,56px);margin:8px 0}p,small{color:#bac9df}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:12px}article{padding:18px;border:1px solid #536280;background:#23384d88;border-radius:14px}h3{margin:10px 0}b{color:#79dcb5;font-size:23px}footer{margin-top:24px;color:#bac9df}"
    return "<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>RGL Home Dashboard</title><style>"+css+"</style><main><header><small>RGL OPEN SOURCE</small><h1>Home Dashboard</h1><p>Offline state snapshot · no control actions</p></header>"+"".join(sections)+"<footer>Local export · unavailable does not mean off</footer></main></html>"
if __name__=="__main__":
    with open(sys.argv[1]) as f:print(render(json.load(f)))
