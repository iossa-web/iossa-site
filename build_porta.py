#!/usr/bin/env python3
"""Genera UnaPortaDiSperanza/index.html (EN/IT/ES)."""
import json, sys, html as H
from pathlib import Path
ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))
from build_argentina import P, tr, same, LANGS, JS, tile
OUT = ROOT / "UnaPortaDiSperanza" / "index.html"
LYR = json.loads((ROOT / "porta_lyrics.json").read_text(encoding="utf-8"))
SCORES = "https://cantammoagesu.com/scores/"
CAT = "https://cantammoagesu.com"
SPOT = "https://open.spotify.com/album/"

T = dict(
    title=P("A door of hope", "Una porta di speranza", "Una puerta de esperanza"),
    sub=P("For Evangelization", "Per l'Evangelizzazione", "Para la Evangelización"),
    lead=P("All the inspirations born from the Cantàmmo a Gesù project!",
           "Tutte le ispirazioni nate dal progetto Cantàmmo a Gesù!",
           "¡Todas las inspiraciones nacidas del proyecto Cantàmmo a Gesù!"),
    # capitolo 1
    c1_lab=P("Live", "Dal vivo", "En vivo"),
    c1_t=P("The concert", "Il concerto", "El concierto"),
    c1_x=P("Live concert recorded on 7 January 2025 in the Basilica of San Mauro in Casoria (Naples), with Iossa's band, enriched by a string quartet and the voices of Cantàmmo a Gesù!, on the occasion of the Jubilee of Hope, with sixteen songs from the repertoire of the Neapolitan collective. Presented by Son Music Live.",
           "Concerto dal vivo registrato il 7 gennaio 2025 nella Basilica di San Mauro a Casoria (Napoli), con la band di Iossa, arricchita da quartetto d'archi e le voci di Cantàmmo a Gesù! in occasione del Giubileo della Speranza, con sedici brani del repertorio del collettivo napoletano. Presentato da Son Music Live.",
           "Concierto en vivo grabado el 7 de enero de 2025 en la Basílica de San Mauro en Casoria (Nápoles), con la banda de Iossa, enriquecida por un cuarteto de cuerdas y las voces de Cantàmmo a Gesù! con motivo del Jubileo de la Esperanza, con dieciséis canciones del repertorio del colectivo napolitano. Presentado por Son Music Live."),
    c1_v=P("The 16 songs", "I 16 brani", "Las 16 canciones"),
    # capitolo 2
    c2_lab=P("For the wedding", "Per il matrimonio", "Para el matrimonio"),
    c2_t=P("Ti farò mia sposa", "Ti farò mia sposa", "Ti farò mia sposa"),
    c2_x=P("An album on the sacrament of marriage, with songs recommended for each moment of the celebration according to the Catholic rite, inspired by the Scripture readings suggested by the Church for married couples.",
           "Album sul sacramento del matrimonio, con canti consigliati per ogni momento della celebrazione secondo il rito cattolico, ispirati alle scritture suggerite dalla Chiesa per gli sposi.",
           "Álbum sobre el sacramento del matrimonio, con cantos recomendados para cada momento de la celebración según el rito católico, inspirados en las lecturas de la Escritura que la Iglesia sugiere para los esposos."),
    guide=P("Guide for couples", "Guida per gli sposi", "Guía para los novios"),
    guide_x=P("How to choose the songs for the Catholic wedding rite.", "Come scegliere i canti per il Rito del Matrimonio cattolico.", "Cómo elegir los cantos para el rito del matrimonio católico."),
    tracks=P("Tracklist", "Tracklist", "Lista de temas"),
    listen=P("Listen to the album", "Ascolta l'album", "Escucha el álbum"),
    brochure=P("Brochure", "Brochure", "Brochure"),
    chords=P("Lyrics and chords", "Testi e accordi", "Letras y acordes"),
    lyrics=P("Lyrics", "Testo", "Letra"),
    credits=P("Credits", "Crediti", "Créditos"),
    video=P("Video", "Video", "Video"),
    # booking
    b_lab=P("Live", "Dal vivo", "En vivo"),
    b_t=P("At the service of your event", "A servizio del tuo evento", "Al servicio de tu evento"),
    b_x=P("Iossa's band is available for evangelization concerts, weddings and other events. In Italy the booking is handled by Son Music Live, who also co-produced the live album “Una Porta di Speranza” and the album “Ti farò mia Sposa”. Fill in the form and we will get back to you.",
          "La band di Iossa è disponibile per concerti di evangelizzazione, per matrimoni e altri eventi. In Italia il booking è gestito da Son Music Live, che ha anche co-prodotto l’album dal vivo “Una Porta di Speranza” e l’album “Ti farò mia Sposa”. Compila il modulo e ti ricontatteremo.",
          "La banda de Iossa está disponible para conciertos de evangelización, bodas y otros eventos. En Italia la contratación la gestiona Son Music Live, que también coprodujo el álbum en vivo “Una Porta di Speranza” y el álbum “Ti farò mia Sposa”. Completa el formulario y te responderemos."),
    f_name=P("First and last name", "Nome e cognome", "Nombre y apellido"),
    f_mail=P("Email", "Email", "Email"),
    f_tel=P("Phone (optional)", "Telefono (facoltativo)", "Teléfono (opcional)"),
    f_city=P("Country and city", "Paese e città", "País y ciudad"),
    f_type=P("Type of event", "Tipo di evento", "Tipo de evento"),
    f_t1=P("Wedding", "Matrimonio", "Boda"),
    f_t2=P("Concert in Church", "Concerto in Chiesa", "Concierto en la Iglesia"),
    f_t3=P("Other", "Altro", "Otro"),
    f_date=P("Expected date", "Data prevista", "Fecha prevista"),
    f_place=P("Venue of the celebration", "Luogo della celebrazione", "Lugar de la celebración"),
    f_msg=P("Message", "Messaggio", "Mensaje"),
    f_ok=P("I have read the <a href=\"/privacy/\">privacy notice</a> and consent to the processing of my data so that I can be contacted.",
           "Ho letto l’<a href=\"/privacy/\">informativa privacy</a> e acconsento al trattamento dei miei dati per essere ricontattato.",
           "He leído la <a href=\"/privacy/\">política de privacidad</a> y acepto el tratamiento de mis datos para que me contacten."),
    f_send=P("Send request", "Invia richiesta", "Enviar solicitud"),
    f_done=P("Request sent. We will reply as soon as possible.", "Richiesta inviata. Ti risponderemo al più presto.", "Solicitud enviada. Te responderemos lo antes posible."),
    f_err=P("Sending failed. Check the fields and try again.", "Invio non riuscito. Controlla i campi e riprova.", "No se pudo enviar. Revisa los campos e inténtalo de nuevo."),
    # musical
    m_t=P("Musicals", "I musical", "Los musicales"),
    m_go=P("Discover on cantammoagesu.com", "Scopri su cantammoagesu.com", "Descubre en cantammoagesu.com"),
    m1=P("Double album with the soundtrack of the musical on the living nativity scene of S. Maria di Montesanto: 11 songs plus the karaoke backing tracks.",
         "Doppio album con la colonna sonora del musical sul presepe vivente di S. Maria di Montesanto: 11 brani più le basi karaoke.",
         "Álbum doble con la banda sonora del musical sobre el pesebre viviente de S. Maria di Montesanto: 11 canciones más las bases de karaoke."),
    m2=P("The Way of the Cross set entirely to music, inspired by Scripture, tradition and liturgy: 21 songs. It was born from the living Way of the Cross of Montesanto.",
         "La Via Crucis interamente musicata, ispirata a Scritture, tradizione e liturgia: 21 brani. Nasce dalla Via Crucis vivente di Montesanto.",
         "El Vía Crucis íntegramente musicalizado, inspirado en la Escritura, la tradición y la liturgia: 21 canciones. Nace del Vía Crucis viviente de Montesanto."),
    # catalogo
    k_q=P("Nuje tutte 'nsieme cantàmmo a Gesù!", "Nuje tutte 'nsieme cantàmmo a Gesù!", "Nuje tutte 'nsieme cantàmmo a Gesù!"),
    k_x=P("All the songs, albums, scores and musicals of Cantàmmo a Gesù!", "Tutti i canti, gli album, gli spartiti e i musical di Cantàmmo a Gesù!", "¡Todos los cantos, álbumes, partituras y musicales de Cantàmmo a Gesù!"),
    k_go=P("Enter the catalog", "Entra nel catalogo", "Entra en el catálogo"),
    back=P("Back to the site", "Torna al sito", "Volver al sitio"),
)

