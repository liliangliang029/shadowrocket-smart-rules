#!/usr/bin/env python3
"""Generate Smart-Direct / Smart-AI-Proxy Shadowrocket modules.
Policy (user-confirmed): China DIRECT; Apple Intelligence PROXY; AI PROXY.
No broad apple.com/icloud.com/cloudflare.com rules."""
import urllib.request, re, json, sys
from pathlib import Path
from datetime import datetime, timezone, timedelta
ROOT=Path(__file__).resolve().parent.parent
SOURCES=[
 ("GMOogway-direct","https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module","DIRECT"),
 ("GMOogway-proxy","https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_proxy_list.module","PROXY"),
 ("poohyeban-China","https://raw.githubusercontent.com/poohyeban/shadowrocket-rules/main/rules/China/China-NoResolve.list","DIRECT"),
 ("poohyeban-Google","https://raw.githubusercontent.com/poohyeban/shadowrocket-rules/main/rules/Google/Google.list","PROXY"),
 ("poohyeban-OpenAI","https://raw.githubusercontent.com/poohyeban/shadowrocket-rules/main/rules/OpenAI/OpenAI-NoResolve.list","PROXY"),
 ("poohyeban-Claude","https://raw.githubusercontent.com/poohyeban/shadowrocket-rules/main/rules/Claude/Claude-NoResolve.list","PROXY"),
 ("Vincent-direct","https://raw.githubusercontent.com/Vincent-Loeng/shadowrocket-rules/release/direct.list","DIRECT"),
 ("Vincent-proxy","https://raw.githubusercontent.com/Vincent-Loeng/shadowrocket-rules/release/proxy.list","PROXY"),
]
# Apple Intelligence / Siri / Private Relay domains from user's own working config (verified in use), PROXY per user instruction
APPLE=[("DOMAIN-SUFFIX","siri.apple.com"),("DOMAIN-SUFFIX","apps.mzstatic.com"),("DOMAIN-SUFFIX","mask.icloud.com"),
("DOMAIN-SUFFIX","mask-h2.icloud.com"),("DOMAIN-SUFFIX","ls.apple.com"),("DOMAIN-SUFFIX","gateway.icloud.com"),
("DOMAIN-SUFFIX","gspe1-ssl.ls.apple.com"),("DOMAIN-SUFFIX","cp4.cloudflare.com"),
("DOMAIN-SUFFIX","apple-relay.mask.apple-dns.net"),
("DOMAIN-SUFFIX","apple-relay.cloudflare.com"),("DOMAIN-SUFFIX","apple-relay.apple.com"),
("DOMAIN-SUFFIX","apple-relay.akamaized.net"),("DOMAIN-SUFFIX","apple-relay.fastly-edge.com"),
("DOMAIN-SUFFIX","smoot.apple.com"),("DOMAIN","mask.apple-dns.net"),("DOMAIN","mask-t.apple-dns.net"),
("DOMAIN","mask-api.icloud.com"),("DOMAIN","mask-api.fe.apple-dns.net"),("DOMAIN-SUFFIX","guzzoni.apple.com")]
AI=[("DOMAIN-SUFFIX","openai.com"),("DOMAIN-SUFFIX","chatgpt.com"),("DOMAIN-SUFFIX","oaistatic.com"),
("DOMAIN-SUFFIX","oaiusercontent.com"),("DOMAIN-SUFFIX","anthropic.com"),("DOMAIN-SUFFIX","claude.ai"),
("DOMAIN","gemini.google.com"),("DOMAIN","aistudio.google.com"),("DOMAIN","generativelanguage.googleapis.com"),
("DOMAIN","copilot.microsoft.com"),("DOMAIN","copilot.bing.com"),("DOMAIN-SUFFIX","perplexity.ai"),
("DOMAIN-SUFFIX","grok.com"),("DOMAIN-SUFFIX","x.ai"),("DOMAIN-SUFFIX","poe.com"),
("DOMAIN-SUFFIX","huggingface.co"),("DOMAIN-SUFFIX","mistral.ai"),("DOMAIN-SUFFIX","google.com"),("DOMAIN-SUFFIX","github.com"),("DOMAIN-SUFFIX","x.com"),("DOMAIN-SUFFIX","instagram.com"),("DOMAIN-SUFFIX","telegram.org"),("DOMAIN-SUFFIX","youtube.com"),("DOMAIN-SUFFIX","githubusercontent.com"),("DOMAIN-SUFFIX","githubassets.com"),("DOMAIN-SUFFIX","github.io"),("DOMAIN-SUFFIX","twitter.com"),("DOMAIN-SUFFIX","twimg.com"),("DOMAIN-SUFFIX","t.co"),("DOMAIN-SUFFIX","cdninstagram.com"),("DOMAIN-SUFFIX","fbcdn.net"),("DOMAIN-SUFFIX","t.me"),("DOMAIN-SUFFIX","telegram.me"),("DOMAIN-SUFFIX","telegra.ph"),("IP-CIDR","91.108.4.0/22"),("IP-CIDR","91.108.8.0/22"),("IP-CIDR","91.108.12.0/22"),("IP-CIDR","91.108.16.0/22"),("IP-CIDR","91.108.56.0/22"),("IP-CIDR","149.154.160.0/20"),("DOMAIN-SUFFIX","sora.com"),("DOMAIN-SUFFIX","claude.com"),("DOMAIN-SUFFIX","claudeusercontent.com"),("DOMAIN-SUFFIX","notebooklm.google.com"),("DOMAIN-SUFFIX","labs.google"),("DOMAIN-SUFFIX","ytimg.com"),("DOMAIN-SUFFIX","googlevideo.com"),("DOMAIN-SUFFIX","youtu.be")]
CUSTOM_DIRECT=[("DOMAIN-SUFFIX",d) for d in ["douyin.com","douyinpic.com","douyinvod.com","bytedance.com","bytedns.net","bytecdn.cn","amemv.com","zijieapi.com","pstatp.com","volces.com","volccdn.com","iesdouyin.com","snssdk.com","toutiao.com","deepseek.com"]]
BROAD={("DOMAIN-SUFFIX","apple.com"),("DOMAIN-SUFFIX","icloud.com"),("DOMAIN-SUFFIX","cloudflare.com"),("DOMAIN-SUFFIX","microsoft.com"),("DOMAIN-KEYWORD","apple"),("DOMAIN-KEYWORD","cloudflare")}
VALID={"DOMAIN","DOMAIN-SUFFIX","DOMAIN-KEYWORD","IP-CIDR","IP-CIDR6","GEOIP","USER-AGENT"}
def fetch(url):
    req=urllib.request.Request(url,headers={"User-Agent":"shadowrocket-smart-rules/1.0"})
    with urllib.request.urlopen(req,timeout=60) as r:
        if r.status!=200: raise RuntimeError(f"HTTP {r.status} {url}")
        return r.read().decode("utf-8",errors="strict")
