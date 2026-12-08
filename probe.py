import urllib.request, pathlib, re
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
out=pathlib.Path("dump"); out.mkdir(exist_ok=True); log=open(out/"index.txt","w")
for u in ["https://www.menubot.cz/app/users/hybernska759632459849849849/export/dailymenu_a.js",
          "https://www.menubot.cz/app/users/sia484626412569856654/export/dailymenu_a.js",
          "https://menubot.cz/app/users/hybernska759632459849849849/export/dailymenu_a.js"]:
    try:
        req=urllib.request.Request(u,headers={"User-Agent":UA,"Referer":"https://www.restauracehybernska.cz/"})
        with urllib.request.urlopen(req,timeout=30) as r: b=r.read(); log.write(f"OK {u} {r.headers.get_content_type()} {r.geturl()} {len(b)}\n")
        (out/re.sub(r"[^\w.-]+","_",u.split("//")[1])).write_bytes(b)
    except Exception as e: log.write(f"ERR {u} {e}\n")
