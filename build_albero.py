#!/usr/bin/env python3
"""Genera albero/index.html: la discografia come un albero (tempo = altezza, genere = rami)."""
import json,os,re,math,random,unicodedata,collections
ROOT=os.path.dirname(os.path.abspath(__file__))
L=json.load(open(ROOT+'/catalogo/data.json'))
REL={r['id']:r for r in json.load(open(ROOT+'/catalogo/releases.json'))}
random.seed(7)
W=3900; MID=W/2
# rami da sinistra a destra: chiave, nome, colore, ascissa
CATS=[('terzi','Per altri cantanti','#6fbf73',640),('dance','Dance / EDM','#35c4d7',1060),('pop','Pop in inglese','#e9b44c',1530),
      ('chr','Christian music','#9a90f5',2150),('cat','Musica cattolica','#f3efe4',2720),('nap','Canzone napoletana','#e4572e',3140),('mus','Musical','#c45ab3',3420)]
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
# produzioni marginali: restano solo nel catalogo
FUORI=('Mario Ciardullo','Chris McFadden')
# per altri cantanti: solo una scelta
SCELTA=['Good Friends','Spero','Tempo ne avrai','Meraviglia','The Kingdom Is You',"C'est la vie",'Wonderful World','Hold a Light','Living Fear','Australia','Party Never Stops','Eden']
G=collections.OrderedDict()
for x in sorted(L,key=lambda x:x['d']):
    if any(f in x['p'] for f in FUORI) or re.search(r'(?i)karaoke|instrumental',x['t']): continue
    G.setdefault(x.get('a') or 'no:'+x['p']+'|'+x['b'],[]).append(x)
XL=("why-can-t-i","c-era-una-volta-scugnizzi","surrender","life-will-always-shine","m-shalem-il-musical-sulla-passione-di-gesu","una-porta-di-speranza-live")
BIG=("here-i-am","unplugged-live","rallegrati-il-musical-sulla-sacra-famiglia-di-nazaret","m-shalem","criature","come-to-my-table","il-capolavoro","al-figlio-di-davide","al-hijo-de-david","dime-solo-una-palabra","i-stand-alone","spero","n-appoco","god-is-at-work","give-a-voice")
DEAN={'come-to-my-table','as-my-body-breaks','born-to-you','do-you-want-to-be-healed'}
F=[];viste=set()
for k,v in G.items():
    x=v[0]; m=re.search(r'/album/(\w+)',x.get('u') or ''); rel=REL.get(m.group(1) if m else '',{})
    bs={y['b'] for y in v}
    title=rel.get('title') if len(v)>1 and len(bs)>1 and rel.get('title') else x['b']
    if 'scugnizzi' in x['p'].lower(): title="C'era una volta... Scugnizzi"
    if x['p'].startswith('Iossa · Unplugged'): title='Unplugged Live'
    if x['p'].startswith('Iossa · Life'): title='Life Will Always Shine'
    ln=lanes(x); s=slug(title)
    if ln[0]=='terzi':
        hit=next((t for t in SCELTA if any(slug(y['b']).startswith(slug(t)) for y in v)),None)
        if not hit or hit in viste: continue
        viste.add(hit)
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
    elif s.startswith('why-can'): au='sc:https://soundcloud.com/iossaofficial/01-amici-9-angelo-why-cant-i'
    elif s in DEAN and os.path.exists(f'{ROOT}/JesusTheGreatIAM/audio/{s}.mp3'): au=f'/JesusTheGreatIAM/audio/{s}.mp3'
    F.append(dict(t=title,s=who,d=x['d'],y=frac(x['d']),c=ln[0],c2=ln[1] if len(ln)>1 else '',z=size,img=img,u=x.get('u') or '',au=au,id=s))
R=[24,31,50,84]
# altezza degli anni secondo l'affollamento
Y0,Y1=2010,2027
dens=collections.Counter((int(f['y']),f['c']) for f in F)
H={}
for y in range(Y0,Y1):
    H[y]=max(240,max([dens[(y,c)] for c,*_ in CATS])*31+140)
    if y==2010: H[y]=480
    if y==2011: H[y]=400
