#!/usr/bin/env python3
"""Genera MusicaCatolicaArgentina/index.html (EN/IT/ES)."""
import json, html as H
from pathlib import Path
ROOT = Path(__file__).parent
OUT = ROOT / "MusicaCatolicaArgentina" / "index.html"
LANGS = ("en", "it", "es")
LYR = json.loads((ROOT / "argentina_lyrics.json").read_text(encoding="utf-8"))
SCORES = "https://cantammoagesu.com/scores/"
MCN = "https://madredelcantonuovo.musica.ar"


def P(en, it, es): return {"en": en, "it": it, "es": es}
def tr(d, tag="span"): return "".join(f'<{tag} class="l" lang="{l}">{d[l]}</{tag}>' for l in LANGS)
def same(s): return P(s, s, s)


UI = dict(
    title=P("Catholic Music in Argentina", "Musica Cattolica in Argentina", "Música Católica en Argentina"),
    sub=P("For Evangelization", "Per l'Evangelizzazione", "Para la Evangelización"),
    intro=[
        P("Since 2023 Argentina has been my home, the land that welcomed me. Here I want to carry on my ministry of evangelization through Catholic music, composed for prayer or for the liturgy.",
          "Dal 2023 l'Argentina è la mia casa, la terra che mi ha accolto. Qui voglio portare avanti il mio ministero di evangelizzazione attraverso la musica cattolica, composta per la preghiera o per la liturgia.",
          "Desde 2023 Argentina es mi casa, la tierra que me recibió. Aquí quiero continuar mi ministerio de evangelización a través de la música católica, compuesta para la oración o para la liturgia."),
        P("In 2025 I met the producer Jonatan Narváez at the event Salve, held on 6 October in Rosario, where we recorded a few songs in acoustic.",
          "Nel 2025 ho conosciuto il produttore Jonatan Narváez in occasione dell'evento Salve, tenuto il 6 ottobre a Rosario, dove abbiamo registrato alcuni brani in acustico.",
          "En 2025 conocí al productor Jonatan Narváez en el evento Salve, realizado el 6 de octubre en Rosario, donde grabamos algunas canciones en acústico."),
        P("Other collaborations are born and grow in Tandil, where I live, like the collective project Vivencias. The studio Madre del Canto Nuovo – Casa de Música Tandil wants to be the home of many projects like these, in person and remotely. Come and visit us or <a href=\"/#contact\">get in touch</a>!",
          "Altre collaborazioni nascono e crescono a Tandil, dove vivo, come il progetto collettivo Vivencias. Lo studio Madre del Canto Nuovo – Casa de Música Tandil vuole essere la casa di tanti progetti di questo tipo, da vicino e da remoto. Vieni a trovarci o <a href=\"/#contact\">mettiti in contatto</a>!",
          "Otras colaboraciones nacen y crecen en Tandil, donde vivo, como el proyecto colectivo Vivencias. El estudio Madre del Canto Nuovo – Casa de Música Tandil quiere ser la casa de muchos proyectos como estos, de cerca y a distancia. ¡Ven a visitarnos o <a href=\"/#contact\">ponte en contacto</a>!"),
    ],
    h_jon=P("Four songs with Jonatan Narváez", "Quattro brani con Jonatan Narváez", "Cuatro canciones con Jonatan Narváez"),
    jon_s=P("Recorded live in Rosario with the Argentine producer.", "Registrati dal vivo a Rosario con il produttore argentino.", "Grabadas en vivo en Rosario con el productor argentino."),
    h_more=P("More Catholic music in Spanish", "Altra musica cattolica in spagnolo", "Más música católica en español"),
    watch=P("Watch on YouTube", "Guarda su YouTube", "Ver en YouTube"),
    credits=P("Credits", "Crediti", "Créditos"),
    lyrics=P("Lyrics", "Testo", "Letra"),
    chords=P("Chords", "Accordi", "Acordes"),
    curio=P("About the song", "Sul brano", "Sobre la canción"),
    back=P("Back to the site", "Torna al sito", "Volver al sitio"),
    mcn=P("Madre del Canto Nuovo", "Madre del Canto Nuovo", "Madre del Canto Nuovo"),
)
R = dict(  # ruoli crediti
    music=P("Music", "Musica", "Música"), mt=P("Music and lyrics", "Musica e testo", "Letra y música"), melody=P("Melody", "Melodia", "Melodía"), text=P("Lyrics", "Testo", "Texto"),
    es=P("Spanish text", "Testo spagnolo", "Texto en español"), adapt=P("Spanish adaptation", "Adattamento spagnolo", "Adaptación al español"),
    prod=P("Production", "Produzione", "Producción"), cam=P("Filming", "Riprese", "Cámaras"),
    mix=P("Mix and video editing", "Mix e montaggio video", "Mezcla y edición del video"), mm=P("Mix and master", "Mix e master", "Mezcla y masterización"),
    rec=P("Recorded at", "Registrato a", "Grabado en"), voices=P("Voices", "Voci", "Voces"), sing=P("Lead vocals", "Voci soliste", "Voces solistas"),
    cori=P("Backing vocals", "Cori", "Coros"), gtr=P("Guitar", "Chitarra", "Guitarra"), fl=P("Flute", "Flauto", "Flauta"),
    arr=P("Arrangement, co-production, piano, guitar, programming", "Arrangiamento, coproduzione, pianoforte, chitarra, programmazione", "Arreglos, coproducción, piano, guitarra, programación"),
    bass=P("Bass", "Basso", "Bajo"), perc=P("Percussion", "Percussioni", "Percusión"), art=P("Artwork", "Artwork", "Arte"),
    vp=P("Voice and programming", "Voce e programmazione", "Voz y programación"), refs=P("Scripture", "Passi biblici", "Pasajes bíblicos"),
    p=P("℗", "℗", "℗"),
)
SEM = "Seminario San Carlos Borromeo, Capitán Bermúdez, Santa Fe (Argentina)"


