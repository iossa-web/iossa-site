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

# copertine trovate una per una (Deezer, e tracce verificate dentro l'album Spotify)
DZ='https://cdn-images.dzcdn.net/images/cover/%s/500x500-000000-80-0-0.jpg'
EXTRA={('Mindshake','myrisemyfall'):'20c1bad7167c403b02d9c3d3eab99e6c',('Roby Montano','outofmyway'):'52ae42b32d233f9f40825a952000aff8',
 ('Danilo Secli','aboutme'):'c0ac4ec407de68217f89b7f0febd004d',('NRD1','listenforoncenow'):'e2c43b1d46119de4d554d962a6b49e99',
 ('Samuele Sartini','itwillshine'):'2f606569798e80468180daea22d3ae8b',('Raiju','partyneverstops'):'f12b2078f752c0246b5087c0ef842f58',
 ('BORDERLESS','serena'):'a952032759c8ab0b4d49871a74ea8d1e',('BORDERLESS','northtosouth'):'5fc1b0a77a262d6624aa5dcb20239efa',
 ('Sara Russo','cestlavie'):'53e13b91f7b2618daef7f59f44853e11',('Ciara Lawless','halftheman'):'799b8cc982b0d88db22f82fa9e8cffc2',
 ('la capella','westillhope'):'772aff12072dbaeee35ff81a9a0dcb89',('Cris 88 Keys','hotairballoon'):'99fe87d9dbae39dd7d49a448c4aabf5b'}
TRACCE={'orahosceltote':'3Tdjeq9cY8IASbqQH7XlOy','aleluya':'0dlmLBMxEHIasJZStbnnDL','nonavropauramai':'3V1FUhN1xI7SHxymCIl71a','ilmondononefattoperte':'3V1FUhN1xI7SHxymCIl71a'}
def extra(x):
    who=x['p'].split(' · ')[0].replace("'",'').replace('ì','i')
    for (a,t),h in EXTRA.items():
        if who.startswith(a) and n(x['b'])==t: return DZ%h
ref={}
for y in D:
    if y.get('a') and y.get('u'): ref[y['u'].split('/')[-1]]=(y['a'],y['u'])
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
for x in D:
    if x.get('a'): continue
    k=TRACCE.get(n(x['b'])) if x['p'].startswith('Cantàmmo') else None
    if k and k in ref: x['a'],x['u']=ref[k]
    elif extra(x): x['a']=extra(x)
KLYMA={'2019-11-01':(DZ%'5efb5790ecdeb187d4c8194915e61add','https://www.deezer.com/album/114695802'),
 '2021-06-11':(DZ%'8d5e392ab695313fae91e5541354d249','https://open.spotify.com/album/5484eC5u0fC5G7xJ7Jlmm3'),
 '2021-09-10':(DZ%'cdb2026725111b00943321bf3fa85811','https://open.spotify.com/album/2b5HZkyGC02FATPGQsHCIt')}
for x in D:
    if x['p']=='The Klyma': x['a'],x['u']=KLYMA[x['d']]
PIU={('LVIS','lookingforyou'):('7b23679a681266c01840bc8340049ab8',87560032),('Lexa Hill','knowitslove'):('58566d0741faf5990193a82708c4e7ed',785237511),
 ('Alex Colle','lookatme'):('f24cdba3e147a5c5135a7727fcca84ad',295272212),('YNGS','mylife'):('f17a07b21a01372094b23a4ccd2794e8',456394065)}
for x in D:
    for (p_,t_),(h_,i_) in PIU.items():
        if not x.get('a') and x['p'].startswith(p_) and n(x['b'])==t_: x['a'],x['u']=DZ%h_,'https://www.deezer.com/album/%d'%i_
EXTRA={('Cantàmmo','ilmiracolopiugrande'):(DZ%'76c9fa3431d1e860dbe68a94d9fe626d','https://www.deezer.com/album/737988271'),
 ('Flatdisk','bestofme'):('https://image-cdn-fa.spotifycdn.com/image/ab67616d00001e02943ecac0ecccb7585119570d','https://open.spotify.com/album/2fpLxRxBqPjzVp8WmZmxG1'),
 ('Robert Malka','renaissance'):('/catalogo/art/renaissance-malka.jpg','https://linktr.ee/rjmalka'),
 ('Robert Malka','omniaamoreascendunt'):('/catalogo/art/renaissance-malka.jpg','https://linktr.ee/rjmalka'),
 ('Marcello Niespolo','money'):('/catalogo/art/money-niespolo.jpg','https://soundcloud.com/marcelloniespolo/marcello-niespolo-money'),
 ('Satellyte','takemeallaway'):('/catalogo/art/satellyte-take-me-all-away.jpg',''),
 ('Lino Galiero','temponeavrai'):('/catalogo/art/tempo-ne-avrai-galiero.jpg','https://www.youtube.com/watch?v=rLmkrG-F9ro'),
 ('Lino Galiero','meraviglia'):('/catalogo/art/meraviglia-galiero.jpg','https://www.youtube.com/watch?v=gH19DODLC2A'),
 ('Ken Holland','eden'):('/catalogo/art/eden-ken-holland.jpg','https://soundcloud.com/jangorecords/ken-holland-eden-radio-edit')}
for x in D:
    for (p_,t_),(a_,u_) in EXTRA.items():
        if not x.get('a') and x['p'].startswith(p_) and n(x['b'])==t_: x['a'],x['u']=a_,u_
# il singolo del 2018 (prima uscita cattolica del progetto) ha la sua copertina
for x in D:
    if x['b']=='Vieni Signor Gesù' and x['d']=='2018-05-25': x['a'],x['u']='/catalogo/art/vieni-signor-gesu.jpg','https://song.link/i/1388114442'
json.dump(D,open(ROOT+'/catalogo/data.json','w'),ensure_ascii=False,separators=(',',':'))
w={(n(x['b']),x['p']) for x in D}; g={(n(x['b']),x['p']) for x in D if x.get('a')}
print('crediti con copertina',sum(1 for x in D if x.get('a')),len(D),'| titoli',len(g),len(w))
