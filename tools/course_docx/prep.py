"""Prepare data.json for build.js: Word file of a course's lessons (published + drafts). Run from tools/course_docx/."""
import json, glob, os
from html.parser import HTMLParser
ROOT='/home/claude/calcitax'
public=set(os.listdir(ROOT+'/public/guides'))|{'news/'+f for f in os.listdir(ROOT+'/public/news')}
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.blocks=[]; s.cur=None; s.fmt=[]; s.href=None; s.lists=[]; s.table=None; s.row=None; s.cell=None; s.callout=False; s.listitem=None
    def newblock(s,kind,**kw):
        b={'kind':kind,'runs':[],'callout':s.callout,**kw}; s.blocks.append(b); s.cur=b
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='p': s.newblock('p')
        elif t=='h3': s.newblock('h3')
        elif t in('ul','ol'): s.lists.append(t)
        elif t=='li': s.newblock('li',ordered=s.lists[-1]=='ol' if s.lists else False,level=max(0,len(s.lists)-1))
        elif t in('strong','b'): s.fmt.append('b')
        elif t in('em','i'): s.fmt.append('i')
        elif t=='a':
            h=a.get('href','')
            if h.startswith('/'):
                path=h.lstrip('/')
                ok=(path.startswith('guides/') and path[7:] in public) or (path.startswith('news/') and path in public) or path.startswith('courses/')
                h='https://calcitax.com'+h if ok else None
            s.href=h
        elif t=='div' and 'callout' in a.get('class',''): s.callout=True; s.cur=None
        elif t=='table': s.table={'kind':'table','rows':[],'callout':s.callout}; s.blocks.append(s.table)
        elif t=='tr': s.row=[]; s.table['rows'].append(s.row)
        elif t in('td','th'): s.cell={'head':t=='th','runs':[]}; s.row.append(s.cell)
        elif t=='br' and s.cur: s.cur['runs'].append({'t':' '})
    def handle_endtag(s,t):
        if t in('strong','b','em','i') and s.fmt: s.fmt.pop()
        elif t=='a': s.href=None
        elif t in('ul','ol') and s.lists: s.lists.pop()
        elif t=='div': s.callout=False
        elif t=='table': s.table=None
        elif t in('td','th'): s.cell=None
        elif t in('p','h3','li'): s.cur=None
    def handle_data(s,d):
        d=d.replace('\n',' ')
        if not d.strip() and not (s.cur or s.cell): return
        run={'t':d,'b':'b' in s.fmt,'i':'i' in s.fmt,'link':s.href}
        if s.cell is not None: s.cell['runs'].append(run); return
        if s.cur is None: s.newblock('p')
        s.cur['runs'].append(run)
def conv(html):
    p=P(); p.feed(html)
    for b in p.blocks:
        if 'runs' in b and b['runs']:
            b['runs'][0]['t']=b['runs'][0]['t'].lstrip(); b['runs'][-1]['t']=b['runs'][-1]['t'].rstrip()
    return [b for b in p.blocks if b['kind']=='table' or ''.join(r['t'] for r in b['runs']).strip()]
lessons={}
for f in glob.glob(ROOT+'/content/guides/*.json'):
    g=json.load(open(f))
    if g.get('series')=='learn-to-invest': lessons[g['lesson']]=(f,True)
for f in glob.glob(ROOT+'/content/course-drafts/learn-to-invest/lesson-*.json'):
    g=json.load(open(f)); lessons.setdefault(g['lesson'],(f,False))
files=[lessons[n][0] for n in sorted(lessons)]
live={lessons[n][0] for n in lessons if lessons[n][1]}
out=[]
for f in files:
    g=json.load(open(f))
    words=sum(len(__import__('re').sub('<[^>]+>',' ',s['html']).split()) for s in g['sections'] if not s.get('deeper'))
    out.append({'n':g['lesson'],'live':f in live,'quick':g.get('quick_version',''),'title':g['title'],'lead':g['lead'],'key_points':g['key_points'],'figures_for':g.get('figures_for',''),
      'audience':g['audience'],'words':words,
      'sections':[{'heading':s['heading'],'deeper':bool(s.get('deeper')),'blocks':conv(s['html'])} for s in g['sections']],
      'cta_heading':g['cta_heading'],'cta_text':g['cta_text'],'sources':g['sources']})
plan=json.load(open(ROOT+'/content/courses/learn-to-invest.json'))
json.dump({'lessons':out,'plan':plan},open('data.json','w'))
print(len(out),sum(l['words'] for l in out))
