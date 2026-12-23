#!/usr/bin/env python3
"""Genera JesusTheGreatIAM/index.html (pagina di lavoro EN/IT/ES, stesso meccanismo lingua del sito: <span class="l" lang="xx">)."""
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "JesusTheGreatIAM" / "index.html"
LANGS = ("en", "it", "es")
BASE = "/JesusTheGreatIAM"


def tr(d, tag="span"):
    return "".join(f'<{tag} class="l" lang="{l}">{d[l]}</{tag}>' for l in LANGS)


def P(en, it, es):
    return {"en": en, "it": it, "es": es}


T = {
    "draft": P("Draft · to review with Dean", "Bozza · da sistemare con Dean", "Borrador · para revisar con Dean"),
    "line": P(
        "Twelve paintings, thirteen songs, one face: the face of Jesus, revealed with the final song.",
        "Dodici dipinti, tredici canzoni, un solo volto: quello di Gesù, che si rivela con l'ultimo brano.",
        "Doce pinturas, trece canciones, un solo rostro: el de Jesús, que se revela con la última canción.",
    ),
    "h_project": P("The project", "Il progetto", "El proyecto"),
    "intro": [
        P(
            "<i>Jesus – The Great I Am</i> is a 13-song album by Dean Mark Hilario Enoza and Iossa, a spiritual pilgrimage toward truth, healing and purpose. 13 songs, 13 names, 13 truths. Each song unveils one of the names of Jesus, drawn from Scripture, and shows who He is: not only Savior, but Shepherd, Bread of Life, Light, Bridegroom and King.",
            "<i>Jesus – The Great I Am</i> è un album di 13 canzoni di Dean Mark Hilario Enoza e Iossa, un pellegrinaggio spirituale verso la verità, la guarigione e il senso della vita. 13 canzoni, 13 nomi, 13 verità. Ogni canzone svela uno dei nomi di Gesù, tratto dalla Scrittura, e mostra chi è: non solo Salvatore, ma Pastore, Pane della Vita, Luce, Sposo e Re.",
            "<i>Jesus – The Great I Am</i> es un álbum de 13 canciones de Dean Mark Hilario Enoza e Iossa, una peregrinación espiritual hacia la verdad, la sanación y el propósito. 13 canciones, 13 nombres, 13 verdades. Cada canción revela uno de los nombres de Jesús, tomado de la Escritura, y muestra quién es Él: no solo Salvador, sino Pastor, Pan de Vida, Luz, Esposo y Rey.",
        ),
        P(
            "The songs pair real human struggles with redemptive truth, and meet the listener wherever he or she is: in doubt, despair, sin or searching. The album is both evangelistic and devotional, for those meeting Jesus for the first time and for those who have walked with Him for years. The music moves between pop, intimate acoustic moments and rock, and is meant to be heard from the first song to the last as one unfolding story.",
            "Le canzoni accostano lotte umane reali e verità che redime, e incontrano chi ascolta ovunque si trovi: nel dubbio, nella disperazione, nel peccato o nella ricerca. L'album è insieme evangelizzante e devozionale, per chi incontra Gesù per la prima volta e per chi lo segue da anni. La musica passa dal pop ai momenti acustici più intimi fino al rock, e va ascoltata dalla prima all'ultima canzone come un'unica storia.",
            "Las canciones unen luchas humanas reales con una verdad que redime, y encuentran al oyente donde esté: en la duda, la desesperación, el pecado o la búsqueda. El álbum es a la vez evangelizador y devocional, para quien conoce a Jesús por primera vez y para quien lo sigue desde hace años. La música pasa del pop a los momentos acústicos más íntimos y al rock, y está pensada para escucharse de la primera a la última canción como una sola historia.",
        ),
        P(
            "Every song has a painting by Dean as its cover, and every painting is a piece of the face of Jesus. Each song is also tied to a title of Jesus and a scene from the Gospels. The twelve paintings together form the complete portrait, which will be revealed with the last song.",
            "Ogni canzone ha per copertina un dipinto di Dean, e ogni dipinto è un frammento del volto di Gesù. Ogni brano è legato anche a un titolo di Gesù e a una scena del Vangelo. I dodici dipinti, messi insieme, compongono il ritratto completo, che sarà rivelato con l'ultimo brano.",
            "Cada canción tiene como portada una pintura de Dean, y cada pintura es un fragmento del rostro de Jesús. Cada canción está unida además a un título de Jesús y a una escena del Evangelio. Las doce pinturas juntas forman el retrato completo, que se revelará con la última canción.",
        ),
        P(
            "The songs come out one at a time, in three EPs (The Way, The Truth, The Life) plus a final hymn. Four pieces are out so far, collected in the EP <i>Come to My Table</i>.",
            "Le canzoni escono una alla volta, in tre EP (The Way, The Truth, The Life) più un inno finale. Finora sono usciti quattro tasselli, raccolti nell'EP <i>Come to My Table</i>.",
            "Las canciones salen una a una, en tres EP (The Way, The Truth, The Life) más un himno final. Hasta ahora han salido cuatro piezas, reunidas en el EP <i>Come to My Table</i>.",
        ),
        P(
            "For Dean, the album is an answered prayer: that people everywhere would know how much Jesus loves them, and that He wants to meet them at every stage of life.",
            "Per Dean l'album è una preghiera esaudita: che le persone, ovunque, sappiano quanto Gesù le ama e che vuole incontrarle in ogni stagione della vita.",
            "Para Dean, el álbum es una oración respondida: que personas en todo el mundo sepan cuánto las ama Jesús y que Él quiere encontrarse con ellas en cada etapa de la vida.",
        ),
    ],
    "h_out": P("Out so far", "Già usciti", "Ya publicados"),
    "lbl_title": P("Title of Jesus", "Titolo di Gesù", "Título de Jesús"),
    "lbl_scene": P("Painting", "Dipinto", "Pintura"),
    "lbl_part": P("Piece of the portrait", "Parte del ritratto", "Parte del retrato"),
    "lbl_stage": P("Stage of the journey", "Tappa del cammino", "Etapa del camino"),
    "lbl_scr": P("Scripture", "Scrittura", "Escritura"),
    "next_t": P("Coming next", "Prossimamente", "Próximamente"),
    "next_n": P("Eight more pieces", "Altri otto tasselli", "Ocho piezas más"),
    "next_d": P(
        "The titles have not been announced yet. The face is completed by the last song.",
        "I titoli non sono ancora annunciati. Il volto si completa con l'ultimo brano.",
        "Los títulos aún no se han anunciado. El rostro se completa con la última canción.",
    ),
    "h_team": P("Credits", "Crediti", "Créditos"),
    "cap": P("4 of 12 pieces", "4 di 12 tasselli", "4 de 12 piezas"),
    "replay": P("↻ Replay", "↻ Rivedi", "↻ Repetir"),
    "mos_label": P(
        "Mosaic of the twelve paintings that make up the face of Jesus: four are out, eight are still to be revealed.",
        "Mosaico dei dodici dipinti che compongono il volto di Gesù: quattro sono usciti, otto sono ancora da rivelare.",
        "Mosaico de las doce pinturas que forman el rostro de Jesús: cuatro ya han salido, ocho aún por revelar.",
    ),
    "listen": P("Dean on Spotify", "Dean su Spotify", "Dean en Spotify"),
    "h_listen": P("Listen", "Ascolta", "Escucha"),
    "foot": P(
        "Sources: the album's concept and credits documents, and Spotify. Working page, not indexed.",
        "Fonti: i documenti di concept e crediti dell'album, e Spotify. Pagina di lavoro, non indicizzata.",
        "Fuentes: los documentos de concepto y créditos del álbum, y Spotify. Página de trabajo, no indexada.",
    ),
    "back": P("← IOSSA", "← IOSSA", "← IOSSA"),
}

