#!/usr/bin/env python3
"""Genera albero/index.html: la discografia come un albero (tempo = altezza, genere = rami)."""
import json,os,re,math,random,unicodedata,collections
ROOT=os.path.dirname(os.path.abspath(__file__))
L=json.load(open(ROOT+'/catalogo/data.json'))
# il singolo del 2018 si aggiunge dopo l'impaginazione, per non spostare gli altri frutti
UNO=next(x for x in L if x['b']=='Vieni Signor Gesù' and x['d']=='2018-05-25'); L=[x for x in L if x is not UNO]
# Cellule (2010, I Ragazzi di Amici): aggiunto dopo, in un posto libero, per non spostare gli altri frutti
CEL=next(x for x in L if x['b']=='Cellule' and x['p']=='I Ragazzi di Amici'); L=[x for x in L if x is not CEL]
REL={r['id']:r for r in json.load(open(ROOT+'/catalogo/releases.json'))}
random.seed(7)
W=4000; MID=W/2; HALF=1750
# rami da sinistra a destra: chiave, nome, colore, ascissa
# chiave, nome, colore, posizione nella chioma (-1 sinistra, 1 destra)
CATS=[('terzi','Per altri cantanti','#6fbf73',-.68),('dance','Dance / EDM','#35c4d7',-.43),('pop','Pop in inglese','#e9b44c',-.17),
      ('chr','Christian music','#9a90f5',.09),('cat','Musica cattolica','#f3efe4',.36),('nap','Canzone napoletana','#e4572e',.55),('mus','Musical','#c45ab3',.62)]
