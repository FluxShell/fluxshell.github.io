import os
from pathlib import Path
import argparse,json,re,html,urllib.request,urllib.parse
root=Path(__file__).resolve().parent
h=html.escape
base="https://github.com/FluxShell/fluxshell-releases"
def api(path):
    req=urllib.request.Request("https://api.github.com/"+path,headers={"User-Agent":"FluxShell-Website","Accept":"application/vnd.github+json"})
    token=os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_unredirected_header("Authorization","Bearer "+token)
    with urllib.request.urlopen(req,timeout=40) as response:
        return json.load(response)
parser=argparse.ArgumentParser()
parser.add_argument("--snapshot",nargs=2)
args=parser.parse_args()
if args.snapshot:
    releases,tree=[json.loads(Path(p).read_text()) for p in args.snapshot]
else:
    releases=api("repos/FluxShell/fluxshell-releases/releases?per_page=100")
    branch=api("repos/FluxShell/fluxshell-repository")["default_branch"]
    tree=api("repos/FluxShell/fluxshell-repository/git/trees/"+urllib.parse.quote(branch,safe="")+"?recursive=1")
assert isinstance(releases,list) and not tree.get("truncated"),"INVALID API DATA"
releases=[r for r in releases if not r.get("draft") and r.get("published_at") and r.get("html_url","").startswith(base+"/releases/tag/")]
releases.sort(key=lambda r:r["published_at"],reverse=True)
assert releases,"NO PUBLIC RELEASES"
rows=set()
for x in tree["tree"]:
    p=x.get("path","")
    if x.get("type")!="blob" or not p.endswith(".deb") or "pool" not in p.split("/"): continue
    a=Path(p).name[:-4].rsplit("_",2)
    if len(a)==3 and re.fullmatch("[a-z0-9][a-z0-9+.-]*",a[0]) and a[2] in ("aarch64","all"): rows.add((a[0],urllib.parse.unquote(a[1]),a[2]))
assert rows,"EMPTY PACKAGE CATALOG"
def link(url,name):
    return "<a href=\""+h(url)+"\">"+h(name)+"</a>"
def replace(s,pattern,value):
    s,n=re.subn(pattern,lambda m:value,s,count=1,flags=re.S)
    assert n==1,pattern
    return s
out={}
for ru in (True,False):
    suffix="" if ru else "-en"
    downloads=[]
    history=[]
    for r in releases:
        name=h(r.get("name") or r["tag_name"])
        date=h(r["published_at"][:10])
        status="PRE-RELEASE" if r.get("prerelease") else "RELEASE"
        head="<article class=\"release\"><p class=\"eyebrow\">"+status+" · "+date+"</p><h2>"+name+"</h2>"
        end=link(r["html_url"],"GitHub Release")+"</article>"
        assets=[]
        apk_count=0
        for a in r.get("assets",[]):
            n=a.get("name","");u=a.get("browser_download_url","")
            if a.get("state")!="uploaded" or not u.startswith(base+"/releases/download/"): continue
            if n.lower().endswith(".apk"):
                apk_count+=1
                digest=a.get("digest") or ""
                checksum="<code>"+h(digest)+"</code>" if re.fullmatch("sha256:[a-fA-F0-9]{64}",digest) else ""
                assets.append("<div class=\"asset\">"+link(u,n)+"<small>"+str(round(a.get("size",0)/1048576,2))+" MiB</small>"+checksum+"</div>")
            elif "sha256" in n.lower(): assets.append("<div class=\"asset\">"+link(u,n)+"</div>")
        if not apk_count: assets.insert(0,"<p>"+("APK отсутствует" if ru else "No APK attached")+"</p>")
        downloads.append(head+"".join(assets)+end)
        body=h(r.get("body") or "")
        label="Оригинальные заметки релиза" if ru else "Original release notes"
        notes="<details><summary>"+label+"</summary><pre>"+body+"</pre></details>" if body else ""
        history.append(head+notes+end)
    for stem,cards in (("download",downloads),("changelog",history)):
        f=stem+suffix+".html"
        s=(root/f).read_text(encoding="utf-8")
        parts=s.split("<section class=\"roadmap\">",1)
        parts[0]=replace(parts[0],r"(?:<article class=\"release\">.*?</article>\s*)+","".join(cards))
        out[f]="<section class=\"roadmap\">".join(parts)
    f="packages"+suffix+".html"
    s=(root/f).read_text(encoding="utf-8")
    cards="".join("<article class=\"package\"><strong>"+h(n)+"</strong><small>"+h(v)+" · "+h(a)+"</small></article>" for n,v,a in sorted(rows))
    s=replace(s,r"<div class=\"package-grid\">.*?</div>","<div class=\"package-grid\">"+cards+"</div>")
    s=replace(s,r"(<p id=\"package-count\"[^>]*>).*?</p>","<p id=\"package-count\" aria-live=\"polite\">"+str(len(rows))+" / "+str(len(rows))+"</p>")
    assert s.count("class=\"package\"")==len(rows)
    out[f]=s
assert len(out)==6
assert all(s.count("rel=\"canonical\"")==1 for s in out.values())
assert all("Alpha 4.0" in out[f] for f in ("changelog.html","changelog-en.html"))
for f,s in out.items():
    p=root/f
    if p.read_text(encoding="utf-8")!=s:
        tmp=root/(f+".tmp");tmp.write_text(s,encoding="utf-8");tmp.replace(p)
print("PUBLIC RELEASES:",len(releases))
print("PUBLIC PACKAGE NAMES:",len({r[0] for r in rows}))
print("PUBLIC DEB ENTRIES:",len(rows))
print("SIX DATA PAGES: UPDATED")
print("SEO AND ROADMAP: PRESERVED")