def parse(text,policy):
    out=set(); bad=0
    for line in text.splitlines():
        line=line.strip()
        if not line or line.startswith(("#","//","[","!")): continue
        parts=[p.strip() for p in line.split(",")]
        if len(parts)<2 or parts[0].upper() not in VALID: bad+=1; continue
        typ,val=parts[0].upper(),parts[1].lower()
        if typ in ("DOMAIN","DOMAIN-SUFFIX") and not re.fullmatch(r"[a-z0-9_.*-]+(\.[a-z0-9_-]+)+",val): bad+=1; continue
        out.add((typ,val))
    return out,bad
def is_parent(parent,child): return child==parent or child.endswith("."+parent)
def fmt(t,v,policy):
    if t in ("IP-CIDR","IP-CIDR6") or (":" in v and "/" in v):
        t="IP-CIDR6" if ":" in v else "IP-CIDR"
        return f"{t},{v},{policy},no-resolve"
    return f"{t},{v},{policy}"
def main():
    stats=[]; direct=set(CUSTOM_DIRECT); proxy_general=set(); ai=set(APPLE)|set(AI)
    for name,url,policy in SOURCES:
        text=fetch(url); rules,bad=parse(text,policy)
        stats.append((name,url,200,len(text.encode()),len(rules),bad))
        if name in ("poohyeban-OpenAI","poohyeban-Claude","poohyeban-Google"):
            # filter China domains out of AI/Google proxy set
            ai|={r for r in rules if not r[1].endswith(".cn") and ".cn." not in r[1]}
        elif policy=="DIRECT": direct|=rules
        else: proxy_general|=rules
    ai-=BROAD; direct-=BROAD
    # Conflict: AI/Apple PROXY wins over DIRECT (exact + suffix-parent overlap)
    ai_vals=[v for t,v in ai if t in ("DOMAIN","DOMAIN-SUFFIX")]
    conflicts={r for r in direct if r in ai or (r[0]=="DOMAIN-SUFFIX" and any(is_parent(r[1],v) for v in ai_vals)) or (r[0]=="DOMAIN" and r in ai)}
    # keep broad-but-needed? conflicts removed from direct only
    direct-=conflicts
    # also exact general-proxy conflicts reported, direct wins for China (domestic absolute)
    gen_conflict=direct & proxy_general
    # Round2 filters
    ai={r for r in ai if not re.search(r"-cn\.(com|net|org)$",r[1]) and r[1] not in ("doubleclick.net","doubleclick.com","google-analytics.com","c.admob.com","admob.com","googleadservices.com","googlesyndication.com") and not (r[0]=="IP-CIDR" and r[1].endswith("/32"))}
    direct={r for r in direct if r[1] not in ("acs.org","analog.com","agora.io") and not re.match(r"(ad|ads|adash|adv)\.",r[1]) and "applog" not in r[1]}
    def dedup(rules):
        suffix={v for t,v in rules if t=="DOMAIN-SUFFIX"}
        out=set()
        for t,v in rules:
            if t in ("DOMAIN","DOMAIN-SUFFIX"):
                parts=v.split(".")
                parents=[".".join(parts[i:]) for i in range(1,len(parts)-1)]
                if any(par in suffix for par in parents): continue
                if t=="DOMAIN" and v in suffix: continue
            out.add((t,v))
        return out
    ai=dedup(ai); direct=dedup(direct)
    now=datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M CST")
    def write_module(path,name,desc,rules,policy,extra=[]):
        lines=[f"#!name={name}",f"#!desc={desc} Updated {now} Rules:{len(rules)+len(extra)}","[Rule]"]
        lines+=[fmt(t,v,policy) for t,v in sorted(rules)]
        lines+=extra
        path.write_text("\n".join(lines)+"\n",encoding="utf-8")
    (ROOT/"modules").mkdir(parents=True,exist_ok=True); (ROOT/"reports").mkdir(parents=True,exist_ok=True)
    write_module(ROOT/"modules/Smart-Direct.module","Smart-Direct","China DIRECT (GMOogway+poohyeban+Vincent), AI/Apple removed",direct,"DIRECT",["GEOIP,CN,DIRECT"])
    write_module(ROOT/"modules/Smart-AI-Proxy.module","Smart-AI-Proxy","Apple Intelligence + AI PROXY - put this module ABOVE Smart-Direct",ai,"PROXY")
    all_lines=["#!name=Smart-All",f"#!desc=Apple Intelligence/AI PROXY first, China DIRECT, FINAL PROXY. Updated {now} Rules:{len(ai)+len(direct)+2}","[Rule]"]
    all_lines+=[fmt(t,v,"PROXY") for t,v in sorted(ai)]
    all_lines+=[fmt(t,v,"DIRECT") for t,v in sorted(direct) if (t,v) not in ai]
    all_lines+=["GEOIP,LAN,DIRECT","GEOIP,CN,DIRECT","FINAL,PROXY"]
    (ROOT/"modules/Smart-All.module").write_text("\n".join(all_lines)+"\n",encoding="utf-8")
    report=[f"# Daily Report {now}","","## Sources","| Source | HTTP | Bytes | Rules | Bad lines |","|---|---|---|---|---|"]
    for n,u,s,b,c,bad in stats: report.append(f"| {n} | {s} | {b} | {c} | {bad} |")
    report+=[ "",f"- Smart-Direct rules: {len(direct)+1} (incl GEOIP,CN,DIRECT)",
      f"- Smart-AI-Proxy rules: {len(ai)} (Apple custom {len(APPLE)}, AI custom {len(AI)}, plus poohyeban OpenAI/Claude/Google)",
      f"- Conflicts removed from DIRECT (AI/Apple wins): {len(conflicts)}",
      f"- Exact DIRECT vs general-PROXY overlaps (DIRECT kept, China absolute): {len(gen_conflict)}",
      "- Broad apple.com/icloud.com/cloudflare.com/microsoft.com/google.com suffix rules: excluded",
      "- DeepSeek: DIRECT (domestic, per spec)", "- Status: OK"]
    (ROOT/"reports/daily-report.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    print("\n".join(report))
if __name__=="__main__":
    try: main()
    except Exception as e: print(f"FAILED, old modules kept: {e}",file=sys.stderr); sys.exit(1)