TEAM = [
    (P("Concept, paintings, executive production", "Ideazione, dipinti, produzione esecutiva", "Concepto, pinturas, producción ejecutiva"),
     P("Dean Mark Hilario Enoza", "Dean Mark Hilario Enoza", "Dean Mark Hilario Enoza")),
    (P("Voice and co-writing", "Voce e coautore", "Voz y coautor"), P("Iossa", "Iossa", "Iossa")),
    (P("Production", "Produzione", "Producción"), P("Dean Mark Hilario Enoza, Iossa, Stefano Formato", "Dean Mark Hilario Enoza, Iossa, Stefano Formato", "Dean Mark Hilario Enoza, Iossa, Stefano Formato")),
    (P("Recording, mix, mastering, guitars", "Registrazione, mix, mastering, chitarre", "Grabación, mezcla, masterización, guitarras"),
     P("Stefano Formato · STEMS Recording Studio, Naples", "Stefano Formato · STEMS Recording Studio, Napoli", "Stefano Formato · STEMS Recording Studio, Nápoles")),
    (P("Piano and keyboards (some songs)", "Piano e tastiere (alcuni brani)", "Piano y teclados (algunas canciones)"), P("Roger Ryan", "Roger Ryan", "Roger Ryan")),
    (P("Drums", "Batteria", "Batería"), P("Simone Formato", "Simone Formato", "Simone Formato")),
    (P("Bass", "Basso", "Bajo"), P("Roberto Bozza", "Roberto Bozza", "Roberto Bozza")),
]