def cr(*rows): return rows
def D(en, it, es): return P(en, it, es)


SONGS_JON = [
    dict(id="dime", img="dime", yt="qTJvy2-AUqA", name="Dime solo una palabra", date=D("6 November 2025", "6 novembre 2025", "6 de noviembre de 2025"),
         meta=D("Song by Riccardo Sansone · Spanish text by Angelo Iossa", "Canto di Riccardo Sansone · testo spagnolo di Angelo Iossa", "Canto de Riccardo Sansone · texto en español de Angelo Iossa"),
         text=D("The Spanish version of a song inspired by the words of the centurion in Matthew 8:8.", "La versione spagnola di un canto ispirato alle parole del centurione in Matteo 8,8.", "La versión en español de un canto inspirado en las palabras del centurión en Mateo 8,8."),
         curio=D("Filmed and recorded at the San Carlos Borromeo seminary in Capitán Bermúdez, Santa Fe.", "Girato e registrato al seminario San Carlos Borromeo di Capitán Bermúdez, Santa Fe.", "Filmada y grabada en el seminario San Carlos Borromeo de Capitán Bermúdez, Santa Fe."),
         credits=[("music", same("Riccardo Sansone")), ("es", same("Angelo Iossa")), ("cam", same("Julieta Oliva")), ("mix", same("Jonatan Narváez")), ("rec", same(SEM)), ("p", same("CODIA"))],
         lyr="dime", chords="dime-solo-una-palabra-acordes.pdf"),
    dict(id="mshalem", img="mshalem", yt="dyzqTS26n0c", name="M' Shalem (Todo se cumple en Ti)", date=D("6 March 2026", "6 marzo 2026", "6 de marzo de 2026"),
         meta=D("Music by Angelo Iossa · with Jonatan Narváez", "Musica di Angelo Iossa · con Jonatan Narváez", "Música de Angelo Iossa · con Jonatan Narváez"),
         text=D("The Spanish version of M' Shalem, on the last words of Jesus on the cross (John 19:30).", "La versione spagnola di M' Shalem, sulle ultime parole di Gesù in croce (Giovanni 19,30).", "La versión en español de M' Shalem, sobre las últimas palabras de Jesús en la cruz (Juan 19,30)."),
         curio=D("“M' Shalem” means “it is finished” (John 19:30). The song was born from a catechesis by Fr. Rosario Graziosi in 2017 and from the living Way of the Cross of Montesanto. First released in Italian in 2019; this is the Spanish version with Jonatan, filmed live.",
              "«M' Shalem» significa «è compiuto» (Giovanni 19,30). Il canto nasce da una catechesi di padre Rosario Graziosi del 2017 e dalla Via Crucis vivente di Montesanto. È uscito per la prima volta in italiano nel 2019; questa è la versione spagnola con Jonatan, girata dal vivo.",
              "«M' Shalem» significa «está cumplido» (Juan 19,30). El canto nace de una catequesis del padre Rosario Graziosi en 2017 y del Vía Crucis viviente de Montesanto. Salió por primera vez en italiano en 2019; esta es la versión en español con Jonatan, filmada en vivo."),
         credits=[("melody", same("Angelo Iossa")), ("text", same("Angelo Iossa, Francesco Diana, Valerio Zizolfi")), ("adapt", same("Angelo Iossa, Verónica Scarpa, Graciela Bertuccelli")), ("cam", same("Julieta Oliva")), ("mix", same("Jonatan Narváez")), ("rec", same(SEM)), ("p", same("CODIA"))],
         lyr="mshalem", chords="mshalem-todo-se-cumple-en-ti-letras-acordes.pdf"),
    dict(id="voce", img="voce-maria", yt="cF9F0t2-Mo4", name="La Voce di Maria", date=D("7 December 2025", "7 dicembre 2025", "7 de diciembre de 2025"),
         meta=D("Song by Paolo Bisonni and Roberta Torresi", "Canto di Paolo Bisonni e Roberta Torresi", "Canto de Paolo Bisonni y Roberta Torresi"),
         text=D("A Marian song, in Italian, in the version by Iossa and Jonatan Narváez.", "Un canto mariano, in italiano, nella versione di Iossa e Jonatan Narváez.", "Un canto mariano, en italiano, en la versión de Iossa y Jonatan Narváez."),
         curio=None,
         credits=[("mt", same("Paolo Bisonni, Roberta Torresi")), ("prod", same("Angelo Iossa, Jonatan Narváez")), ("cam", same("Julieta Oliva")), ("mix", same("Jonatan Narváez")), ("rec", same(SEM)), ("p", same("CODIA"))],
         lyr="voce", lyl="it", chords=None),
    dict(id="pescador", img="pescador", yt="cvJZovdwTHg", name="Pescador de Hombres", date=D("30 July 2026", "30 luglio 2026", "30 de julio de 2026"),
         meta=D("Song by Cesáreo Gabaráin · Iossa and Jonatan Narváez", "Canto di Cesáreo Gabaráin · Iossa e Jonatan Narváez", "Canto de Cesáreo Gabaráin · Iossa y Jonatan Narváez"),
         text=D("A song about Jesus calling us to follow Him: leave our boat and become an instrument of His love.", "Un canto sulla chiamata di Gesù a seguirlo: lasciare la propria barca per essere strumento del suo amore.", "Un canto sobre la llamada de Jesús a seguirlo: dejar la barca y ser instrumento de su amor."),
         curio=D("Cesáreo Gabaráin published it in 1979 (Ediciones Paulinas). In El Salvador, Saint John Paul II sang it in Spanish with the faithful.", "Cesáreo Gabaráin la pubblicò nel 1979 (Ediciones Paulinas). In El Salvador san Giovanni Paolo II la cantò in spagnolo insieme ai fedeli.", "Cesáreo Gabaráin la publicó en 1979 (Ediciones Paulinas). En El Salvador, san Juan Pablo II la cantó en español con los fieles."),
         credits=[("mt", same("Cesáreo Gabaráin")), ("prod", same("Angelo Iossa, Jonatan Narváez")), ("p", same("CODIA"))],
         lyr="pescador", lyc="© 1979 Cesáreo Gabaráin, Ediciones Paulinas", chords=None),
]
SONGS_MORE = [
    dict(id="aleluya", img="alleluia", yts=[("_pHa3HVVCmU", "ES"), ("0HE_UsAAPlY", "EN"), ("R3SUTHuntDI", "IT")], name="Aleluya (Alaba al Señor)", date=D("31 January 2025", "31 gennaio 2025", "31 de enero de 2025"),
         meta=D("Music and text by Angelo Iossa", "Musica e testo di Angelo Iossa", "Música y texto de Angelo Iossa"),
         text=D("Praise in three languages: the song “Alleluia” exists in Italian, English and Spanish.", "Lode in tre lingue: il brano «Alleluia» esiste in italiano, inglese e spagnolo.", "Alabanza en tres idiomas: la canción «Alleluia» existe en italiano, inglés y español."),
         curio=D("The words follow Psalms 146, 117 and 150.", "Le parole seguono i Salmi 146, 117 e 150.", "Las palabras siguen los Salmos 146, 117 y 150."),
         credits=[("music", same("Angelo Iossa")), ("arr", same("Ciro Cino")), ("bass", same("Roberto Bozza")), ("perc", same("Simone Formato")), ("mm", same("Stefano Formato"))],
         lyr="aleluya", chords=None),
    dict(id="davide", img="davide-es", img_it="davide", yt=None,
         yts=[("1t7t3JbnsBQ", D("The Chosen", "The Chosen", "The Chosen")), ("tNGVz9_EODg", D("Choreography", "Coreografia", "Coreografía"))],
         shorts=(D("Behind the scenes", "Dietro le quinte", "Detrás de cámaras"), [("H1TJLJeAgiQ", D("The story", "La storia", "La historia")), ("GTMyz78lQqo", D("The arrangement", "L'arrangiamento", "El arreglo")), ("QgYUhA4DeSQ", D("Argentine folk dance", "Danza folklorica argentina", "Danza folklórica argentina"))]), name="Al Hijo de David", date=D("27 March 2026", "27 marzo 2026", "27 de marzo de 2026"),
         meta=D("Angelo Iossa · Spanish adaptation by Conrado Pino, Santiago Lozano and Angelo Iossa", "Angelo Iossa · adattamento spagnolo di Conrado Pino, Santiago Lozano e Angelo Iossa", "Angelo Iossa · adaptación de Conrado Pino, Santiago Lozano y Angelo Iossa"),
         text=D("The entry of Jesus into Jerusalem, Hosanna to the Son of David.", "L'ingresso di Gesù a Gerusalemme, Osanna al Figlio di Davide.", "La entrada de Jesús en Jerusalén, Hosanna al Hijo de David."),
         curio=D("Scripture: Psalm 24:7; Zechariah 9:9; Matthew 21:1-9; Isaiah 49:7-13; Isaiah 53:7.", "Passi biblici: Salmo 24,7; Zaccaria 9,9; Matteo 21,1-9; Isaia 49,7-13; Isaia 53,7.", "Pasajes bíblicos: Salmo 24,7; Zacarías 9,9; Mateo 21,1-9; Isaías 49,7-13; Isaías 53,7."),
         credits=[("text", same("Angelo Iossa")), ("adapt", same("Conrado Pino, Santiago Lozano, Angelo Iossa")), ("sing", same("Conrado Pino (Vivencias Música), Iossa")), ("cori", same("Dylan Varriale, Antonio Agata, Chiara Granato, Alessia Licciardi")), ("gtr", same("Raffaele Carboni")), ("fl", same("Santiago Lozano")), ("prod", same("Iossa")), ("mm", same("Stefano Formato")), ("art", same("Liza Maslenkova, Dylan Varriale"))],
         lyr="davide", chords="al-hijo-de-david-letra-acordes.pdf"),
    dict(id="mshalem-es", img="mshalem-es", yt="Ldg5O1_VyPA",
         shorts=(D("The story of M' Shalem", "La storia di M' Shalem", "La historia de M' Shalem"), [("CCEQr_K12Uo", D("Part 1", "Parte 1", "Parte 1")), ("ahXpp9NLyiI", D("Part 2", "Parte 2", "Parte 2")), ("qxQ1tly_VqE", D("Part 3", "Parte 3", "Parte 3")), ("wfvQlBK9db8", D("Part 4", "Parte 4", "Parte 4")), ("M1l7O8lvECM", D("What it means", "Cosa significa", "Qué significa"))]), name="M' Shalem (Todo se cumple en Ti)", date=D("1 May 2021", "1 maggio 2021", "1 de mayo de 2021"),
         meta=D("Studio version · official video on the Cantàmmo a Gesù channel", "Versione in studio · video ufficiale sul canale di Cantàmmo a Gesù", "Versión de estudio · video oficial en el canal de Cantàmmo a Gesù"),
         text=D("The studio version of the Spanish M' Shalem, on John 19:30.", "La versione in studio di M' Shalem in spagnolo, su Giovanni 19,30.", "La versión de estudio de M' Shalem en español, sobre Juan 19,30."),
         curio=D("“M' Shalem” means “it is finished” (John 19:30). The song was born from a catechesis by Fr. Rosario Graziosi in 2017 and from the living Way of the Cross of Montesanto.",
              "«M' Shalem» significa «è compiuto» (Giovanni 19,30). Il canto nasce da una catechesi di padre Rosario Graziosi del 2017 e dalla Via Crucis vivente di Montesanto.",
              "«M' Shalem» significa «está cumplido» (Juan 19,30). El canto nace de una catequesis del padre Rosario Graziosi en 2017 y del Vía Crucis viviente de Montesanto."),
         credits=[("music", same("Angelo Iossa, Valerio Zizolfi, Francesco Diana")), ("adapt", same("Angelo Iossa, Graciela Bertuccelli, Verónica Scarpa")), ("vp", same("Iossa")), ("mm", same("Stefano Formato"))],
         lyr=None, chords="mshalem-todo-se-cumple-en-ti-letras-acordes.pdf"),
]


