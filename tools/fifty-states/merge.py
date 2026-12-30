# Merge verified facts from ../facts/out/*.json into template.html.
# States without a research file keep their old facts. Facts with a second source link (a fourth entry) were added
# straight to template.html and are not in facts/out, so they are kept, after the facts from facts/out.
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
    r[10]=[[x['text'].strip(),x['url'],x.get('category','')] for x in fs]+[f for f in r[10] if len(f)>3]
    for x in fs:
        ct=clean(x["title"]); t2=f'{x["publisher"]}. "{ct}{"" if ct[-1:] in "?!." else "."}"'
        if x.get('data_from'): t2+=f' Data from the {x["data_from"]}.' if not x['data_from'].startswith('the ') else f' Data from {x["data_from"]}.'
        FSRC.setdefault(x['url'],t2)
J=lambda x: json.dumps(x,ensure_ascii=False)
lines=['const RAW = [']
for i,r in enumerate(raw):
    end=','.join(['']+[' '+J(x) for x in r[11:]])+']'+(',' if i<len(raw)-1 else '')
    if r[0] not in new: lines.append(J(r[:10])[:-1]+', '+J(r[10])+end); continue   # territories stay on one line
    lines.append(J(r[:10])[:-1]+',[')
    lines.append(',\n'.join(' '+J(f) for f in r[10]))
    lines.append(']'+end)
lines.append('];')
block='\n'.join(lines)
t=t[:a]+block+t[b:]
# source titles: update the ones from facts/out, keep the rest
i=t.index('const FSRC = ')+len('const FSRC = '); j=t.index('\n}',i)+2
old=json.loads(t[i:j]); old.update(FSRC)
t=t[:i]+json.dumps(old,ensure_ascii=False,indent=0)+t[j:]
open(P,'w').write(t)
print('states updated:',len([r for r in raw if r[0] in new]),'sources:',len(FSRC))