# ruoli crediti (live)
CR_LIVE = [
    (P("Production", "Produzione", "Producción"), "Iossa"),
    (P("Production assistant", "Assistente di produzione", "Asistente de producción"), "Son Music Live"),
    (P("Sound engineers", "Tecnici del suono", "Técnicos de sonido"), "Davide Signoriello, Marco Vitale"),
    (P("Mix and master", "Mix e master", "Mezcla y masterización"), "Stefano Formato"),
    (P("Band", "Band", "Banda"), "Ciro Cino (piano), Paolo Pironti (sax), Daniele De Iulio (percussion)"),
    (P("Strings", "Archi", "Cuerdas"), "Ludovica Ambroselli, Vittorio Sbordone (violin), Marilena De Martino (viola), Artan Tauzi (cello)"),
    (P("Voices", "Voci", "Voces"), "Angelo Iossa, Dylan Varriale, Giuseppe Ostrowski, Francesco De Vita, Chiara Granato"),
    (P("Recorded at", "Registrato a", "Grabado en"), "Basilica di San Mauro, Casoria (NA), 7 January 2025"),
    (P("Video", "Video", "Video"), "Alfredo Di Rubbo (Di Rubbo Studio)"),
]
CR_SPOSA = [
    (P("Vieni dal libano", "Vieni dal libano", "Vieni dal libano"), "Kiko Argüello · arr., prod., mix Iossa · voice Chiara Granato · guitar Emilio Lanza"),
    (P("Ave Maria", "Ave Maria", "Ave Maria"), "J. S. Bach, Charles Gounod (Latin version) · arr., voice, programming Iossa"),
    (P("Ti farò mia sposa", "Ti farò mia sposa", "Ti farò mia sposa"), "Iossa (music, lyrics, voice) · piano Roger Ryan"),
    (P("La mia famiglia", "La mia famiglia", "La mia famiglia"), "Iossa · lyrics Valerio Zizolfi · guitar Dylan Varriale"),
    (P("Per un breve istante", "Per un breve istante", "Per un breve istante"), "Iossa · guitar Raffaele Carboni · choirs Sara Russo, Daniele Di Rosa"),
    (P("Io accolgo te", "Io accolgo te", "Io accolgo te"), "Stefano La Porta (original music and lyrics) · adaptation Iossa, Valerio Zizolfi · voice Chiara Granato"),
    (P("M' Shalem (Acoustic)", "M' Shalem (Acoustic)", "M' Shalem (Acoustic)"), "Iossa · lyrics Valerio Zizolfi, Francesco Diana · guitar Dylan Varriale"),
    (P("Production", "Produzione", "Producción"), "Iossa"),
    (P("Mix and master", "Mix e master", "Mezcla y masterización"), "Stefano Formato"),
    (P("Scripture", "Passi biblici", "Pasajes bíblicos"), "Ct 3,4; Os 2,21; Mt 7,24; Is 62,4; Mt 19,6; Ef 5,25"),
]