TRACKS = [
    dict(
        img="dean-table", name="Come to My Table",
        meta=P("EP · Aug 2026", "EP · ago 2026", "EP · ago 2026"),
        title=P("Jesus the Bread of Life", "Gesù, il Pane della Vita", "Jesús, el Pan de Vida"),
        scene=P("The Last Supper: the breaking of bread", "L'Ultima Cena: lo spezzare del pane", "La Última Cena: el partir del pan"),
        part=P("Ear and cheek", "Orecchio e guancia", "Oreja y mejilla"),
        stage=P("Spiritual nourishment", "Nutrimento spirituale", "Alimento espiritual"),
        text=P(
            "A cry from someone who has tried everything the world can give and is still empty, until he meets Jesus, the Bread of Life. Only Christ can satisfy the deepest hunger of the soul, and He does it at His table, with fullness, restoration and peace.",
            "Il grido di chi ha provato tutto ciò che il mondo può dare ed è rimasto vuoto, fino all'incontro con Gesù, il Pane della Vita. Solo Cristo sazia la fame più profonda dell'anima, e lo fa alla sua tavola, con pienezza, ristoro e pace.",
            "El clamor de quien ha probado todo lo que el mundo puede dar y sigue vacío, hasta que encuentra a Jesús, el Pan de Vida. Solo Cristo sacia el hambre más profunda del alma, y lo hace en su mesa, con plenitud, restauración y paz.",
        ),
        scr=P("John 6:35, 48 · Psalm 23:5 · Luke 22:19–20", "Gv 6,35.48 · Sal 23,5 · Lc 22,19-20", "Jn 6,35.48 · Sal 23,5 · Lc 22,19-20"),
    ),
    dict(
        img="dean-body", name="As My Body Breaks",
        meta=P("Single · Feb 2026", "Singolo · feb 2026", "Sencillo · feb 2026"),
        title=P("Jesus the Resurrection and the Life", "Gesù, la Risurrezione e la Vita", "Jesús, la Resurrección y la Vida"),
        scene=P("The Resurrection: light breaking out of the tomb", "La Risurrezione: la luce che esce dal sepolcro", "La Resurrección: la luz que sale del sepulcro"),
        part=P("Shoulder", "Spalla", "Hombro"),
        stage=P("Spiritual fortitude", "Fortezza spirituale", "Fortaleza espiritual"),
        text=P(
            "An anthem of resilience in suffering, anchored in the resurrection power of Jesus. As the body fades, faith deepens and eternal life begins: in Christ, death is not the end but the doorway to life. Co-written with Jyel Tagbo.",
            "Un inno di resistenza nella sofferenza, ancorato alla potenza della risurrezione di Gesù. Mentre il corpo si consuma, la fede si approfondisce e la vita eterna comincia: in Cristo la morte non è la fine ma la porta della vita. Scritta con Jyel Tagbo.",
            "Un himno de fortaleza en el sufrimiento, anclado en el poder de la resurrección de Jesús. Mientras el cuerpo se debilita, la fe se profundiza y la vida eterna comienza: en Cristo la muerte no es el final, sino la puerta a la vida. Escrita junto a Jyel Tagbo.",
        ),
        scr=P("John 11:25–26 · Matthew 28:1–6", "Gv 11,25-26 · Mt 28,1-6", "Jn 11,25-26 · Mt 28,1-6"),
    ),
    dict(
        img="dean-healed", name="Do You Want to Be Healed?",
        meta=P("Single · Jan 2026", "Singolo · gen 2026", "Sencillo · ene 2026"),
        title=P("Jesus the Healer", "Gesù, il Guaritore", "Jesús, el Sanador"),
        scene=P("The Pool of Bethesda", "La piscina di Betzaetà", "El estanque de Betesda"),
        part=P("Chin and neck", "Mento e collo", "Mentón y cuello"),
        stage=P("Spiritual healing", "Guarigione spirituale", "Sanación espiritual"),
        text=P(
            "A tender, personal invitation from Jesus to those who are wounded in body or heart. It reveals His compassion and His power to heal, and asks the listener to trust who He is: the Healer who restores broken hearts and makes all things new.",
            "Un invito tenero e personale di Gesù a chi è ferito nel corpo o nel cuore. Rivela la sua compassione e il suo potere di guarire, e chiede di fidarsi di chi Egli è: il Guaritore che restituisce interezza ai cuori spezzati e rinnova ogni cosa.",
            "Una invitación tierna y personal de Jesús a quienes están heridos en el cuerpo o en el corazón. Revela su compasión y su poder para sanar, y pide confiar en quién es Él: el Sanador que restaura los corazones rotos y hace nuevas todas las cosas.",
        ),
        scr=P("John 5:1–9 · Mark 2:17 · Isaiah 53:5", "Gv 5,1-9 · Mc 2,17 · Is 53,5", "Jn 5,1-9 · Mc 2,17 · Is 53,5"),
    ),
    dict(
        img="dean-born", name="Born To You",
        meta=P("Single · Dec 2025", "Singolo · dic 2025", "Sencillo · dic 2025"),
        title=P("Jesus the Prince of Peace", "Gesù, il Principe della Pace", "Jesús, el Príncipe de la Paz"),
        scene=P("The Nativity: the star above, Mary and Joseph", "La Natività: la stella in alto, Maria e Giuseppe", "La Natividad: la estrella arriba, María y José"),
        part=P("Shoulder", "Spalla", "Hombro"),
        stage=None,
        text=P(
            "The birth of the Prince of Peace: peace that arrives quietly, not by force.",
            "La nascita del Principe della Pace: una pace che arriva in silenzio, non con la forza.",
            "El nacimiento del Príncipe de la Paz: una paz que llega en silencio, no por la fuerza.",
        ),
        scr=P("Isaiah 9:6 · Luke 2:8–14 · John 1:14", "Is 9,6 · Lc 2,8-14 · Gv 1,14", "Is 9,6 · Lc 2,8-14 · Jn 1,14"),
    ),
]

