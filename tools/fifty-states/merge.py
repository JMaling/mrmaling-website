# Merge verified facts from ../facts/out/*.json into template.html.
# States without a research file keep their old facts.
import json, glob, re, os, subprocess
HERE=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(HERE,'template.html'); t=open(P).read()
a=t.index('const RAW = ['); b=t.index('\n];',a)+3
raw=json.loads(subprocess.run(['node','-e','process.stdout.write(JSON.stringify(eval(require("fs").readFileSync(0,"utf8"))))'],input=t[a+12:b],capture_output=True,text=True,check=True).stdout)
new={}
for f in sorted(glob.glob(os.path.join(HERE,'facts','out','*.json'))):
    for s in json.load(open(f)): new[s['state']]=s['facts']
def clean(title):
    title=re.sub(r'\s*\((U\.S\. )?National Park Service\)\s*$','',title)
    title=re.sub(r'\s*[|\-–]\s*(USAFacts|NASA|U\.S\. National Park Service|NPS\.gov.*)\s*$','',title)
    return title.strip()
FSRC={}
for r in raw:
    fs=new.get(r[0])
    if not fs: continue
    r[10]=[[x['text'].strip(),x['url'],x.get('category','')] for x in fs]
    for x in fs:
        ct=clean(x["title"]); t2=f'{x["publisher"]}. "{ct}{"" if ct[-1:] in "?!." else "."}"'
        if x.get('data_from'): t2+=f' Data from the {x["data_from"]}.' if not x['data_from'].startswith('the ') else f' Data from {x["data_from"]}.'
        FSRC.setdefault(x['url'],t2)
lines=['const RAW = [']
for i,r in enumerate(raw):
    head=json.dumps(r[:10],ensure_ascii=False)[:-1]
    lines.append(head+',[')
    lines.append(',\n'.join(' '+json.dumps(f,ensure_ascii=False) for f in r[10]))
    lines.append(']]'+(',' if i<len(raw)-1 else ''))
lines.append('];')
block='\n'.join(lines)
t=t[:a]+block+t[b:]
# source titles for research URLs
fs='const FSRC = '+json.dumps(FSRC,ensure_ascii=False,indent=0)+';'
if 'const FSRC = ' in t:
    i=t.index('const FSRC = '); j=t.index('};',i)+2; t=t[:i]+fs+t[j:]
else:
    t=t.replace('const NPSURL =',fs+'\nconst NPSURL =',1)
hook='S.forEach(s=>s.facts.forEach(f=>{if(f[1].startsWith("http")&&!NUM_SEEN.has(f[1])){NUM_SEEN.add(f[1]);SRC.push({k:f[1],t:FSRC[f[1]]||f[1],u:f[1]})}}));'
if hook not in t:
    t=t.replace('const NUM={};','const NUM_SEEN=new Set();\n'+hook+'\nconst NUM={};',1)
open(P,'w').write(t)
print('states updated:',len([r for r in raw if r[0] in new]),'sources:',len(FSRC))