# 16 brani del concerto, nell'ordine dell'album
LIVE = [
    ("6hxuDrUh5L0", "Ammore è 'o nomme tuojo"), ("x1wus3K0PJo", "Alleluia (Loda il Signore)"), ("IUDfID7Fo1k", "Vieni dal Libano"),
    ("W9SuOVVnLKk", "Per un breve istante"), ("5oFt0A9xiZU", "Tu sei l'Eternità"), ("Rbin5MBdvvw", "La mia famiglia"),
    ("MLucWv5b4DY", "Ti farò mia sposa"), ("OxN5lC7NokY", "Shalom Lakh Miryam"), ("XpItlgSVedE", "Montesanto"),
    ("PzytNKQl23M", "Figlio di Re"), ("kVxHPcooO5U", "Liberi"), ("21PCAyawGr0", "Vai, vai"),
    ("MsniiDPZLNE", "Il Bambino Gesù"), ("QH1LzIJsO3U", "Cantàmmo a Gesù"), ("S78HjUex-qY", "M' Shalem"), ("xo7kr1sVo5A", "'A Fede 'e Maria"),
]
# brani dell'album Ti farò mia sposa: (nome, chiave testo, video, ruolo nel rito)
SPOSA = [
    ("Vieni dal libano", "vieni dal libano", "YX32fzKjOvI",
     P("Entrance song, in place of the wedding march", "Canto d'ingresso, sostituisce la marcia nuziale", "Canto de entrada, sustituye a la marcha nupcial")),
    ("Ave Maria", "ave maria (bach-gounod)", None,
     P("Prayer to Mary (optional), traditionally before the liturgy or as the final song", "Momento di preghiera a Maria (facoltativo), tradizionalmente prima della liturgia o come canto finale", "Momento de oración a María (opcional), tradicionalmente antes de la liturgia o como canto final")),
    ("Ti farò mia sposa", "ti farò mia sposa", "_wnG6MS3dpY",
     P("Veiling of the couple (optional, with the Ordinary's permission), followed by the nuptial blessing", "Imposizione del velo sugli sposi (facoltativo, con il permesso dell'Ordinario), segue la benedizione nuziale", "Imposición del velo a los esposos (opcional, con permiso del Ordinario), sigue la bendición nupcial")),
    ("La mia famiglia", "la mia famiglia", "DVUggh4NIys",
     P("Offertory or communion song", "Canto d'offertorio o di comunione", "Canto de ofertorio o de comunión")),
    ("Per un breve istante", "per un breve istante", "xgx3XWMLEas",
     P("Communion song", "Canto di comunione", "Canto de comunión")),
    ("Io accolgo te", "io accolgo te", None,
     P("Song for the signing", "Canto alle firme", "Canto para las firmas")),
    ("M' Shalem (Acoustic)", None, "ZCmD5gbqy1E",
     P("Song after communion", "Canto dopo la comunione", "Canto después de la comunión")),
]