def tile(vid, name, label=None, short=False):
    if isinstance(label, dict): label = tr(label)
    lab = f'<span class="ar-lg">{label}</span>' if label else ""
    cls = "yv ar-yt ar-sh" if short else "yv ar-yt"
    plain = H.escape(label if isinstance(label, str) else "")
    return (f'<button class="{cls}" type="button" data-id="{vid}"{" data-short=\"1\"" if short else ""} aria-label="YouTube · {H.escape(name)}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" width="480" height="360" alt="" loading="lazy"><span class="ar-play" aria-hidden="true">▶</span>{lab}</button>')


def card(s):
    cr_html = "".join(f"<div><dt>{tr(R[k])}</dt><dd>{H.escape(v['en'])}</dd></div>" for k, v in s["credits"])
    det = [f'<details class="dt"><summary>{tr(UI["credits"])}</summary><dl class="cr">{cr_html}</dl></details>']
    if s.get("lyr"):
        cp = f'<p class="lc">{H.escape(s["lyc"])}</p>' if s.get("lyc") else ""
        det.insert(0, f'<details class="dt"><summary>{tr(UI["lyrics"])}</summary><pre class="ly" lang="{s.get("lyl","es")}">{H.escape(LYR[s["lyr"]])}</pre>{cp}</details>')
    if s.get("curio"):
        det.insert(0, f'<details class="dt"><summary>{tr(UI["curio"])}</summary><p class="pray">{tr(s["curio"])}</p></details>')
    if s.get("yts"):
        vids = '<div class="ar-yts">' + "".join(tile(v, s["name"], l) for v, l in s["yts"]) + "</div>"
    elif s.get("yt"):
        vids = tile(s["yt"], s["name"])
    else:
        vids = ""
    if s.get("shorts"):
        hd, items = s["shorts"]
        vids += f'<p class="ar-sh-h">{tr(hd)}</p><div class="ar-shorts">' + "".join(tile(v, s["name"], l, True) for v, l in items) + "</div>"
    ch = f'<a class="btn ghost ar-ch" href="{SCORES}{s["chords"]}" target="_blank" rel="noopener">{tr(UI["chords"])} PDF ↗</a>' if s.get("chords") else ""
    def _im(n, l=""):
        return f'<img{l} src="/images/jon/{n}.webp" width="400" height="400" alt="{H.escape(s["name"])}" loading="lazy">'
    if s.get("img_it"):
        cov = f'<div class="ar-cov">{_im(s["img_it"], " class=l lang=it")}{_im(s["img"], " class=l lang=en")}{_im(s["img"], " class=l lang=es")}</div>'
    else:
        cov = f'<div class="ar-cov">{_im(s["img"])}</div>' if s.get("img") else ""
    return (
        f'<article class="ar-song{"" if s.get("img") else " ar-nocov"}" id="{s["id"]}">{cov}'
        f'<div class="ar-tb"><p class="meta">{tr(s["date"])}</p><h3>{H.escape(s["name"])}</h3><p class="ar-by">{tr(s["meta"])}</p>'
        f'<p class="ar-tx">{tr(s["text"])}</p>'
        f'{vids}'
        f'<div class="ar-act">{ch}</div>'
        f'<div class="dts">{"".join(det)}</div></div></article>'
    )