# posizione nella griglia 3x4 (riga*3+colonna) -> (file, ritardo, partenza x, y, rotazione)
REL = {
    8: ("dean-table", 2.7, "45%", "-25%", "3deg"),
    9: ("dean-body", 1.9, "-30%", "45%", "-4deg"),
    10: ("dean-healed", 1.1, "0%", "55%", "2deg"),
    11: ("dean-born", 0.3, "30%", "45%", "-3deg"),
}


def mosaic():
    h = f'<div class="mos" role="img" aria-labelledby="mosl"><span id="mosl" class="sr">{tr(T["mos_label"])}</span>'
    for i in range(12):
        r, c = divmod(i, 3)
        x = REL.get(i)
        img = (
            f'<img src="{BASE}/img/{x[0]}.jpg" alt="" style="--d:{x[1]}s;--fx:{x[2]};--fy:{x[3]};--rot:{x[4]}">' if x else ""
        )
        h += f'<i class="t" style="background-position:{c * 50}% {r * 100 / 3:.3f}%">{img}</i>'
    return h + "</div>"


def track(t):
    rows = [("lbl_title", t["title"]), ("lbl_scene", t["scene"]), ("lbl_part", t["part"])]
    if t["stage"]:
        rows.append(("lbl_stage", t["stage"]))
    rows.append(("lbl_scr", t["scr"]))
    dl = "".join(f"<div><dt>{tr(T[k])}</dt><dd>{tr(v)}</dd></div>" for k, v in rows)
    return (
        f'<article class="trk"><img class="th" src="{BASE}/img/{t["img"]}.jpg" alt="" loading="lazy" width="800" height="600">'
        f'<div class="tb"><p class="meta">{tr(t["meta"])}</p><h3>{t["name"]}</h3><p class="tx">{tr(t["text"])}</p><dl>{dl}</dl></div></article>'
    )


