#!/usr/bin/env python3
"""Genera /catalogo/ (pagina non indicizzata e non linkata dal sito). Dati: catalogo/data.json."""
import pathlib

OUT = pathlib.Path(__file__).parent / "catalogo" / "index.html"

PAGE = r"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>IOSSA · Catalogo</title>
<link rel="icon" href="/images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;600&family=Montserrat:wght@800&display=swap" rel="stylesheet">
<style>
:root{--bg:#0f0f10;--card:#1a1a1c;--line:#2e2e32;--fg:#f2efe9;--mute:#a7a29a;--acc:#d9b36c}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.45 "Hanken Grotesk",system-ui,sans-serif}
.wrap{max-width:900px;margin:auto;padding:0 16px}
header{display:flex;justify-content:space-between;align-items:center;padding:18px 0 10px;gap:12px}
h1{font:800 20px Montserrat,sans-serif;text-transform:uppercase;letter-spacing:.08em;margin:0}
.langs button{background:none;border:0;color:var(--mute);font:inherit;padding:8px;cursor:pointer}
.langs button[aria-pressed=true]{color:var(--acc);font-weight:600}
.bar{position:sticky;top:0;background:var(--bg);padding:8px 0;border-bottom:1px solid var(--line);z-index:2}
input,select{width:100%;background:var(--card);color:var(--fg);border:1px solid var(--line);border-radius:8px;padding:10px;font:inherit;min-width:0}
.filters{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:8px}
@media(min-width:760px){.filters{grid-template-columns:repeat(5,1fr)}}
.meta{display:flex;justify-content:space-between;align-items:center;color:var(--mute);font-size:14px;margin:10px 0}
.meta button,#more{background:none;border:1px solid var(--line);border-radius:8px;color:var(--fg);font:inherit;padding:6px 12px;cursor:pointer}
details{border-bottom:1px solid var(--line)}
summary{list-style:none;cursor:pointer;padding:12px 0;display:grid;grid-template-columns:56px 1fr auto;gap:2px 12px;align-content:center}
.art{grid-row:1/span 3;width:56px;height:56px;border-radius:6px;object-fit:cover;background:var(--card)}
.ver a{color:var(--acc);display:inline-block;margin-top:6px}
summary::-webkit-details-marker{display:none}
summary b{font-weight:600;overflow-wrap:anywhere}
summary span{color:var(--mute);font-size:14px}
summary .y{color:var(--acc);text-align:right}
summary .s{grid-column:2/-1}
.ver{background:var(--card);border-radius:8px;padding:10px 12px;margin:0 0 10px;font-size:14px}
.ver dl{display:grid;grid-template-columns:auto 1fr;gap:2px 10px;margin:6px 0 0}
.ver dt{color:var(--mute)}
.ver dd{margin:0;overflow-wrap:anywhere}
#more{display:block;margin:16px auto}#more[hidden]{display:none}
footer{color:var(--mute);font-size:13px;padding:24px 0}
</style>
</head>
<body>
<div class="wrap">
<header><h1>Iossa · <span id="h"></span></h1><div class="langs"><button data-l="it">IT</button><button data-l="es">ES</button><button data-l="en">EN</button></div></header>
</div>
<div class="bar"><div class="wrap">
<input id="q" type="search" autocomplete="off">
</div></div>
<div class="wrap">
<div class="filters"><select id="c"></select><select id="y"></select><select id="p"></select><select id="g"></select><select id="o"></select></div>
</div></div>
<main class="wrap">
<div class="meta"><span id="n" aria-live="polite"></span><button id="reset"></button></div>
<div id="list"></div>
<button id="more" hidden></button>
<footer></footer>
</main>
<script>
const UI={
it:{h:"Catalogo",q:"Cerca titolo, artista, progetto, ruolo…",c:"Tutte le categorie",y:"Tutti gli anni",p:"Tutti i progetti",g:"Tutti i generi",o:["Più recenti","Titolo A–Z"],n:(a,b)=>a+" titoli · "+b+" crediti",reset:"Azzera",more:"Mostra altri",date:"Data",with:"Con",roles:"Ruoli",prj:"Progetto",gen:"Genere",err:"Catalogo non caricato. Ricarica la pagina.",
 cat:{s:"Artista primario (solo)",c:"Comprimario",f:"Featured",v:"Voce",w:"Autore, non cantante",p:"Produzione / tecnica",o:"Altro"}},
es:{h:"Catálogo",q:"Buscar título, artista, proyecto, rol…",c:"Todas las categorías",y:"Todos los años",p:"Todos los proyectos",g:"Todos los géneros",o:["Más recientes","Título A–Z"],n:(a,b)=>a+" títulos · "+b+" créditos",reset:"Borrar",more:"Mostrar más",date:"Fecha",with:"Con",roles:"Roles",prj:"Proyecto",gen:"Género",err:"No se pudo cargar el catálogo. Recarga la página.",
 cat:{s:"Artista principal (solo)",c:"Coprotagonista",f:"Featured",v:"Voz",w:"Autor, no intérprete",p:"Producción / técnica",o:"Otro"}},
en:{h:"Catalogue",q:"Search title, artist, project, role…",c:"All categories",y:"All years",p:"All projects",g:"All genres",o:["Newest","Title A–Z"],n:(a,b)=>a+" titles · "+b+" credits",reset:"Reset",more:"Show more",date:"Date",with:"With",roles:"Roles",prj:"Project",gen:"Genre",err:"The catalogue did not load. Reload the page.",
 cat:{s:"Primary artist (solo)",c:"Co-primary",f:"Featured",v:"Vocals",w:"Writer, not singing",p:"Production / engineering",o:"Other"}}};
const ROLES={PA:["Artista primario","Artista principal","Primary artist"],FA:["Featured","Featured","Featured"],C:["Compositore","Compositor","Composer"],L:["Autore del testo","Letrista","Lyricist"],CW:["Co-autore","Coautor","Co-writer"],Pr:["Produttore","Productor","Producer"],CoPr:["Co-produttore","Coproductor","Co-producer"],Ar:["Arrangiatore","Arreglista","Arranger"],Pg:["Programmazione","Programación","Programmer"],V:["Voce","Voz","Vocals"],BV:["Cori","Coros","Backing vocals"],Choir:["Coro","Coro","Choir"],Mx:["Mix","Mezcla","Mixing"],Ms:["Mastering","Masterización","Mastering"],En:["Fonico","Ingeniero de sonido","Engineer"],Remix:["Remixer","Remixer","Remixer"],RemixArtist:["Artista remix","Artista remix","Remix artist"],Ac:["Attore","Actor","Actor"],Pn:["Pianoforte","Piano","Piano"],Kb:["Tastiere","Teclados","Keyboards"],Uk:["Ukulele","Ukelele","Ukulele"],Synth:["Synth","Sintetizador","Synth"],Bass:["Basso","Bajo","Bass"],Gt:["Chitarra","Guitarra","Guitar"],DJ:["DJ","DJ","DJ"],VP:["Produzione vocale","Producción vocal","Vocal production"],VE:["Editor vocale","Editor de voz","Vocal editor"]};
const TAGS={"Songwriting per altri artisti":["Songwriting per altri artisti","Composición para otros artistas","Songwriting for other artists"],"Pop italiano":["Pop italiano","Pop italiano","Italian pop"],"In evidenza":["In evidenza","Destacado","Highlight"],"Christian music":["Christian music","Música cristiana","Christian music"],"Produzione per altri artisti":["Produzione per altri artisti","Producción para otros artistas","Production for other artists"],"Collaborazioni dance":["Collaborazioni dance / EDM","Colaboraciones dance / EDM","Dance / EDM collaborations"],"Musical":["Musical","Musical","Musical"],"Canzone napoletana":["Canzone napoletana","Canción napolitana","Neapolitan song"],"Pop internazionale":["Pop internazionale","Pop internacional","International pop"],"Live":["Live","En vivo","Live"],"Acustico":["Acustico","Acústico","Acoustic"],"Musica cattolica":["Musica cattolica","Música católica","Catholic music"]};
const tags=x=>x.g?x.g.split(", "):[];
const tag=v=>TAGS[v]?TAGS[v][li()]:v;
const $=id=>document.getElementById(id);
const norm=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();
const el=(tag,text,cls)=>{const e=document.createElement(tag);if(text!=null)e.textContent=text;if(cls)e.className=cls;return e};
let lang="it",data=[],limit=60,first=new Map();
const key=x=>x.k||norm(x.b)+"|"+x.p;
const li=()=>["it","es","en"].indexOf(lang);
const roles=x=>x.r.map(r=>ROLES[r]?ROLES[r][li()]:r).join(", ");
const uniq=a=>[...new Set(a)];
const fill=(id,first,pairs)=>{const s=$(id),v=s.value;s.replaceChildren(new Option(first,""),...pairs.map(([v,t])=>new Option(t,v)));s.value=v};
function setup(){
 const t=UI[lang];document.documentElement.lang=lang;$("h").textContent=t.h;$("q").placeholder=t.q;$("q").setAttribute("aria-label",t.q);
 $("reset").textContent=t.reset;$("more").textContent=t.more;
 document.querySelectorAll("[data-l]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.l===lang));
 fill("c",t.c,Object.entries(t.cat));
 fill("y",t.y,uniq([...first.values()].map(d=>d.slice(0,4)).filter(Boolean)).sort().reverse().map(v=>[v,v]));
 fill("p",t.p,uniq(data.map(x=>x.p)).sort((a,b)=>a.localeCompare(b)).map(v=>[v,v]));
 fill("g",t.g,uniq(data.flatMap(tags)).sort().map(v=>[v,tag(v)]));
 $("g").hidden=!data.some(x=>x.g);
 const o=$("o"),v=o.value||"new";o.replaceChildren(new Option(t.o[0],"new"),new Option(t.o[1],"az"));o.value=v;
}
function render(){
 const t=UI[lang],words=norm($("q").value).split(/\s+/).filter(Boolean),f={c:$("c").value,y:$("y").value,p:$("p").value,g:$("g").value};
 const own=new Map();
 if(f.p)data.filter(x=>x.p===f.p).forEach(x=>{const k=key(x),d=own.get(k);if(d===undefined||x.d&&(!d||x.d<d))own.set(k,x.d)});
 const when=x=>(f.p?own.get(key(x)):first.get(key(x)))||"";
 const hit=data.filter(x=>{
  if(f.c&&x.c!==f.c||f.p&&x.p!==f.p||f.y&&!when(x).startsWith(f.y)||f.g&&!tags(x).includes(f.g))return false;
  const s=norm([x.t,x.p,x.w.join(" "),roles(x),t.cat[x.c],tags(x).map(tag).join(" "),x.d].join(" "));
  return words.every(w=>s.includes(w))});
 const groups=new Map();
 hit.forEach(x=>{const k=key(x);(groups.get(k)||groups.set(k,[]).get(k)).push(x)});
 const list=[...groups.values()].map(v=>(v.sort((a,b)=>(a.d||"9").localeCompare(b.d||"9")),{v,title:v[0].tt||v[0].b,date:when(v[0])}));
 list.sort($("o").value==="az"?(a,b)=>a.title.localeCompare(b.title):(a,b)=>b.date.localeCompare(a.date)||a.title.localeCompare(b.title));
 $("n").textContent=t.n(list.length,hit.length);
 $("more").hidden=list.length<=limit;
 $("list").replaceChildren(...list.slice(0,limit).map(g=>{
  const d=el("details"),s=el("summary"),year=g.date.slice(0,4);
  const c=g.v.find(x=>x.a),im=el(c?"img":"span",null,"art");if(c){im.src=c.a;im.alt="";im.loading="lazy";im.width=im.height=56}
  s.append(im,el("b",g.title),el("span",year,"y"),el("span",g.v[0].p+" · "+uniq(g.v.map(x=>t.cat[x.c])).join(", ")+(g.v.length>1?" · "+g.v.length+"×":""),"s"));
  d.append(s);
  g.v.forEach(x=>{const b=el("div",null,"ver"),dl=el("dl");b.append(el("b",x.t));
   [[t.date,x.d.split("-").reverse().join("/")],[t.prj,x.p],[t.with,x.w.join(", ")],[t.roles,roles(x)],[t.gen,tags(x).map(tag).join(", ")]].forEach(([k,v])=>{if(v)dl.append(el("dt",k),el("dd",v))});
   b.append(dl);if(x.u){const a=el("a",(x.u.includes("apple.com")?"Apple Music":x.u.includes("youtube.com")?"YouTube":x.u.includes("soundcloud.com")?"SoundCloud":"Spotify")+" ↗");a.href=x.u;a.target="_blank";a.rel="noopener";b.append(a)}d.append(b)});
  return d}));
 const h=new URLSearchParams();["q","c","y","p","g"].forEach(k=>$(k).value&&h.set(k,$(k).value));if($("o").value==="az")h.set("o","az");h.set("l",lang);
 history.replaceState(null,"","#"+h);
}
const change=()=>{limit=60;render()};
["q","c","y","p","g","o"].forEach(k=>$(k).addEventListener(k==="q"?"input":"change",change));
$("reset").onclick=()=>{["q","c","y","p","g"].forEach(k=>$(k).value="");change()};
$("more").onclick=()=>{limit+=100;render()};
document.querySelectorAll("[data-l]").forEach(b=>b.onclick=()=>{lang=b.dataset.l;setup();render()});
fetch("/catalogo/data.json",{cache:"no-cache"}).then(r=>{if(!r.ok)throw 0;return r.json()}).then(j=>{
 data=j;j.forEach(x=>{const k=key(x),d=first.get(k);if(d===undefined||x.d&&(!d||x.d<d))first.set(k,x.d)});const h=new URLSearchParams(location.hash.slice(1)),n=(navigator.language||"en").slice(0,2);
 lang=UI[h.get("l")]?h.get("l"):UI[n]?n:"en";setup();
 ["q","c","y","p","g","o"].forEach(k=>{if(h.get(k))$(k).value=h.get(k)});render()
}).catch(()=>{$("list").textContent=UI[lang].err});
</script>
</body>
</html>
"""

OUT.parent.mkdir(exist_ok=True)
OUT.write_text(PAGE, encoding="utf-8")