JS = """(function(){var r=document.documentElement;
function sl(l,st){r.lang=l;try{if(st)localStorage.setItem('lang',l)}catch(e){}[].forEach.call(document.querySelectorAll('.langs button'),function(b){b.setAttribute('aria-pressed',b.dataset.lang===l?'true':'false')})}
[].forEach.call(document.querySelectorAll('.langs button'),function(b){b.addEventListener('click',function(){sl(b.dataset.lang,true)})});sl(r.lang,false);
var hv=matchMedia('(hover:hover)').matches;
[].forEach.call(document.querySelectorAll('.yv'),function(b){var pv=null,tm=null;
function stop(){clearTimeout(tm);if(pv){pv.remove();pv=null;b.classList.remove('pv')}}
if(hv){b.addEventListener('mouseenter',function(){tm=setTimeout(function(){var id=b.dataset.id;pv=document.createElement('iframe');pv.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&mute=1&controls=0&playsinline=1&rel=0&modestbranding=1&disablekb=1'+(b.dataset.short?'':'&start=40&end=52')+'&loop=1&playlist='+id;pv.setAttribute('tabindex','-1');pv.setAttribute('aria-hidden','true');pv.allow='autoplay';b.appendChild(pv);b.classList.add('pv')},350)});b.addEventListener('mouseleave',stop)}
function ytu(f){var n=0,dn=0;function p(c,a){try{f.contentWindow.postMessage(JSON.stringify({event:'command',func:c,args:a||[]}),'*')}catch(x){}}addEventListener('message',function(e){if(e.source!==f.contentWindow||dn)return;var d;try{d=JSON.parse(e.data)}catch(x){return}if(d&&d.info&&d.info.muted===true){dn=1;p('unMute');p('setVolume',[100])}});f.addEventListener('load',function(){var t=setInterval(function(){try{f.contentWindow.postMessage(JSON.stringify({event:'listening',id:1,channel:'widget'}),'*')}catch(x){}if(++n>10)clearInterval(t)},500)})}b.addEventListener('click',function(){stop();var o=window.__ytA;if(o&&o.isConnected&&o._b)o.replaceWith(o._b);var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1&rel=0&enablejsapi=1&origin='+encodeURIComponent(location.origin);f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title='YouTube';f.className='ar-yt ar-if'+(b.dataset.short?' ar-sh':'');b.replaceWith(f);f._b=b;window.__ytA=f;ytu(f)})});
var v=document.querySelector('.ar-vid');if(v&&'IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches){new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(){})}else v.pause()})},{threshold:.2}).observe(v)}
})();"""