CX={c[0]:c[3] for c in CATS}
def slug(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def frac(d):
    return int(d[:4])+(int(d[5:7] or 1)-1)/12 if len(d)>=7 else int(d[:4])+.5
def lanes(x):
    g=x['g']; own=x['p'].startswith(('Cantàmmo','Iossa','Don ','Jonatan','Tiberio','J-One'))
    out=[]
    if 'per altri' in g or (not own and x['c'] in 'wp'): out.append('terzi')
    if 'Musical' in g: out.append('mus')
    if 'napoletana' in g: out.append('nap')
    if 'cattolica' in g: out.append('cat')
    if 'Christian' in g: out.append('chr')
    if 'Pop' in g: out.append('pop')
    if 'dance' in g: out.append('dance')
    if not out: out.append('terzi' if x['c'] in 'wp' else 'dance')
    if x['p'].startswith('J-One'): out=['nap']
    if x['p'].startswith(('Amici','Tiberio')): out=['pop']
    return out
G=collections.OrderedDict()
for x in sorted(L,key=lambda x:x['d']):
    # Robert Malka: i due brani sono nello stesso disco (Renaissance) = un'icona sola
    G.setdefault(x.get('a') or ('no:Robert Malka' if x['p']=='Robert Malka' else 'no:'+x['p']+'|'+x['b']),[]).append(x)
# il remix di Surrender non va sull'albero: resta solo l'originale
TOLTI=sum(len(v) for v in G.values() if v[0]['d']=='2013-11-05' and v[0]['b'].startswith('Surrender'))
G={k:v for k,v in G.items() if not (v[0]['d']=='2013-11-05' and v[0]['b'].startswith('Surrender'))}
XL=("why-can-t-i","c-era-una-volta-scugnizzi","surrender","life-will-always-shine","m-shalem-il-musical-sulla-passione-di-gesu","una-porta-di-speranza-live")
BIG=("raindrops","asia","bali-guide","here-i-am","unplugged-live","rallegrati-il-musical-sulla-sacra-famiglia-di-nazaret","m-shalem","criature","come-to-my-table","il-capolavoro","al-figlio-di-davide","al-hijo-de-david","dime-solo-una-palabra","i-stand-alone","eden-in-the-beginning","spero","n-appoco","god-is-at-work","give-a-voice")
DEAN={'come-to-my-table','as-my-body-breaks','born-to-you','do-you-want-to-be-healed'}
F=[]
for k,v in G.items():
    x=v[0]; m=re.search(r'/album/(\w+)',x.get('u') or ''); rel=REL.get(m.group(1) if m else '',{})
    bs={y['b'] for y in v}
    title=rel.get('title') if len(v)>1 and len(bs)>1 and rel.get('title') else x['b']
    if 'scugnizzi' in x['p'].lower(): title="C'era una volta... Scugnizzi"
    if x['p'].startswith('Iossa · Unplugged'): title='Unplugged Live'
    if x['p'].startswith('Iossa · Life'): title='Life Will Always Shine'
    if x['p']=='Tiberio Gracco': title=x['t']
    if x['p']=='Robert Malka': title='Renaissance'
    if x['p']=='The Klyma': title={'2019-11-01':'Raindrops','2021-06-11':'Bali Guide','2021-09-10':'Asia'}[x['d']]
    ln=lanes(x); s=slug(title)
    who=x['p'].split(' · ')[0]
    w=[n for y in v for n in y['w']]
    if any('Vivencias' in n for n in w): who='Vivencias · Cantàmmo a Gesù!'
    size=3 if s in XL else 2 if (s in BIG or any('In evidenza' in y['g'] for y in v)) else (1 if ln[0]!='dance' else 0)
    if s=='surrender' and not x['p'].startswith('Mindshake'): size=0
    img=x.get('a') or ''
    if x['b'] in("Figlio di Re",): img=img or '/images/cg/figlio-di-re.webp'
    if size==3 and any(f['id']==s for f in F): size=0
    au=''
    if os.path.exists(f'{ROOT}/albero/audio/{s}.mp3'): au=f'/albero/audio/{s}.mp3'
    elif s in ('money','eden'): au='sc:'+x['u']  # link SoundCloud già presenti
    elif s.startswith('why-can'): au='sc:https://soundcloud.com/iossaofficial/01-amici-9-angelo-why-cant-i'
    elif s in DEAN and os.path.exists(f'{ROOT}/JesusTheGreatIAM/audio/{s}.mp3'): au=f'/JesusTheGreatIAM/audio/{s}.mp3'
    # versioni diverse con lo stesso titolo: ognuna ha la sua clip; '' = master non ancora ricevuto
    VER={('m-shalem','2024-10-15'):'/albero/audio/m-shalem-acustica.mp3',('m-shalem','2026-03-06'):'/albero/audio/m-shalem-narvaez.mp3',
         ('top-of-the-world','2014-10-27'):'/albero/audio/top-of-the-world-remix.mp3',('serena','2021-06-11'):'/albero/audio/serena-lounge.mp3',('north-to-south','2021-12-17'):'/albero/audio/north-to-south-lounge.mp3',
         ('cantammo-a-gesu','2020-03-27'):'/albero/audio/cantammo-a-gesu-demo.mp3'}
    au=VER.get((s,x['d']),au)
    if s=='m-shalem' and x['d']=='2021-05-01': au='/albero/audio/m-shalem-%s.mp3'%('es' if 'Cumple' in x['t'] else 'en')
    # il singolo del 2020 è uscito come 'Demo Version': si scrive com'è pubblicato
    if s=='cantammo-a-gesu' and x['d']=='2020-03-27': title='Cantàmmo a Gesù (Demo Version)'
    rr={q for y in v for q in y['r']}
    # 'Ho cantato' = vale ciò che ha detto Iossa (non i crediti pubblici): voce principale o featured. I soli cori stanno in 'Ho prodotto'
    MAI=('my salvation','hold a light','open my heart','we got the freedom')  # indicati come non cantati
    def cantata(y):
        r=set(y['r'])
        if y['b'].lower().startswith(MAI) or y['p'].startswith('Ecce Homo'): return False
        if 'scugnizzi' in y['p'].lower(): return True
        if 'V' in r and not y['p'].startswith('Cantàmmo'): return True
        return bool(r&{'PA','FA','RemixArtist'}) and r!={'PA','Pr','Pn'}
    sang=any(cantata(y) for y in v)
    k=('v' if sang else '')+('w' if rr&{'C','L','CW'} else '')+('p' if rr&{'Pr','CoPr','VP'} or (not sang and rr&{'BV','Choir'}) else '')
    F.append(dict(k=k,t=title,s=who,d=x['d'],y=frac(x['d']),c=ln[0],c2=ln[1] if len(ln)>1 else '',z=size,img=img,u=x.get('u') or '',au=au,id=s))
R=[24,31,50,84]
# altezza degli anni secondo l'affollamento
Y0,Y1=2010,2027
dens=collections.Counter((int(f['y']),f['c']) for f in F)
H={}
for y in range(Y0,Y1):
    H[y]=max(250,max([dens[(y,c)] for c,*_ in CATS])*24+150)
    if y==2010: H[y]=480
    if y==2011: H[y]=400
TOP=480; TOT=sum(H.values()); HW=TOT+TOP+420
def yy(t):
    a=int(t); base=HW-420-sum(H[y] for y in range(Y0,min(a,Y1)))
    return base-(t-a)*H.get(a,0)
# i rami lasciano il tronco quando nasce il genere e si aprono salendo
OFF={c[0]:(i-3)*15 for i,c in enumerate(CATS)}
FORK={c:min(HW-330,max(yy(f['y']) for f in F if f['c']==c)+520) for c,*_ in CATS}
LANE={c[0]:c[3] for c in CATS}
PH={'terzi':0.0,'dance':2.6,'pop':5.0,'chr':1.3,'cat':3.9,'nap':.6,'mus':3.2}
def env(y):
    u=max(0,min(1,(HW-y)/HW))
    return HALF*min(1,u*1.75+.04)**.85*(1-max(0,u-.84)*1.7)
def bx(c,y):
    a=max(0,min(1,(FORK[c]-y)/1500))
    e=math.sin(a*math.pi/2)**1.2
    def lane(k): return LANE[k]*env(y)+math.sin(y/390+PH[k])*330+math.sin(y/170+PH[k]*2)*50
    # napoletana e musical si attorcigliano attorno al ramo cattolico, da cui nascono
    if c in('nap','mus'): d=lane('cat')+math.sin(y/230+(0 if c=='nap' else math.pi))*(250 if c=='nap' else 340)*min(1,env(y)/900)
    else: d=lane(c)
    if c in('nap','mus'):   # prima del 2018 restano stretti al tronco, senza anse vuote
        w=max(0,min(1,(yy(2017.6)-y)/800)); d=math.sin(y/210+PH[c])*190*(1-w)+d*w
    return MID+OFF[c]*(1-e)+d*e
# testi (foglie) da albero/testi.py
exec(open(ROOT+'/albero/testi.py').read())
boxes=[];T=[]
TW=430
for n,(tid,c,t,dx,ids,nav,it,en,es) in enumerate(TESTI):
    lines=sum(math.ceil(max(len(v[2]) for v in (it,en,es))/36) for _ in [0]); h=(110 if it[1] else 50)+lines*33
    y=max(40,min(yy(t)-h/2,HW-h-60))
    x=max(40,min(W-TW-40,bx(c,yy(t))+(dx*.6 if n else dx)))
    while any(x<b[2]+20 and x+TW>b[0]-20 and y<b[3]+20 and y+h>b[1]-20 for b in boxes): y-=30
    boxes.append((x,y,x+TW,y+h)); T.append(dict(c=c,x=round(x),y=round(y),w=TW,h=h,yr={'it':it[0],'en':en[0],'es':es[0]},t={'it':it[1],'en':en[1],'es':es[1]},p={'it':it[2],'en':en[2],'es':es[2]}))
def free(x,y,r,placed):
    if not (r+10<x<W-r-10 and r+10<y<HW-200): return False
    if abs(x-MID)>env(y)+260: return False
    for bx0,by0,bx1,by1 in boxes:
        if bx0-r-8<x<bx1+r+8 and by0-r-(36 if r>40 else 8)<y<by1+r+8: return False
    return all((x-a)**2+(y-b)**2>(r+s+12)**2 and not (r>40 and s>40 and abs((y+r)-(b+s))<50 and abs(x-a)<215) for a,b,s in placed)
placed=[]
cand=sorted(((dx,dy) for dx in range(-800,801,16) for dy in range(-640,641,16)),key=lambda p:(abs(p[0])+1.7*abs(p[1])))
for f in sorted(F,key=lambda f:(-f['z'],f['y'])):
    r=R[f['z']]; side=random.choice((-1,1)); y0=yy(f['y']); x0=bx(f['c'],y0)+side*(r+24)
    for dx,dy in cand:
        x=x0+side*dx+random.uniform(-4,4); y=y0+dy; x+=bx(f['c'],y)-bx(f['c'],y0)
        if free(x,y,r,placed): break
    else: raise SystemExit('nessun posto per '+f['t'])
    placed.append((x,y,r)); f['x']=round(x); f['yw']=round(y); f['r']=r
# M' Shalem e Criature scambiati di posto (richiesta 2026-12-25): ognuno accanto al suo testo
_m=next(f for f in F if f['id']=='m-shalem' and f['z']==2 and f['y']<2020); _c=next(f for f in F if f['id']=='criature')
for k_ in('x','yw'): _m[k_],_c[k_]=_c[k_],_m[k_]
# Criature e Life Will Always Shine scambiati (richiesta 2026-12-26): Criature accanto al testo che ne parla
_l=next(f for f in F if f['id']=='life-will-always-shine')
for k_ in('x','yw'): _l[k_],_c[k_]=_c[k_],_l[k_]
print('scambio',(_m['d'],_m['x'],_m['yw']),(_c['d'],_c['x'],_c['yw']))
# Sezione Cantàmmo (richiesta 2026-12-26): La fede di Maria è dentro l'EP Figlio di Re (stessa copertina), M' Shalem
# prende il suo posto e il singolo Vieni Signor Gesù (2018, prima uscita cattolica del progetto) va al posto di M' Shalem
_ks=list(G); _ids=[f['id'] for f in F]
_fi=_ids.index('figlio-di-re'); _fe=_ids.index('la-fede-di-maria'); _fede=F[_fe]
_slot=(_m['x'],_m['yw']); _m['x'],_m['yw']=_fede['x'],_fede['yw']+12
G[_ks[_fi]]+=G.pop(_ks[_fe]); F.pop(_fe)
_v=UNO
G[_v['a']]=[_v]; L.append(_v)
F.append(dict(k='wp',t=_v['b'],s='Cantàmmo a Gesù!',d=_v['d'],y=frac(_v['d']),c='cat',c2='',z=1,img=_v['a'],u=_v['u'],au='/albero/audio/vieni-signor-gesu.mp3' if os.path.exists(f'{ROOT}/albero/audio/vieni-signor-gesu.mp3') else '',id='vieni-signor-gesu',x=_slot[0],yw=_slot[1],r=R[1]))
print('cantammo',(_m['x'],_m['yw']),_slot)
_y0=yy(2010.5); _x0=bx('pop',_y0); _r=R[1]
_occ=placed+[(f['x'],f['yw'],f['r']) for f in F]
for _dx,_dy in cand:
    _x,_yw=_x0+_dx,_y0+_dy
    if free(_x,_yw,_r,_occ): break
else: raise SystemExit('nessun posto per Cellule')
G[CEL['a']]=[CEL]; L.append(CEL)
F.append(dict(k='v',t='Cellule',s='I Ragazzi di Amici',d=CEL['d'],y=frac(CEL['d']),c='pop',c2='',z=1,img=CEL['a'],u=CEL['u'],au='/albero/audio/cellule.mp3' if os.path.exists(f'{ROOT}/albero/audio/cellule.mp3') else '',id='cellule',x=round(_x),yw=round(_yw),r=_r))
print('cellule',round(_x),round(_yw))
# rami: punti campionati (dal piede del tronco alla punta)
br=[]
for c,name,col,x in CATS:
    own=[f for f in F if f['c']==c]
    first=max(f['yw'] for f in own); last=min(f['yw'] for f in own)
    pts=[(MID+OFF[c]*2.4,HW-60),(MID+OFF[c]*1.4,HW-150),(MID+OFF[c],HW-260)]
    y=HW-320
    while y>last-90:
        pts.append((round(bx(c,y)),round(y))); y-=60
    pts.append((round(bx(c,last-100)),round(last-100)))
    br.append(dict(c=c,p=pts,fork=round(FORK[c]),first=first,last=last))
# rametti
for f in F:
    y=min(f['yw']+110,FORK[f['c']]); x=bx(f['c'],y)
    f['tw']=f"M{x:.0f},{y:.0f} Q{(x+f['x'])/2:.0f},{f['yw']+70} {f['x']},{f['yw']}"
# capitoli: anno raggiunto, testo, copertina da far sentire
def find(i): return next((n for n,f in enumerate(F) if f['id']==i),None)
CH=[]
NAV={'per altri':{'it':'per altri','en':'for others','es':'para otros'},'oggi':{'it':'oggi','en':'today','es':'hoy'}}
for n,(tid,c,t,dx,ids,nav,*_) in sorted(enumerate(TESTI),key=lambda e:e[1][2]):
    idx=[i for i in map(find,ids) if i is not None]
    CH.append(dict(l=NAV.get(nav,nav),t=n,f=idx,y=round(yy(t))))
    if len(idx)<len(ids): print('manca in',tid,ids)
# luci: oltre alle uscite principali (f), per ogni paragrafo si accendono anche le minori della stessa sezione (g)
ALL=list(G.values())
def yr(i,a,b): return a<=int(F[i]['d'][:4])<=b
def ln(i,*c): return F[i]['c'] in c or F[i]['c2'] in c
def who(i,*w): return F[i]['s'].startswith(w)
def roger(i): return any('Roger Ryan' in n for y in ALL[i] for n in y['w'])
SEZ={'primo':lambda i:yr(i,2010,2010) and ln(i,'pop'),
 'teatro':lambda i:yr(i,2010,2011),
 'dance':lambda i:yr(i,2012,2015) and ln(i,'dance'),
 'surrender':lambda i:F[i]['id'].startswith('surrender'),
 'identita':lambda i:yr(i,2015,2017) and ln(i,'pop','dance'),
 'fede':lambda i:yr(i,2016,2016),
 'voci':lambda i:yr(i,2017,2018) and 'v' not in F[i]['k'] and ln(i,'dance','terzi','pop','chr'),
 'cantammo':lambda i:yr(i,2018,2019) and ln(i,'cat'),
 'isaia':lambda i:F[i]['id']=='criature',
 'altri':lambda i:ln(i,'terzi') and not who(i,'The Klyma','Tiberio'),
 'life':lambda i:yr(i,2019,2020) and who(i,'Iossa') and ln(i,'pop','chr'),
 'roger':lambda i:roger(i) or (yr(i,2019,2021) and who(i,'Iossa') and ln(i,'pop','chr')),
 'klyma':lambda i:who(i,'The Klyma'),
 'morales':lambda i:yr(i,2021,2022) and ln(i,'dance'),
 'napoli':lambda i:yr(i,2022,2023) and ln(i,'nap'),
 'musical':lambda i:yr(i,2022,2023) and ln(i,'mus','cat'),
 'porta':lambda i:yr(i,2025,2025) and ln(i,'cat'),
 'tiberio':lambda i:who(i,'Tiberio'),
 'oggi':lambda i:yr(i,2024,2026) and ln(i,'chr','cat','terzi')}
for ch in CH:
    tid=TESTI[ch['t']][0]
    ch['g']=[i for i in range(len(F)) if i not in ch['f'] and SEZ[tid](i)]
    print(tid,len(ch['f']),len(ch['g']),end='; ')
# sezioni indicate da Angelo (2026-12-30) e, intorno alle uscite principali, le vicine con luce più tenue
def dd(i,a,b): return a<=F[i]['d']<=b
def day(i): return F[find(i)]['d']
SEZ2={'dance':lambda i:dd(i,'2012',day('surrender')) and F[i]['d']<day('surrender') and F[i]['c']!='mus',
 'fede':lambda i:dd(i,day('leap-of-faith'),day('north-to-south')),
 'voci':lambda i:dd(i,day('don-t-be-fool'),day('never-go-back')),
 'cantammo':lambda i:dd(i,'2018','2019-12-31') and ln(i,'cat')}
for ch in CH:
    tid=TESTI[ch['t']][0]; sid,url,start=SUONA[tid]; j=find(sid)
    ch['s']=j; ch['a']=(url+('#t=%g'%start if start else '')) if url else F[j]['au']
    tx=T[ch['t']]
    if j not in ch['f'] and math.hypot(F[j]['x']-tx['x']-tx['w']/2,F[j]['yw']-tx['y'])<900: ch['f'].insert(0,j)
    for extra in {'primo':['cellule'],'life':['give-a-voice'],'cantammo':['vieni-signor-gesu','figlio-di-re']}.get(tid,[]):
        if find(extra) not in ch['f']: ch['f'].append(find(extra))
    near={i for i,f in enumerate(F) for m in ch['f'] if math.hypot(f['x']-F[m]['x'],f['yw']-F[m]['yw'])<430}
    more={i for i in range(len(F)) if SEZ2.get(tid,lambda i:False)(i)}
    base_=set() if tid in('dance','fede','voci') else set(ch['g'])
    ch['g']=sorted((base_|near|more)-set(ch['f']))
    assert ch['a'],tid
FIN=dict(s=find(FINE[0]),a=FINE[1]+'#t=%d'%FINE[2])
vine=[]
for a,b,t in INTRECCI:
    y0=min(yy(t)+260,FORK[a]-200,FORK[b]-200); y1=yy(t)-240
    vine.append(dict(a=a,b=b,x0=round(bx(a,y0)),y0=round(y0),x1=round(bx(b,y1)),y1=round(y1)))
# legami veri tra le uscite: stesso brano (anche in altra lingua) o stesso progetto/artista
def base(t): return re.sub(r'\s*(\(.*?\)|\[.*?\]| - .*)','',t).strip().lower()
SAME=[('il-capolavoro','the-masterpiece','la-obra-maestra'),('gia-amato','already-loved','ya-amado'),('al-figlio-di-davide','al-hijo-de-david'),('soffia-forte','sopla-fuerte'),('toccami','tocame-senor'),('il-tuo-amor','tu-amor','outpour')]
fam=collections.defaultdict(set); art=collections.defaultdict(set)
for i,(k,v) in enumerate(G.items()):
    for y in v:
        if base(y['b'])!='eden': fam[base(y['b'])].add(i)
for n,g in enumerate(SAME): fam['=%d'%n]|={i for i,f in enumerate(F) if f['id'] in g}
for i,f in enumerate(F):
    if not f['s'].startswith('Amici'): art[f['s'].split(' · ')[0]].add(i)
links={}
for kind,groups,maxd in(('song',fam,2200),('art',art,900)):
    for g in groups.values():
        o=sorted(g,key=lambda i:(F[i]['y'],i))
        for a,b in zip(o,o[1:]):
            A,B=F[a],F[b]; d=math.hypot(A['x']-B['x'],A['yw']-B['yw'])
            if d<maxd and d>A['r']+B['r']+30 and (A['c']!=B['c'] or kind=='song'): links.setdefault((a,b),kind)
links=[[a,b,k] for (a,b),k in links.items()]
# chi sta su due categorie riceve un tralcio anche dal secondo ramo
dbl=[]
for i,f in enumerate(F):
    c=f['c2']
    if not c: continue
    y=min(f['yw']+330,FORK[c]-60); x=bx(c,y)
    if abs(x-f['x'])<1300: dbl.append([i,c,round(x),round(y)])
print('legami',len(links),'tralci doppi',len(dbl))
assert sum(len(v) for v in G.values())==len(L)-TOLTI  # meno il remix di Surrender
print('catalogo',len(L),'voci, tutte nell’albero in',len(F),'frutti')
_cv=json.load(open(ROOT+'/albero/covers.json'))
for f in F:
    if f.get('img') in _cv: f['img']=_cv[f['img']]
data=dict(links=links,dbl=dbl,vine=vine,W=W,H=round(HW),cats=CATS,br=br,f=F,txt=T,ch=CH,fin=FIN,years=[[y,round(yy(y))] for y in range(Y0,Y1)])
html=open(ROOT+'/albero/template.html').read().replace('__DATA__',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
open(ROOT+'/albero/index.html','w').write(html)
print(len(F),'frutti',collections.Counter(f['c'] for f in F),'mondo',W,round(HW),'audio',sum(1 for f in F if f['au']))
