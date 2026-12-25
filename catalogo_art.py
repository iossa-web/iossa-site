#!/usr/bin/env python3
"""Aggiunge le copertine (a=immagine, u=link Spotify) a catalogo/data.json."""
import json,re,unicodedata,collections,os
ROOT=os.path.dirname(os.path.abspath(__file__))
D=json.load(open(ROOT+'/catalogo/data.json'))
ALL=json.load(open(ROOT+'/catalogo/releases.json'))
R=[r for r in ALL if not r.get('artist')]
A={(r['artist'],n0):r['id'] for r in ALL if r.get('artist') for n0 in [r['title']]}
def n(s):
    s=unicodedata.normalize('NFD',s.lower())
    s=re.sub(r'\(.*?\)|\[.*?\]| - .*$| feat\..*$','',s)
    return re.sub(r'[^a-z0-9]','',s)
byid={r['id']:r for r in ALL}
LOCAL={'A Fede \'e Maria':'/images/cg/a-fede.webp','Figlio di Re':'/images/cg/figlio-di-re.webp'}
proj=[("M' Shalem (musical)",'5WTmWhtwnK5K3tdLN7NPFB'),('Rallégrati','5g0YirorJ8Xim0iDc3fJMq'),('Una Porta di Speranza','03vYN2wANdQWDmhBCoMqvk'),('Cambia in grazia','5P7BmHDRAOHMybEejbj2MS'),('Life Will Always Shine','09txk377745dz94BluZzsm'),('Unplugged Live','2VEusUH98kl8c4E0omZcny'),('Ecce Homo','4Qv9phZbiRQ1Yl2Q1SxdgK'),("C'era una volta scugnizzi (musical)",'6q1dCahsqc6eMLlxsV48Lj')]
def find(x):
    for k,i in proj:
        if k in x['p']: return i
    if x['p']=='Diacho' and n(x['b']) in (n('Light Blue'),n('Never Say Never')): return '4fgpxAEyq4H2Gy5YcgegbF'
    if x['p']=='Claudia Lorelle' and n(x['b']) in (n('Llego la Navidad'),n('Venid Fieles Todos')): return '1Pnv5tPuhqoAjfynDzr5Ga'
    if x['p']=='Claudia Lorelle' and n(x['b'])==n('Perdóname'): return '6ojqWvE6RfddRqGYlPLVWu'
    ALB={'4XGKXdvSeOVU9xjAjdJ52S':["'A gente 'e Dio","Gesù è la mia felicità","Grido sì","Il disegno perfetto di Dio","Figlio di Re","Vieni e vedi","Vieni Signor Gesù","Ho scoperto che ci sei"],
         '0zrIBydhGzKKRCKTtOc1rY':["Signore Pietà","Padre Nostro","Agnello di Dio"],
         '5Cq4RZ90ZeaHY23kMDH9wv':["Io accolgo te"]}
    if x['p']=='Cantàmmo a Gesù!':
        for a,ts in ALB.items():
            if x.get('d','')[:4]==('2023' if a.startswith('4XG') else '2025' if a.startswith('0zr') else '2024') and n(x['b']) in [n(t) for t in ts]: return a
    if x['p']=='Jimmy Sax' and n(x['b'])==n('Chill'): return '68sL1X5evERjgqOwNPHy57'
    c=[i for (a,t),i in A.items() if x['p']==a and n(x['b'])==n(t)]
    if c:
        c.sort(key=lambda i:('remix' in byid[i]['title'].lower())!=('remix' in x['t'].lower()))
        return c[0]
    own=x['p'].startswith(('Cantàmmo','Iossa','Ecce Homo'))
    y=x['d'][:4]
    for key in (x['t'],x['b']):
        c=[r for r in R if n(r['title'])==n(key)]
        if x.get('p','').startswith('Ecce'): c=[r for r in c if r['year']==y]
        same=[r for r in c if r['year']==y]
        if same:
            ex=[r for r in same if r['title'].lower()==key.lower()]
            return (ex or same)[0]['id']
        if own and c:
            return min(c,key=lambda r:abs(int(r['year'] or y)-int(y)))['id']
    return None

for x in D:
    x.pop('a',None); x.pop('u',None)
    i=find(x)
    if i:
        r=byid[i]
        x['a']=r.get('img') or 'https://image-cdn-fa.spotifycdn.com/image/ab67616d00001e02'+r['h']
        x['u']=r.get('url') or 'https://open.spotify.com/album/'+i
    else:
        for t,path in LOCAL.items():
            if x['p'].startswith('Cantàmmo') and n(x['b'])==n(t): x['a']=path
json.dump(D,open(ROOT+'/catalogo/data.json','w'),ensure_ascii=False,separators=(',',':'))
w={(n(x['b']),x['p']) for x in D}; g={(n(x['b']),x['p']) for x in D if x.get('a')}
print('crediti con copertina',sum(1 for x in D if x.get('a')),len(D),'| titoli',len(g),len(w))
