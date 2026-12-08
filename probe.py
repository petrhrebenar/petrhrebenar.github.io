import re, sys, urllib.request, urllib.parse, pathlib, hashlib, socket
_g=socket.getaddrinfo
socket.getaddrinfo=lambda *a,**k:[r for r in _g(*a,**k) if r[0]==socket.AF_INET] or _g(*a,**k)
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
START=["https://www.restauracehybernska.cz/","https://jidelna.ppas.cz/","https://farina.cz/poledni-menu/","https://www.fuze.cz/",
"https://www.siarestaurant.cz/","https://www.pizzeriadonna.cz/","https://www.zlatalyra.cz/","https://www.jidelnasvetozor.cz/"]
out=pathlib.Path("dump"); out.mkdir(exist_ok=True)
log=open(out/"index.txt","w")
def get(u):
    req=urllib.request.Request(u,headers={"User-Agent":UA,"Accept-Language":"cs"})
    with urllib.request.urlopen(req,timeout=30) as r:
        b=r.read(); return b, r.headers.get_content_type(), r.geturl()
seen=set()
def save(u,depth):
    if u in seen: return
    seen.add(u)
    try: b,ct,final=get(u)
    except Exception as e: log.write(f"ERR {u} {e}\n"); return
    name=re.sub(r"[^\w.-]+","_",u.split("//",1)[1])[:120]
    ext={"text/html":".html","application/pdf":".pdf","image/jpeg":".jpg","image/png":".png","image/webp":".webp"}.get(ct,".bin")
    (out/(name+ext)).write_bytes(b); log.write(f"OK {u} -> {name+ext} {ct} final={final} {len(b)}\n")
    if ct=="text/html" and depth<1:
        html=b.decode("utf-8","replace")
        host=urllib.parse.urlsplit(final).netloc
        for h in set(re.findall(r'href=["\']([^"\'#]+)',html)):
            a=urllib.parse.urljoin(final,h)
            if urllib.parse.urlsplit(a).netloc.replace("www.","")!=host.replace("www.",""): 
                if re.search(r"menu|obed|poledn|denni|jidel",a,re.I): log.write(f"EXTLINK {u} {a}\n")
                continue
            if re.search(r"menu|obed|oběd|poledn|denni|jidel|nabid|\.pdf",a,re.I): save(a,depth+1)
for u in START: save(u,0)