def arrow(d):
    return f'<button class="po-ar po-{d}" type="button" aria-label="{"Previous" if d == "l" else "Next"}" data-d="{-1 if d == "l" else 1}">{"‹" if d == "l" else "›"}</button>'


def credits(rows):
    body = "".join(f"<div><dt>{tr(k)}</dt><dd>{H.escape(v)}</dd></div>" for k, v in rows)
    return f'<details class="dt"><summary>{tr(T["credits"])}</summary><dl class="cr">{body}</dl></details>'


ICONS = json.loads((ROOT / "porta_icons.json").read_text(encoding="utf-8"))
AMZ = "https://music.amazon.com/search/"


def stores(sp, ap, q):
    import urllib.parse
    items = [("Spotify", "sp", SPOT + sp), ("Apple Music", "ap", ap), ("Amazon Music", "am", AMZ + urllib.parse.quote(q))]
    return '<div class="po-st">' + "".join(
        f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{ICONS[k]}"/></svg></a>' for n, k, u in items) + "</div>"


def track(i, name, lk, vid):
    inner = ""
    if vid:
        inner += tile(vid, name)
    if lk and lk in LYR:
        inner += f'<pre class="ly" lang="it">{H.escape(LYR[lk]["text"])}</pre>'
    head = f'<span class="po-n">{i}</span><span class="po-tn">{H.escape(name)}</span>'
    if not inner:
        return f'<div class="po-trk po-nolist"><div class="po-sum">{head}</div></div>'
    return f'<details class="po-trk"><summary class="po-sum">{head}<span class="po-pl" aria-hidden="true">+</span></summary><div class="po-body">{inner}</div></details>'


def build():
    OUT.parent.mkdir(exist_ok=True)
    lang_btns = "".join(f'<button type="button" data-lang="{l}" aria-pressed="false">{l.upper()}</button>' for l in LANGS)
    car = "".join(tile(v, n, n) for v, n in LIVE)
    sposa = "".join(track(i + 1, n, lk, v) for i, (n, lk, v, _r) in enumerate(SPOSA))
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Una porta di speranza · Iossa</title>
<meta name="description" content="Una porta di speranza: the live concert and the wedding album Ti farò mia sposa, by Iossa and Cantàmmo a Gesù!">
<link rel="icon" href="/images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Hanken+Grotesk:wght@400;600&family=Montserrat:ital,wght@0,600;0,800;1,600&display=swap" rel="stylesheet">
<script>
(function(){{var d=document.documentElement,ok={{en:1,it:1,es:1}},l='en';
try{{var q=new URLSearchParams(location.search).get('lang'),s=localStorage.getItem('lang'),
n=((navigator.languages&&navigator.languages[0])||navigator.language||'en').slice(0,2).toLowerCase();
l=ok[q]?q:ok[s]?s:ok[n]?n:'en';}}catch(e){{}}
d.lang=l;d.className='js';}})();
</script>
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/porta.css">
</head>
<body class="ar po">
<header class="top sc">
  <a class="brand" href="/" aria-label="IOSSA"><img src="/assets/iossa-wordmark.svg" alt="IOSSA" width="2082" height="1896"></a>
  <div class="tools"><div class="langs" role="group" aria-label="Language">{lang_btns}</div></div>
</header>
<main>
<section class="ar-hero po-hero">
  <video class="ar-vid" muted loop playsinline preload="none" poster="/assets/video/porta-poster.jpg" aria-hidden="true"><source src="/assets/video/porta-loop.webm" type="video/webm"><source src="/assets/video/porta-loop.mp4" type="video/mp4"></video>
  <div class="ar-hin wrap"><p class="ar-eb">{tr(T["sub"])}</p><h1>{tr(T["title"])}</h1><p class="po-lead">{tr(T["lead"])}</p></div>
</section>

<section class="po-c1" id="concerto">
 <div class="wrap">
  <div class="po-head">
   <img class="po-cov" src="/images/porta/porta-cover.webp" width="480" height="480" alt="Una Porta di Speranza (Live)" loading="lazy">
   <div><p class="po-lab">{tr(T["c1_lab"])}</p><h2>{tr(T["c1_t"])}</h2><p class="po-tx">{tr(T["c1_x"])}</p></div>
  </div>
  <h3 class="po-h3">{tr(T["c1_v"])}</h3>
  <div class="po-carw">{arrow("l")}<div class="po-car" id="car">{car}</div>{arrow("r")}</div>
  {stores("03vYN2wANdQWDmhBCoMqvk", "https://music.apple.com/it/album/una-porta-di-speranza-live/1868626755", "Una Porta di Speranza (Live) Cantàmmo a Gesù")}
  <div class="dts">{credits(CR_LIVE)}</div>
 </div>
</section>

<section class="po-c2" id="sposa">
 <div class="wrap">
  <div class="po-head po-head2">
   <img class="po-cov po-bro" src="/images/porta/brochure-center.webp" width="863" height="1671" alt="Ti farò mia sposa" loading="lazy">
   <div><p class="po-lab">{tr(T["c2_lab"])}</p><h2>{tr(T["c2_t"])}</h2><p class="po-tx">{tr(T["c2_x"])}</p>
    <h3 class="po-h3">{tr(T["guide"])}</h3>
    {tile("Jhm4BmY91Cs", "Guida per gli sposi")}</div>
  </div>
  <h3 class="po-h3">{tr(T["tracks"])}</h3>
  <div class="po-trks">{sposa}</div>
  {stores("5Cq4RZ90ZeaHY23kMDH9wv", "https://music.apple.com/it/album/ti-far%C3%B2-mia-sposa/1868680898", "Ti farò mia sposa Cantàmmo a Gesù")}
  <div class="ar-act"><a class="btn ghost l" lang="it" href="{SCORES}ti-faro-mia-sposa-brochure.pdf" target="_blank" rel="noopener">{T["brochure"]["it"]} PDF ↗</a>
  <a class="btn ghost" href="{SCORES}ti-faro-mia-sposa-album-testi-accordi.pdf" target="_blank" rel="noopener">{tr(T["chords"])} PDF ↗</a></div>
  <div class="dts">{credits(CR_SPOSA)}</div>
 </div>
</section>

<section class="po-book" id="booking">
 <div class="wrap">
  <p class="po-lab">{tr(T["b_lab"])}</p><h2>{tr(T["b_t"])}</h2>
  <div class="po-bk"><p class="po-tx">{tr(T["b_x"])}</p><img class="po-sml" src="/images/porta/son-music-live.webp" width="386" height="209" alt="Son Music Live" loading="lazy"></div>
  <form class="po-form" id="bform" novalidate>
   <div class="g2"><label>{tr(T["f_name"])}<input name="name" required autocomplete="name"></label><label>{tr(T["f_mail"])}<input name="email" type="email" required autocomplete="email"></label></div>
   <div class="g2"><label>{tr(T["f_tel"])}<input name="tel" type="tel" autocomplete="tel"></label><label>{tr(T["f_city"])}<input name="city" required></label></div>
   <div class="g2"><label>{tr(T["f_type"])}<select name="type"><option value="wedding" data-en="{T['f_t1']['en']}" data-it="{T['f_t1']['it']}" data-es="{T['f_t1']['es']}"></option><option value="church" data-en="{T['f_t2']['en']}" data-it="{T['f_t2']['it']}" data-es="{T['f_t2']['es']}"></option><option value="other" data-en="{T['f_t3']['en']}" data-it="{T['f_t3']['it']}" data-es="{T['f_t3']['es']}"></option></select></label><label>{tr(T["f_date"])}<input name="date" type="date"></label></div>
   <label>{tr(T["f_place"])}<input name="place"></label>
   <label>{tr(T["f_msg"])}<textarea name="msg" rows="4"></textarea></label>
   <label class="ck"><input type="checkbox" name="ok" required><span>{tr(T["f_ok"])}</span></label>
   <input type="text" name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
   <button class="sub" type="submit">{tr(T["f_send"])}</button>
   <p class="po-msg" id="bmsg" role="status" hidden></p>
  </form>
 </div>
</section>

<section class="po-mus">
 <div class="wrap">
  <a class="po-cat" href="{CAT}" target="_blank" rel="noopener">
   <img src="/images/porta/cg-logo.webp" width="900" height="553" alt="Cantàmmo a Gesù! · Musica cattolica Napoli" loading="lazy">
   <span class="q">{tr(T["k_q"])}</span><span class="x">{tr(T["k_x"])}</span><span class="go">{tr(T["k_go"])} →</span><small>cantammoagesu.com</small>
  </a>
  <p class="ar-back"><a class="btn" href="/">{tr(T["back"])}</a></p>
 </div>
</section>
</main>
<footer class="foot">Angelo Iossa © 2026 · <a href="/privacy/">Privacy</a></footer>
<script>{JS}</script>
<script>
(function(){{
var car=document.getElementById('car');
[].forEach.call(document.querySelectorAll('.po-ar'),function(b){{b.addEventListener('click',function(){{var w=car.querySelector('.yv');car.scrollBy({{left:(+b.dataset.d)*(w?w.getBoundingClientRect().width+10:300),behavior:'smooth'}})}})}});
var f=document.getElementById('bform'),m=document.getElementById('bmsg');
var ENDPOINT='https://script.google.com/macros/s/AKfycbyIMsHndwt0c_vVpyChFdAldCEQAkuDdp8PgE7KZ98s3Ix8GhcADtig4jUJkR3RIgju/exec';
function opts(){{var l=document.documentElement.lang;[].forEach.call(f.type.options,function(o){{o.textContent=o.getAttribute('data-'+l)}})}}
opts();new MutationObserver(opts).observe(document.documentElement,{{attributes:true,attributeFilter:['lang']}});
var MSG={json.dumps({k: T[k] for k in ("f_done", "f_err")}, ensure_ascii=False)};
function say(k,ok){{m.hidden=false;m.className='po-msg '+(ok?'ok':'er');m.innerHTML=['en','it','es'].map(function(l){{return '<span class="l" lang="'+l+'">'+MSG[k][l]+'</span>'}}).join('')}}
f.addEventListener('submit',function(e){{e.preventDefault();
 if(f.website.value)return;
 if(!f.name.value.trim()||!/^\\S+@\\S+\\.\\S+$/.test(f.email.value)||!f.city.value.trim()||!f.ok.checked){{say('f_err',false);return}}
 if(!ENDPOINT){{say('f_err',false);return}}
 var o={{name:f.name.value,email:f.email.value,tel:f.tel.value,city:f.city.value,type:f.type.value,date:f.date.value,place:f.place.value,msg:f.msg.value,website:f.website.value,lang:document.documentElement.lang}};
 fetch(ENDPOINT,{{method:'POST',headers:{{'Content-Type':'text/plain;charset=utf-8'}},body:JSON.stringify(o)}}).then(function(r){{return r.json()}}).then(function(j){{if(j&&j.ok){{say('f_done',true);f.reset()}}else say('f_err',false)}}).catch(function(){{say('f_err',false)}})}});
}})();
</script>
</body>
</html>
"""
    OUT.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build(); print("ok")