CSS = """
:root{--bg:#0a0a0a;--fg:#f4f1ee;--muted:#b8b2ac;--accent:#e0463a;--line:#2a2a2a;--card:#161514;
  --f-disp:"Anton","Impact",sans-serif;--f-head:"Montserrat",system-ui,sans-serif;--f-body:"Hanken Grotesk",system-ui,sans-serif;
  --gut:max(16px,env(safe-area-inset-left,0px));--gutr:max(16px,env(safe-area-inset-right,0px));color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:400 1.0625rem/1.6 var(--f-body);overflow-x:hidden}
a{color:inherit}img{max-width:100%;display:block}[hidden]{display:none!important}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
html[lang="en"] .l:not([lang="en"]),html[lang="it"] .l:not([lang="it"]),html[lang="es"] .l:not([lang="es"]){display:none!important}
.wrap{max-width:1180px;margin:0 auto;padding-left:var(--gut);padding-right:var(--gutr)}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:20;background:linear-gradient(#000d,#0000);backdrop-filter:blur(6px)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:10px;height:56px}
.brand{font:400 1.6rem/1 var(--f-disp);letter-spacing:.04em;text-decoration:none}
.tools{display:flex;align-items:center;gap:10px}
.bozza{font:800 .64rem/1.2 var(--f-head);letter-spacing:.1em;text-transform:uppercase;color:var(--muted);border:1px solid var(--line);padding:6px 9px;border-radius:99px}
.langs{display:flex;gap:2px}
.langs button{font:800 .72rem/1 var(--f-head);letter-spacing:.08em;color:var(--muted);background:none;border:0;padding:10px 7px;cursor:pointer}
html[lang="en"] .langs [data-lang="en"],html[lang="it"] .langs [data-lang="it"],html[lang="es"] .langs [data-lang="es"]{color:var(--fg);box-shadow:inset 0 -2px var(--accent)}
@media (max-width:520px){.bozza{display:none}}
.eyebrow{font:800 .72rem/1.3 var(--f-head);letter-spacing:.16em;color:var(--accent);text-transform:uppercase;margin:0 0 10px}
h1{font:400 clamp(2.6rem,9vw,5.4rem)/1 var(--f-disp);letter-spacing:.02em;margin:0;text-transform:uppercase;text-wrap:balance}
.hero{position:relative;isolation:isolate;overflow:hidden}
.hero::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(160deg,#0f3b46,#050d10 70%)}
.hero::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(to top,#0a0a0a 2%,#0000 60%)}
.hero .wrap{padding-top:34px;padding-bottom:34px}
.hero-row{display:flex;flex-direction:column;gap:22px}
.mosbox{order:-1;width:min(78vw,360px)}
.hero .ln{font-size:1.1rem;color:#e8e3de;margin:10px 0 0;max-width:40rem}
.mcap{display:flex;align-items:center;gap:12px;margin-top:12px;font:700 .72rem/1 var(--f-head);letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.rep{font:800 .7rem/1 var(--f-head);letter-spacing:.1em;text-transform:uppercase;color:var(--fg);background:#0008;border:1px solid #fff4;border-radius:99px;padding:9px 12px;cursor:pointer}
.rep:hover{border-color:var(--accent)}
@media (min-width:860px){
  .hero .wrap{padding-top:70px;padding-bottom:44px}
  .hero-row{flex-direction:row;align-items:flex-end;justify-content:space-between;gap:48px}
  .mosbox{order:0;width:min(38vw,420px);flex:0 0 auto}
  .hero-tx{max-width:34rem}
}
.mos{position:relative;aspect-ratio:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(4,1fr);background:#0c0c0c;box-shadow:0 14px 40px #000a}
.mos .t{position:relative;display:block;background:url(/JesusTheGreatIAM/img/dean-ghost.jpg) 0 0/300% 400% #1a1a1a;box-shadow:inset 0 0 0 1px #0009}
.mos .t img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:1;opacity:0;transform:translate(var(--fx),var(--fy)) rotate(var(--rot)) scale(1.18);box-shadow:0 8px 22px #000b;transition:opacity .45s ease var(--d),transform .8s cubic-bezier(.2,.85,.25,1) var(--d)}
.mos.on .t img,html:not(.js) .mos .t img{opacity:1;transform:none}
.sec{padding-top:38px}
.sec h2{font:800 .76rem/1 var(--f-head);letter-spacing:.16em;text-transform:uppercase;color:var(--accent);margin:0 0 14px}
.txt{max-width:44rem}.txt p{margin:0 0 1em}
.trks{display:grid;gap:18px;grid-template-columns:1fr}
@media (min-width:900px){.trks{grid-template-columns:1fr 1fr}}
.trk{min-width:0;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.trk .th{width:100%;aspect-ratio:4/3;object-fit:cover}
.trk .tb{padding:16px 18px 18px;min-width:0}
.trk .meta{font:800 .66rem/1 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin:0 0 8px}
.trk h3{font:700 1.25rem/1.2 var(--f-head);margin:0 0 10px;overflow-wrap:anywhere}
.trk .tx{margin:0 0 14px;color:#e8e3de;font-size:.98rem;line-height:1.55}
.trk dl{margin:0;display:grid;gap:8px}
.trk dl div{display:grid;grid-template-columns:minmax(0,9rem) minmax(0,1fr);gap:10px;font-size:.88rem;line-height:1.4}
.trk dt{color:var(--muted);font:700 .66rem/1.5 var(--f-head);letter-spacing:.1em;text-transform:uppercase}
.trk dd{margin:0}
.fut{border:1px dashed #ffffff40;border-radius:12px;padding:18px;color:var(--muted)}
.fut .meta{font:800 .66rem/1 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin:0 0 8px}
.fut h3{font:700 1.25rem/1.2 var(--f-head);margin:0 0 8px;color:var(--fg)}
.fut p{margin:0}
.team{display:grid;gap:10px;max-width:44rem;margin:0}
.team div{display:grid;grid-template-columns:minmax(0,13rem) minmax(0,1fr);gap:12px;font-size:.95rem;border-bottom:1px solid var(--line);padding-bottom:10px}
.team dt{color:var(--muted)}.team dd{margin:0}
@media (max-width:560px){.team div{grid-template-columns:1fr;gap:2px}}
.btn{display:inline-block;font:800 .76rem/1.2 var(--f-head);letter-spacing:.1em;text-transform:uppercase;text-decoration:none;border:1px solid #fff4;border-radius:99px;padding:14px 18px}
.btn:hover{background:var(--accent);border-color:var(--accent)}
.foot{padding:40px 0 60px;color:var(--muted);font-size:.85rem}
"""