TOP=200; TOT=sum(H.values()); HW=TOT+TOP+420
def yy(t):
    a=int(t); base=HW-420-sum(H[y] for y in range(Y0,min(a,Y1)))
    return base-(t-a)*H.get(a,0)
# i rami lasciano il tronco quando nasce il genere e si aprono salendo
OFF={c[0]:(i-3)*15 for i,c in enumerate(CATS)}
FORK={c:min(HW-330,max(yy(f['y']) for f in F if f['c']==c)+520) for c,*_ in CATS}
def bx(c,y):
    a=max(0,min(1,(FORK[c]-y)/1700))
    e=math.sin(a*math.pi/2)**1.25
    return MID+OFF[c]+(CX[c]-MID-OFF[c])*e+math.sin(y/230+OFF[c])*26*a
# fogliame: testi (categoria, anno, x, titolo, testo)
TXT=[
 ('pop',2010.2,880,'2010','Il primo disco',"Il mio primo disco l’ho inciso durante la mia partecipazione ad “Amici”: la canzone era stata scritta per Paolo Nutini, ma toccò a me cantarla e finì nella compilation."),
 ('mus',2011.3,2250,'2010 · 2011','Il teatro',"Poi dalla televisione sono finito a teatro, e partecipando al musical “C’era una volta... Scugnizzi” ho inciso per la prima volta un disco in napoletano. Non sapevo che mi avrebbe segnato, mentre già sognavo di prendere altre strade."),
 ('dance',2013.0,190,'2012 · 2015','Il sogno pop e la dance',"Volevo diventare una star del pop internazionale, e in quell’epoca molta musica EDM (musica dance elettronica) aveva carattere e struttura pop radiofonica. Quindi ho iniziato a scrivere canzoncine pop in inglese che vari DJ producer hanno trasformato in dischi uplifting che hanno girato le radio e le discoteche. Surrender è certamente la più famosa."),
 ('pop',2015.6,1560,'2015 · 2017','Cercando un’identità',"Mentre cercavo di crearmi un’identità artistica non necessariamente legata alla musica elettronica (ripubblicando in acustico alcuni dei miei brani e pubblicando alcuni brani originali, come Here I Am, in una veste pop), ho continuato a ricevere richieste di featuring. Ne ho accettate alcune, ma era anche un periodo di riscoperta della fede per me, e non sempre desideravo lo spotlight della collaborazione. In alcuni casi ho coinvolto altri talenti vocali ed è partito un filone molto bello di brani scritti da me, ma per i quali ho curato e prodotto i vocal interpretati da altre voci."),
 ('terzi',2018.2,120,'Per altri','Canzoni per altre voci',"Ho scritto canzoni e prodotto tracce per altri cantanti, sia di progetti pop che di musica cristiana. Ecco alcuni interessanti."),
 ('cat',2018.0,2250,'2018','Cantàmmo a Gesù!',"Nel 2018 è iniziata la pubblicazione dei primi brani del progetto Cantàmmo a Gesù!, fortemente territoriale ed esplicitamente cattolico, dove, seppur dietro le quinte, ho sperimentato di nuovo con l’italiano e con il napoletano. Un’ispirazione nata in quegli anni è finita nel disco del rapper J-One, dove ho cantato in napoletano un ritornello ispirato a Isaia."),
 ('chr',2019.5,1150,'2019','Life Will Always Shine',"Nel 2019 l’album in studio da solista Life Will Always Shine e varie pubblicazioni a seguire, seppure prodotte da produttori di musica elettronica, hanno sonorità sempre meno dance-oriented e testi sempre più cristiani. È chiara la direzione in cui voglio andare. E anche nelle collaborazioni scritte o cantate per la dance è visibile questa luce nei contenuti. In questo periodo incontro Roger Ryan: discografico, che pubblica queste uscite con la sua Aftertouch Music, e musicista produttore, coinvolto in molte produzioni di Cantàmmo a Gesù! e nell’album con Dean."),
 ('mus',2022.8,2420,'2022 · 2023','I musical',"“Rallégrati” e “M’ Shalem”. Nel 2023 mi trasferisco in Argentina."),
 ('cat',2025.2,2280,'2025','Una Porta di Speranza',"“Una Porta di Speranza” è l’album dal vivo di Cantàmmo a Gesù!."),
 ('chr',2026.3,1060,'Oggi','Le ultime cose belle',"Dean Mark Hilario Enoza, Tiberio Gracco, Vivencias e Jonatan Narváez."),
]
boxes=[];T=[]
TW=430
DX=[-560,120,-560,90,-540,160,-560,90,120,-540]
for n,(c,t,x,yr,title,text) in enumerate(TXT):
    lines=math.ceil(len(text)/36); h=110+lines*33
    y=max(40,min(yy(t)-h/2,HW-h-60))
    x=max(40,min(W-TW-40,bx(c,yy(t))+DX[n]))
    while any(x<b[2]+20 and x+TW>b[0]-20 and y<b[3]+20 and y+h>b[1]-20 for b in boxes): y-=30
    boxes.append((x,y,x+TW,y+h)); T.append(dict(c=c,x=round(x),y=round(y),w=TW,h=h,yr=yr,t=title,p=text))
