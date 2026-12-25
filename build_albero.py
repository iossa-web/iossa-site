#!/usr/bin/env python3
"""Genera albero/index.html: l'albero interattivo della discografia."""
import json,os
ROOT=os.path.dirname(os.path.abspath(__file__))
REL={r['id']:r for r in json.load(open(ROOT+'/catalogo/releases.json'))}
def art(i):
    r=REL.get(i,{})
    return r.get('img') or ('https://image-cdn-fa.spotifycdn.com/image/ab67616d00001e02'+r['h'] if r.get('h') else '')
# categorie: chiave, nome, colore
CATS=[('pop','Pop in inglese','#e9b44c'),('dance','Dance / EDM','#35c4d7'),('nap','Canzone napoletana','#e4572e'),
      ('mus','Musical','#c45ab3'),('cat','Musica cattolica','#f3efe4'),('chr','Christian music','#8f86f0'),('terzi','Scritte e prodotte per altri','#6fbf73')]
def T(i,title,sub,cats,uri=None,img=None):
    return dict(title=title,sub=sub,c=cats.split(),uri=uri or 'spotify:album:'+i,img=img or art(i))
def tr(i): return 'spotify:track:'+i
C=[]
def ch(years,title,text,nodes,queue=None,draw=None):
    C.append(dict(y=years,title=title,text=text,n=nodes,q=queue or [0],draw=draw))
ch('2010','Il primo disco',"Il mio primo disco l’ho inciso durante la mia partecipazione ad “Amici”: la canzone era stata scritta per Paolo Nutini, ma toccò a me cantarla e finì nella compilation.",
 [dict(title="Why Can't I",sub='Amici 9',c=['pop'],sc=REL['sc-amici9']['url'],uri=None,img=REL['sc-amici9']['img'])])
SC='6q1dCahsqc6eMLlxsV48Lj'
sc=T(SC,"C'era una volta... Scugnizzi",'Il musical',"mus nap")
sc['tracks']=[[tr('3ME3IFO9zXnNxFJ1knAyRD'),"'A città 'e Pulecenella"],[tr('3jfeZkntoAnzkWwXwl1rKO'),'Scetate scé'],[tr('7sDPrpEGygQv3qKrRkKjPl'),'Zoccole'],
 [tr('0lRzV5i9p5aEO1wnPoQQ8f'),'Arrangiammoce'],[tr('3tR1BiXEqXFMPvUCFBbEhE'),'Magnifica gente'],[tr('2KgNv3msVI5OiWP5tIg8TN'),'Stateve accorte']]
ch('2010 · 2011','Il teatro',"Poi dalla televisione sono finito a teatro, e partecipando al musical “C’era una volta... Scugnizzi” ho inciso per la prima volta un disco in napoletano. Non sapevo che mi avrebbe segnato, mentre già sognavo di prendere altre strade.",[sc])
ch('2012 · 2015','Il sogno pop e la dance',"Volevo diventare una star del pop internazionale, e in quell’epoca molta musica EDM (musica dance elettronica) aveva carattere e struttura pop radiofonica. Quindi ho iniziato a scrivere canzoncine pop in inglese che vari DJ producer hanno trasformato in dischi uplifting che hanno girato le radio e le discoteche. Surrender è certamente la più famosa.",
 [dict(T('52TxRbhCkwvdrQa9w9l8Fe','Surrender','Mindshake feat. Iossa','dance pop'),big=1)])
ch('2015 · 2017',"Cercando un’identità","Mentre cercavo di crearmi un’identità artistica non necessariamente legata alla musica elettronica (ripubblicando in acustico alcuni dei miei brani e pubblicando alcuni brani originali, come Here I Am, in una veste pop), ho continuato a ricevere richieste di featuring. Ne ho accettate alcune, ma era anche un periodo di riscoperta della fede per me, e non sempre desideravo lo spotlight della collaborazione. In alcuni casi ho coinvolto altri talenti vocali ed è partito un filone molto bello di brani scritti da me, ma per i quali ho curato e prodotto i vocal interpretati da altre voci.",
 [T('4MBGIjmH12nM8skN3fx31T','Here I Am','Iossa','pop'),T('2VEusUH98kl8c4E0omZcny','Unplugged Live','Iossa','pop'),T('2Jm5wAeor7jSLXOvH0n60w','Good Friends','Scritta e prodotta per altri','terzi dance')],draw='platea')