def build():
    OUT.parent.mkdir(exist_ok=True)
    lang_btns = "".join(f'<button type="button" data-lang="{l}" aria-pressed="false">{l.upper()}</button>' for l in LANGS)
    intro = "".join(f"<p>{tr(p)}</p>" for p in UI["intro"])
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Catholic Music in Argentina · Iossa &amp; Jonatan Narváez</title>
<meta name="description" content="Catholic songs in Spanish by Iossa with Jonatan Narváez, recorded live in Rosario, Argentina.">
<link rel="icon" href="/images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Hanken+Grotesk:wght@400;600&family=Montserrat:wght@600;800&display=swap" rel="stylesheet">
<script>
(function(){{var d=document.documentElement,ok={{en:1,it:1,es:1}},l='en';
try{{var q=new URLSearchParams(location.search).get('lang'),s=localStorage.getItem('lang'),
n=((navigator.languages&&navigator.languages[0])||navigator.language||'en').slice(0,2).toLowerCase();
l=ok[q]?q:ok[s]?s:ok[n]?n:'en';}}catch(e){{}}
d.lang=l;d.className='js';}})();
</script>
<link rel="stylesheet" href="/assets/style.css">
</head>
<body class="ar">
<header class="top sc">
  <a class="brand" href="/" aria-label="IOSSA"><img src="/assets/iossa-wordmark.svg" alt="IOSSA" width="2082" height="1896"></a>
  <div class="tools"><div class="langs" role="group" aria-label="Language">{lang_btns}</div></div>