def free(x,y,r,placed):
    if not (r+10<x<W-r-10 and r+10<y<HW-200): return False
    for bx0,by0,bx1,by1 in boxes:
        if bx0-r-8<x<bx1+r+8 and by0-r-8<y<by1+r+8: return False
    return all((x-a)**2+(y-b)**2>(r+s+12)**2 and not (r>40 and s>40 and abs((y+r)-(b+s))<50 and abs(x-a)<215) for a,b,s in placed)
placed=[]
cand=sorted(((dx,dy) for dx in range(-700,701,16) for dy in range(-520,521,16)),key=lambda p:(abs(p[0])+1.7*abs(p[1])))
for f in sorted(F,key=lambda f:(-f['z'],f['y'])):
    r=R[f['z']]; side=random.choice((-1,1)); y0=yy(f['y']); x0=bx(f['c'],y0)+side*(r+24)
    for dx,dy in cand:
        x=x0+side*dx+random.uniform(-4,4); y=y0+dy; x+=bx(f['c'],y)-bx(f['c'],y0)
        if free(x,y,r,placed): break
    else: raise SystemExit('nessun posto per '+f['t'])
    placed.append((x,y,r)); f['x']=round(x); f['yw']=round(y); f['r']=r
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
for lab,ti,ids,upto in [('2010',0,['why-can-t-i'],2010.6),('2010–11',1,['c-era-una-volta-scugnizzi'],2012.0),('2012–15',2,['surrender'],2015.0),
  ('2015–17',3,['here-i-am','unplugged-live'],2018.0),('2018',5,['criature'],2019.0),('2019',6,['life-will-always-shine'],2020.0),
  ('per altri',4,['spero'],2022.0),('2022–23',7,['m-shalem-il-musical-sulla-passione-di-gesu','rallegrati-il-musical-sulla-sacra-famiglia-di-nazaret'],2025.0),
  ('2025',8,['una-porta-di-speranza-live'],2026.0),('oggi',9,['come-to-my-table','al-figlio-di-davide','i-stand-alone','dime-solo-una-palabra'],2028)]:
    idx=[n for n in map(find,ids) if n is not None]
    CH.append(dict(l=lab,t=ti,f=idx,y=round(yy(min(upto,2026.999))) if upto<2028 else 0))
    if len(idx)<len(ids): print('manca in',lab,ids)
data=dict(W=W,H=round(HW),cats=CATS,br=br,f=F,txt=T,ch=CH,years=[[y,round(yy(y))] for y in range(Y0,Y1)])
html=open(ROOT+'/albero/template.html').read().replace('__DATA__',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
open(ROOT+'/albero/index.html','w').write(html)
print(len(F),'frutti',collections.Counter(f['c'] for f in F),'mondo',W,round(HW),'audio',sum(1 for f in F if f['au']))