ch('2018','Cantàmmo a Gesù!',"Nel 2018 è iniziata la pubblicazione dei primi brani del progetto Cantàmmo a Gesù!, fortemente territoriale ed esplicitamente cattolico, dove, seppur dietro le quinte, ho sperimentato di nuovo con l’italiano e con il napoletano. Un’ispirazione nata in quegli anni è finita nel disco del rapper J-One, dove ho cantato in napoletano un ritornello ispirato a Isaia.",
 [T(None,'Figlio di Re','Cantàmmo a Gesù!','cat',uri=tr('6mMAPvsxlyGs0Vc3edX0gW'),img='/images/cg/figlio-di-re.webp'),T('1kY0pwJBJTVQ7c7C8c8cZc','Criature','J-One feat. Iossa','nap')])
ch('2019','Life Will Always Shine',"Nel 2019 l’album in studio da solista Life Will Always Shine e varie pubblicazioni a seguire, seppure prodotte da produttori di musica elettronica, hanno sonorità sempre meno dance-oriented e testi sempre più cristiani. È chiara la direzione in cui voglio andare. E anche nelle collaborazioni scritte o cantate per la dance è visibile questa luce nei contenuti.",
 [dict(T('09txk377745dz94BluZzsm','Life Will Always Shine','Iossa','pop chr'),big=1),T('5HkLvCRdEZUWz8UpnTFWT3',"M' Shalem",'Cantàmmo a Gesù!','cat')],draw='mic')
ch('2020 · 2021','Le canzoni si moltiplicano',"Cantàmmo a Gesù! cresce con nuovi brani. Con Don Riccardo Sansone nasce “Cambia in grazia anche il dolore”. Continuano le collaborazioni nella dance e le canzoni scritte per altri.",
 [T('0BHoAkH49CzSGLtwlmPPCP','Cantàmmo a Gesù','Cantàmmo a Gesù!','cat'),T('5P7BmHDRAOHMybEejbj2MS','Cambia in grazia anche il dolore','Don Riccardo Sansone','cat'),T('68sL1X5evERjgqOwNPHy57','Chill','Jimmy Sax feat. Iossa','dance')])
ch('2022 · 2023','I musical',"Arrivano due musical: “Rallégrati” e “M’ Shalem”. Nel 2023 mi trasferisco in Argentina.",
 [T('5g0YirorJ8Xim0iDc3fJMq','Rallégrati','Il musical','mus cat'),dict(T('5WTmWhtwnK5K3tdLN7NPFB',"M' Shalem",'Il musical','mus cat'),big=1),T('2Nj1Kcb8vx18OERuSqWcIs',"N'appoco",'Iossa','nap')])
ch('2025','Una Porta di Speranza',"“Una Porta di Speranza” è l’album dal vivo di Cantàmmo a Gesù!. Con Dean Mark Hilario Enoza nascono canzoni di preghiera in inglese, italiano e spagnolo.",
 [dict(T('03vYN2wANdQWDmhBCoMqvk','Una Porta di Speranza','Dal vivo','cat nap'),big=1),T('0xVWlqzRYKuBNIaHi8pvHv','Il Capolavoro','Iossa & Dean Mark Hilario Enoza','chr'),T('4qgqtAwMZcDUbmb7XtXXdH','Dime Solo una Palabra','Jonatan Narváez','cat')])
ch('2026','Oggi',"Con Mario Ciardullo compongo, arrangio e produco “Ecce Homo”. Con Dean Mark Hilario Enoza, Jonatan Narváez e Tiberio Gracco il lavoro continua, tra preghiera e pop.",
 [T('4Qv9phZbiRQ1Yl2Q1SxdgK','Ecce Homo','Mario Ciardullo','cat terzi'),T('37fyDMDCeIewdy218lBhnl','Come to My Table','Iossa & Dean Mark Hilario Enoza','chr'),T('5egHQT6hmsfRxBhIYs1sYt','I Stand Alone','Tiberio Gracco','pop'),T('5hvU7RIEKjWkL5eanyGaCE','Nowhere','Chris McFadden · produzione','terzi chr')])
missing=[n['title'] for c in C for n in c['n'] if not n['img']]
assert not missing,missing
data=json.dumps(dict(cats=CATS,ch=C),ensure_ascii=False).replace('</','<\\/')
html=open(ROOT+'/albero/template.html').read().replace('__DATA__',data)
open(ROOT+'/albero/index.html','w').write(html)
print(len(C),'capitoli',sum(len(c['n']) for c in C),'icone')