</header>
<main>
<section class="ar-hero">
  <video class="ar-vid" muted loop playsinline preload="none" poster="/assets/video/jon-poster.jpg" aria-hidden="true"><source src="/assets/video/jon-loop.webm" type="video/webm"><source src="/assets/video/jon-loop.mp4" type="video/mp4"></video>
  <div class="ar-hin wrap"><p class="ar-eb">{tr(UI["sub"])}</p><h1>{tr(UI["title"])}</h1></div>
</section>
<div class="wrap">
  <section class="ar-intro">{intro}<a class="ar-mcn" href="{MCN}" target="_blank" rel="noopener" aria-label="Madre del Canto Nuovo · Casa de Música Tandil"><img src="/images/mcn-logo.webp" width="1000" height="1265" alt="Madre del Canto Nuovo, Casa de Música Tandil" loading="lazy"></a></section>
  <section class="ar-sec"><h2>{tr(UI["h_jon"])}</h2><p class="ar-s">{tr(UI["jon_s"])}</p><div class="ar-list">{"".join(card(s) for s in SONGS_JON)}</div></section>
  <section class="ar-sec"><h2>{tr(UI["h_more"])}</h2><div class="ar-list">{"".join(card(s) for s in SONGS_MORE)}</div></section>
  <p class="ar-back"><a class="btn" href="/">{tr(UI["back"])}</a></p>
</div>
</main>
<footer class="foot">Angelo Iossa © 2026</footer>
<script>{JS}</script>
</body>
</html>
"""
    OUT.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build(); print("ok")