INIT = """(function(){var d=document.documentElement,ok={en:1,it:1,es:1},l='en';
try{var q=new URLSearchParams(location.search).get('lang'),s=localStorage.getItem('lang'),
n=((navigator.languages&&navigator.languages[0])||navigator.language||'en').slice(0,2).toLowerCase();
l=ok[q]?q:ok[s]?s:ok[n]?n:'en';}catch(e){}
d.lang=l;d.className='js';})();"""

JS = """(function(){
var root=document.documentElement;
function setLang(l,store){root.lang=l;try{if(store)localStorage.setItem('lang',l)}catch(e){}
  [].forEach.call(document.querySelectorAll('.langs button'),function(b){b.setAttribute('aria-pressed',b.dataset.lang===l?'true':'false')});}
[].forEach.call(document.querySelectorAll('.langs button'),function(b){b.addEventListener('click',function(){setLang(b.dataset.lang,true)})});
setLang(root.lang,false);
var m=document.querySelector('.mos'),rep=document.querySelector('.rep');
function play(){m.classList.remove('on');void m.offsetWidth;requestAnimationFrame(function(){m.classList.add('on')})}
requestAnimationFrame(function(){requestAnimationFrame(function(){m.classList.add('on')})});
rep.addEventListener('click',play);
})();"""


