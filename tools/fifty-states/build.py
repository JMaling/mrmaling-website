# Builds the Fifty States Challenge into public/resources/fifty-states/.
#   template.html          -> index.html and data.js (the state data in the template becomes its own file)
#   library.template.html  -> library.html
#   sources.template.html  -> sources.html
# The favicon, font and stylesheet links, and site header come from template.html, so the three pages always match.
# bea.js, zoom.js, terrain.webp and zr/ are made by other scripts and are not touched here.
import re, os
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,'..','..','public','resources','fifty-states')
DATA_V='20261231-2'   # change this whenever data.js changes, so browsers fetch the new copy
DATA_JS=f'<script src="data.js?v={DATA_V}"></script>'
def read(n): return open(os.path.join(HERE,n),encoding='utf-8').read()
def swap(t,old,new):
    assert t.count(old)==1,f'expected exactly one {old[:60]!r}, found {t.count(old)}'
    return t.replace(old,new)

T=read('template.html')
a=T.index('const RAW = ['); b=T.index('\n',T.index('\nconst esc=',a)+1)+1
data=T[a:b]
index=swap(T,'<script>\n'+data+'</script>',DATA_JS)
index=swap(index,'__PATHS__',read('paths.json'))

shared={
 '__ICON__':re.search(r'<link rel="icon"[^>]*>',T).group(0),
 '__HEAD_LINKS__\n':re.search(r'<link rel="preload".*?(?=<style>)',T,re.S).group(0),
 '__SITE_HEADER__\n':re.search(r'<a class="skip-link".*?</header>\n(?=<div class="game-top">)',T,re.S).group(0),
 '__DATA_JS__':DATA_JS,
}
def page(n):
    t=read(n)
    for k,v in shared.items(): t=swap(t,k,v)
    return t

files={
 'index.html':index,
 'data.js':'// Shared state data and source list for the game and the sources page\n'+data,
 'library.html':page('library.template.html'),
 'sources.html':page('sources.template.html'),
}
for n,c in files.items():
    with open(os.path.join(OUT,n),'w',encoding='utf-8',newline='\n') as f: f.write(c)
print('built')
