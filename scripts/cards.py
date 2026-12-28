import urllib.request,re,json,datetime
get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"x","X-Requested-With":"XMLHttpRequest"}),timeout=15).read().decode()
h=get("https://github.com/users/mustafakemalz/contributions")
days={d:int(l) for d,l in re.findall(r'data-date="([\d-]+)"[^>]*?data-level="(\d)"',h)}
total=re.search(r'([\d,]+)\s+contributions?\s+in the last year',h).group(1)
import os
os.makedirs("out",exist_ok=True)
MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
def t(x,y,s,size,fill="#ecefec",extra=""): return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'
def save(n,H,b,css=""): open("out/"+n,"w",encoding="utf-8").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {H}" width="1200" height="{H}"><style>{css}</style><rect width="1200" height="{H}" fill="#080808"/>{b}</svg>')
dates=sorted(days); first=datetime.date.fromisoformat(dates[0]); off=(first.weekday()+1)%7
b=t(48,54,"04",24,"#10B981")+t(110,56,"Board",36,extra='font-weight="700"')+t(1152,54,f"{total} contributions · last year",20,"#7c837e",'text-anchor="end"')
X0,Y0,S=64,100,20.6
traces=""
for r in range(7):
    y=Y0+r*26
    d=f"M24 {y+13}H40L53 {y}H1150L1163 {y+13}H1176"
    traces+=f'<path d="{d}" fill="none" stroke="#18241f" stroke-width="2"/><path class="p" style="animation-delay:-{r*1.3%5:.1f}s;animation-duration:{5+r%3}s" d="{d}" fill="none" stroke="#10B981" stroke-width="2"/>'
b+=traces
op=["#1b211e","#0f4a37","#0d7a57","#10B981","#a7f3d0"]
for ds in dates:
    i=(datetime.date.fromisoformat(ds)-first).days+off; x=X0+(i//7)*S; y=Y0+(i%7)*26; l=days[ds]
    if l: b+=f'<path d="M{x-2} {y-3}h4M{x-2} {y+3}h4" stroke="#5b625e"/><rect x="{x-7}" y="{y-6}" width="14" height="12" rx="2" fill="{op[l]}"/>'
    else: b+=f'<circle cx="{x}" cy="{y}" r="3.5" fill="{op[0]}"/>'
b+=t(48,296,"MUSKZ-01 REV A",15,"#4d5450")
save("board.svg",320,b,".p{stroke-dasharray:50 1400;animation:r linear infinite}@keyframes r{from{stroke-dashoffset:1450}to{stroke-dashoffset:0}}")
try:
 s=json.loads(get("https://homelab.tailf2dea4.ts.net/status"))
except Exception:
 s=None
if s:
 b=t(48,54,"05",24,"#10B981")+t(110,56,"Homelab",36,extra='font-weight="700"')+f'<circle class="d" cx="1144" cy="46" r="7" fill="#10B981"/>'+t(1122,54,"ThinkCentre · "+datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).strftime("%d.%m %H:%M"),20,"#7c837e",'text-anchor="end"')
 for i,(k,v) in enumerate([("CPU",f'{s["cpu"]:.0f}%'),("RAM",f'{s["ram"]["used"]:g}/{s["ram"]["total"]:g} GB'),("TEMP",f'{s["temp"]:.0f}°C'),("UPTIME",f'{s["uptime"]//86400} days')]):
     x=110+i*270; b+=t(x,110,k,18,"#7c837e")+t(x,156,v,38)
 b+='<path d="M48 186H1152" stroke="#242a26" stroke-width="1.5"/>'
 for i,v in enumerate(s["services"]):
     x=118+i*270; b+=f'<circle cx="{x-2}" cy="217" r="6" fill="{"#10B981" if v["up"] else "#ef4444"}"/>'+t(x+16,224,v["name"],22,"#b9bfbb")
 save("lab.svg",250,b,".d{animation:b 2s ease-in-out infinite}@keyframes b{50%{opacity:.25}}")
else:
 save("lab.svg",120,t(48,54,"05",24,"#10B981")+t(110,56,"Homelab",36,extra='font-weight="700"')+t(1152,54,"offline · "+datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).strftime("%d.%m %H:%M"),20,"#7c837e",'text-anchor="end"'))