def build():
    lang_btns = "".join(f'<button type="button" data-lang="{l}" aria-pressed="false">{l.upper()}</button>' for l in LANGS)
    intro = "".join(f"<p>{tr(p)}</p>" for p in T["intro"])
    tracks = "".join(track(t) for t in TRACKS)
    team = "".join(f"<div><dt>{tr(k)}</dt><dd>{tr(v)}</dd></div>" for k, v in TEAM)
    desc = "Jesus – The Great I Am, an album-project by Dean Mark Hilario Enoza and Iossa: twelve paintings, thirteen songs, one face."
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Jesus The Great I AM · Dean Mark Hilario Enoza &amp; Iossa</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="icon" href="/images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Hanken+Grotesk:wght@400;600&family=Montserrat:wght@600;800&display=swap" rel="stylesheet">
<script>{INIT}</script>
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="/" aria-label="IOSSA">IOSSA</a>
  <div class="tools"><span class="bozza">{tr(T["draft"])}</span><div class="langs" role="group" aria-label="Language">{lang_btns}</div></div>
</div></header>
<main>
<section class="hero"><div class="wrap">
  <div class="hero-row">
    <div class="hero-tx"><p class="eyebrow">Dean Mark Hilario Enoza &amp; Iossa</p><h1>Jesus The Great I AM</h1><p class="ln">{tr(T["line"])}</p></div>
    <div class="mosbox">{mosaic()}<div class="mcap"><span>{tr(T["cap"])}</span><button class="rep" type="button">{tr(T["replay"])}</button></div></div>
  </div>
</div></section>
<div class="wrap">
  <section class="sec"><h2>{tr(T["h_project"])}</h2><div class="txt">{intro}</div></section>
  <section class="sec"><h2>{tr(T["h_out"])}</h2><div class="trks">{tracks}<div class="fut"><p class="meta">{tr(T["next_t"])}</p><h3>{tr(T["next_n"])}</h3><p>{tr(T["next_d"])}</p></div></div></section>
  <section class="sec"><h2>{tr(T["h_team"])}</h2><dl class="team">{team}</dl></section>
  <section class="sec"><h2>{tr(T["h_listen"])}</h2><a class="btn" href="https://open.spotify.com/artist/1K9VuzbpQq3zxws6pjEp6V" target="_blank" rel="noopener">{tr(T["listen"])} ↗</a></section>
</div>
</main>
<div class="wrap foot">{tr(T["foot"])}</div>
<script>{JS}</script>
</body>
</html>
"""
    OUT.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build()
    print("ok", OUT)
