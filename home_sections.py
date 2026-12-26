# Sezioni della home riorganizzate: Servizi, Media cristiani, Band, Biografia, Contatti
import html, re

LG = ("en", "it", "es")


def P(en, it, es):
    return dict(en=en, it=it, es=es)


def esc(s):
    return html.escape(s, quote=False)


def link(s):
    def f(m):
        u = m.group(2)
        ext = ' target="_blank" rel="noopener"' if u.startswith("http") else ""
        return f'<a href="{u}"{ext}>{m.group(1)}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", f, esc(s))


def tr(d, tag="span", fmt=link):
    return "".join(f'<{tag} class="l" lang="{l}">{fmt(d[l])}</{tag}>' for l in LG)


def pp(d):
    return tr(d, "div", lambda s: "".join(f"<p>{link(x)}</p>" for x in s.split("\n\n")))


TREE_LINK = P("Discover the discography tree", "Scopri l'albero discografico", "Descubrí el árbol discográfico")

S = dict(
    nav_services=P("Services", "Servizi", "Servicios"),
    nav_christian=P("Christian media", "Media cristiani", "Medios cristianos"),
    nav_band=P("Iossa Live Band", "Iossa Live Band", "Iossa Live Band"),
    nav_bio=P("Biography", "Biografia", "Biografía"),
    nav_contact=P("Contact", "Contatti", "Contacto"),

    sv_t=P("Music services", "Servizi musicali", "Servicios musicales"),
    sv_x=P("Recording, production, songwriting, lessons. I work in Argentina, at the Madre del Canto Nuovo studio, or remotely.",
           "Registrazione, produzione, composizione, lezioni. Lavoro in Argentina, nello studio Madre del Canto Nuovo, oppure a distanza.",
           "Grabación, producción, composición, clases. Trabajo en Argentina, en el estudio Madre del Canto Nuovo, o a distancia."),
    m1_t=P("In my studio, in Argentina", "Nel mio studio, in Argentina", "En mi estudio, en Argentina"),
    m1_x=P("[Madre del Canto Nuovo](https://www.instagram.com/cantonuovotandil/), Casa de Música Tandil, in the province of Buenos Aires. Recording sessions and lessons in person. Book your session!",
           "[Madre del Canto Nuovo](https://www.instagram.com/cantonuovotandil/), Casa de Música Tandil, nella provincia di Buenos Aires. Registrazioni e lezioni in presenza. Prenota la tua session!",
           "[Madre del Canto Nuovo](https://www.instagram.com/cantonuovotandil/), Casa de Música Tandil, en la provincia de Buenos Aires. Grabaciones y clases presenciales. ¡Reservá tu sesión!"),
    m2_t=P("Remote", "A distanza", "A distancia"),
    m2_x=P("Lessons and consulting by video call, from any country: singing, songwriting, the music business. I can also coach you while you record your vocals. Or you record the tracks at [STEMS Recording Studio](https://www.instagram.com/stems_recordingstudio) in Naples, and I work remotely on the recorded material.",
           "Lezioni e consulenza in videochiamata, da qualsiasi paese: canto, composizione, music business. Posso seguirti anche mentre registri la voce. Oppure registri le tracce a Napoli, allo [STEMS Recording Studio](https://www.instagram.com/stems_recordingstudio), e io lavoro a distanza sul materiale registrato.",
           "Clases y consultoría por videollamada, desde cualquier país: canto, composición, negocio de la música. También puedo acompañarte mientras grabás la voz. O grabás las pistas en Nápoles, en [STEMS Recording Studio](https://www.instagram.com/stems_recordingstudio), y yo trabajo a distancia sobre el material grabado."),
    ask=P("Request", "Richiedi", "Solicitar"),
    book=P("Book", "Prenota", "Reservar"),
    site=P("Studio website", "Sito dello studio", "Sitio del estudio"),
    list_t=P("What you can ask for", "Cosa puoi chiedere", "Qué podés pedir"),
    list_items=[
        P("Singing, piano, guitar and music theory lessons", "Lezioni di canto, pianoforte, chitarra e teoria musicale", "Clases de canto, piano, guitarra y teoría musical"),
        P("Recording and production", "Registrazione e produzione", "Grabación y producción"),
        P("Vocal editing, tuning and mixing", "Post-produzione della voce, intonazione e mix", "Edición de voz, afinación y mezcla"),
        P("Songwriting: music and lyrics for your project", "Composizione di canzoni: musica e testi per il tuo progetto", "Composición de canciones: música y letras para tu proyecto"),
        P("Full album production", "Produzione di dischi completi", "Producción de discos completos"),
        P("Jingles and soundtracks", "Jingle e colonne sonore", "Jingles y bandas sonoras"),
        P("Instrumental, vocal and choral arrangements", "Arrangiamenti strumentali, vocali e corali", "Arreglos instrumentales, vocales y corales"),
        P("Mixing and mastering", "Mix e mastering", "Mezcla y mastering"),
        P("Workshops: Christian music, Neapolitan song", "Laboratori: musica cristiana, canzone napoletana", "Talleres: música cristiana, canción napolitana"),
    ],
    quote=P("Studio hours cost the same as a lesson. A full project gets a quote.",
            "Le ore di studio costano come una lezione. Un progetto completo si valuta con un preventivo.",
            "Las horas de estudio cuestan lo mismo que una clase. Un proyecto completo se cotiza aparte."),
    rv_t=P("What my clients say", "Cosa dicono i miei clienti", "Lo que dicen mis clientes"),
    rv_all=P("SoundBetter profile", "Profilo su SoundBetter", "Perfil en SoundBetter"),
    songs=P("Songs I wrote for myself and for other artists", "Canzoni scritte per me e per altri artisti", "Canciones que escribí para mí y para otros artistas"),

    ch_t=P("Christian media", "Media cristiani", "Medios cristianos"),
    imp_big=P("4.2 million", "4,2 milioni", "4,2 millones"),
    imp_top=P("Most watched", "I più visti", "Los más vistos"),
    ch_site=P("Cantàmmo a Gesù! website", "Sito di Cantàmmo a Gesù!", "Sitio de Cantàmmo a Gesù!"),
    ch_x=P("To make Himself known, God wants to use the talents He has given us. I have spent years creating audiovisual content for evangelization on the web, writing texts, lending my voice, composing the music and choosing the images. I would love to help you create your content.",
           "Per farsi conoscere, Dio vuole usare i talenti che ci ha dato. Ho dedicato anni alla creazione di contenuti audiovisivi per l'evangelizzazione sul web, scrivendo testi, prestando la voce, componendo le musiche e scegliendo le immagini. Desidero collaborare alla creazione dei tuoi contenuti.",
           "Para darse a conocer, Dios quiere usar los talentos que nos dio. Dediqué años a crear contenidos audiovisuales para la evangelización en la web, escribiendo textos, prestando mi voz, componiendo la música y eligiendo las imágenes. Deseo colaborar en la creación de tus contenidos."),
    imp_t=P("What happened in Naples", "Cosa è successo a Napoli", "Lo que pasó en Nápoles"),
    imp_cap=P("views on YouTube of the Cantàmmo a Gesù! videos",
              "visualizzazioni su YouTube dei video di Cantàmmo a Gesù!",
              "reproducciones en YouTube de los videos de Cantàmmo a Gesù!"),
    imp_note=P("Main video of each release, as of 21 December 2026.", "Video principale di ogni uscita, dato al 21 dicembre 2026.", "Video principal de cada lanzamiento, dato al 21 de diciembre de 2026."),
    f1=P("Cantàmmo a Gesù! was born from the zeal of a popular mission in the neighbourhoods of the centre of Naples and spread to the web: from 2018 to today, more than 90 songs, 5 albums and 2 musicals that have never stopped being staged.",
         "Cantàmmo a Gesù! è nato dallo zelo di una missione popolare nei quartieri del centro di Napoli, che si è estesa sul web: dal 2018 a oggi oltre 90 brani, 5 album, 2 musical che non hanno mai smesso di andare in scena.",
         "Cantàmmo a Gesù! nació del celo de una misión popular en los barrios del centro de Nápoles, que se extendió a la web: desde 2018 hasta hoy, más de 90 canciones, 5 álbumes y 2 musicales que nunca dejaron de ponerse en escena."),
    f2=P("The Neapolitan priest Don Michele Madonna has an extremely important impact on online evangelization in Italy, and my voice, my music and my videos accompany his work in the First Proclamation Sector - Service for New Forms of Evangelization of the Archdiocese of Naples.",
         "Il sacerdote napoletano Don Michele Madonna ha un impatto estremamente importante in Italia nell'evangelizzazione online, e la mia voce, le mie musiche e i miei video accompagnano il suo lavoro nel Settore Primo Annuncio - Servizio Nuove Forme di Evangelizzazione dell'Arcidiocesi di Napoli.",
         "El sacerdote napolitano Don Michele Madonna tiene un impacto muy importante en Italia en la evangelización online, y mi voz, mi música y mis videos acompañan su trabajo en el Sector Primer Anuncio - Servicio Nuevas Formas de Evangelización de la Arquidiócesis de Nápoles."),
    f3=P("The song M' Shalem has gone beyond the borders of our parish community in a nothing short of viral way: it is among the most sung contemporary Christian songs in Italy, a bridge with non-Catholic Christian communities, with more covers than we have been able to count and even unofficial versions translated into other languages.",
         "Il brano M' Shalem è uscito dai confini della nostra comunità parrocchiale in una forma a dir poco virale: è tra i canti cristiani contemporanei più cantati in Italia, un ponte con le comunità cristiane non cattoliche, con una quantità di cover che non siamo riusciti a quantificare e perfino versioni non ufficiali tradotte in altre lingue.",
         "La canción M' Shalem salió de los límites de nuestra comunidad parroquial de una forma más que viral: es uno de los cantos cristianos contemporáneos más cantados de Italia, un puente con las comunidades cristianas no católicas, con una cantidad de covers que no logramos cuantificar e incluso versiones no oficiales traducidas a otros idiomas."),
    f4=P("To date, the YouTube channels of Cantàmmo a Gesù and Don Michele Madonna count more than 7 million total views. It is a small portion, considering all the publications by other pages and channels that have used our content. An estimated 100 million uses across YouTube, Meta and TikTok.",
         "Ad oggi, i canali YouTube di Cantàmmo a Gesù e Don Michele Madonna contano oltre 7 milioni di visualizzazioni totali. È una piccola porzione considerando tutte le pubblicazioni di altre pagine e canali che hanno utilizzato i nostri contenuti. Si stimano 100 milioni di utilizzi tra YouTube, Meta e TikTok.",
         "A día de hoy, los canales de YouTube de Cantàmmo a Gesù y Don Michele Madonna suman más de 7 millones de reproducciones en total. Es una pequeña parte, considerando todas las publicaciones de otras páginas y canales que usaron nuestros contenidos. Se estiman 100 millones de usos entre YouTube, Meta y TikTok."),
    of_t=P("What I can do for you", "Cosa posso fare per te", "Qué puedo hacer por vos"),
    of1_t=P("A song for your music project",
         "Una canzone per il tuo progetto musicale",
         "Una canción para tu proyecto musical"),
    of1_x=P("If you are a Christian music singer, I can help you write an original song, and I produce it until the record is finished.",
         "Se sei un cantante di musica cristiana posso aiutarti a scrivere una canzone originale e la produco fino al disco finito.",
         "Si sos cantante de música cristiana, puedo ayudarte a escribir una canción original y la produzco hasta tener el disco terminado."),
    of2_t=P("Music for your videos",
         "Musica per i tuoi video",
         "Música para tus videos"),
    of2_x=P("Soundtracks and themes for videos, films, events and evangelization initiatives.",
         "Colonne sonore e sigle per video, film, eventi e iniziative di evangelizzazione.",
         "Bandas sonoras y temas para videos, películas, eventos e iniciativas de evangelización."),
    of3_t=P("From script to video",
         "Dal copione al video",
         "Del guion al video"),
    of3_x=P("I do the research to write your video's script, record it, compose the music, and we edit it with video clips and custom graphics.",
         "Svolgo una ricerca per scrivere il copione del tuo video, lo registro, compongo la musica e lo montiamo con clip video e grafica personalizzata.",
         "Hago una investigación para escribir el guion de tu video, lo grabo, compongo la música y lo montamos con clips de video y gráfica personalizada."),
    of4_t=P("A consultation",
         "Una consulenza",
         "Una consultoría"),
    of4_x=P("If your project is already under way, I listen to you and offer ideas and suggestions.",
         "Se il tuo progetto è già avviato, ti ascolto e ti propongo idee e suggerimenti.",
         "Si tu proyecto ya está en marcha, te escucho y te propongo ideas y sugerencias."),
    bd_x=P("On your wedding day the music has two jobs: helping you pray in church, and celebrating afterwards. I offer this service to make that day unforgettable.\n\nBut mine is not just a cover band: it also plays with me at testimony concerts, with my own songs. Ask for a consultation for your event.",
           "Il giorno del tuo matrimonio la musica ha due compiti: aiutarvi a pregare in chiesa e festeggiare dopo. Offro questo servizio per rendere indimenticabile quel giorno.\n\nMa la mia non è solo una cover band: mi accompagna anche nei concerti testimonianza con le mie canzoni. Chiedi una consulenza per il tuo evento.",
           "El día de tu boda la música tiene dos tareas: ayudarlos a rezar en la iglesia y festejar después. Ofrezco este servicio para que ese día sea inolvidable.\n\nPero la mía no es solo una banda de covers: también me acompaña en los conciertos testimonio con mis canciones. Pedí una consulta para tu evento."),
    w1_t=P("Cantàmmo a Gesù!", "Cantàmmo a Gesù!", "Cantàmmo a Gesù!"),
    w1_x=P("A Catholic music collective from Naples, which I co-founded. Songs, videos, two musicals and a catalogue of records.",
           "Collettivo di musica cattolica di Napoli, che ho co-fondato. Canzoni, video, due musical e un catalogo di dischi.",
           "Colectivo de música católica de Nápoles, que cofundé. Canciones, videos, dos musicales y un catálogo de discos."),
    w2_t=P("Musicals", "Musical", "Musicales"),
    w2_x=P("Rallégrati, on the birth of Jesus, and M' Shalem, on His Passion. I composed and produced the music; the young people of the group performed them.",
           "Rallégrati, sulla nascita di Gesù, e M' Shalem, sulla Sua Passione. Ho composto e prodotto la musica; l'hanno messa in scena i giovani del gruppo.",
           "Rallégrati, sobre el nacimiento de Jesús, y M' Shalem, sobre Su Pasión. Compuse y produje la música; la interpretaron los jóvenes del grupo."),
    w3_t=P("Voice and video", "Voce e video", "Voz y video"),
    w3_x=P("I read the Bible for Don Michele Madonna's YouTube channel, and made videos and soundtracks for the Servizio Nuove Forme di Evangelizzazione of the Archdiocese of Naples.",
           "Ho letto la Bibbia per il canale YouTube di Don Michele Madonna e ho realizzato video e colonne sonore per il Servizio Nuove Forme di Evangelizzazione dell'Arcidiocesi di Napoli.",
           "Leí la Biblia para el canal de YouTube de Don Michele Madonna e hice videos y bandas sonoras para el Servizio Nuove Forme di Evangelizzazione de la Arquidiócesis de Nápoles."),
    listen=P("Listen", "Ascolta", "Escuchar"),
    visit=P("Visit", "Visita", "Visitar"),
    ch_cta=P("Tell me about your project", "Parlami del tuo progetto", "Contame tu proyecto"),

    bd_t=P("Iossa Live Band", "Iossa Live Band", "Iossa Live Band"),
    bd_ar_t=P("In Argentina", "In Argentina", "En Argentina"),
    bd_it_t=P("In Italy", "In Italia", "En Italia"),
    bd_go=P("Go to Son Music Live", "Vai a Son Music Live", "Ir a Son Music Live"),

    bio_t=P("Biography", "Biografia", "Biografía"),
    chapters=[
        P("Origins", "Origini", "Orígenes"),
        P("Beginnings", "Gli esordi", "Los comienzos"),
        P("Electronic music and first albums", "Musica elettronica e primi album", "Música electrónica y primeros álbumes"),
        P("Back to faith", "Il ritorno alla fede", "El regreso a la fe"),
        P("Cantàmmo a Gesù!", "Cantàmmo a Gesù!", "Cantàmmo a Gesù!"),
        P("Argentina", "Argentina", "Argentina"),
    ],

    ct_t=P("Contact", "Contatti", "Contacto"),
    ct_x=P("Tell me what you need and I will reply.", "Dimmi di cosa hai bisogno e ti rispondo.", "Contame qué necesitás y te respondo."),
    f_name=P("First and last name", "Nome e cognome", "Nombre y apellido"),
    f_mail=P("Email", "Email", "Email"),
    f_svc=P("What do you need?", "Di cosa hai bisogno?", "¿Qué necesitás?"),
    f_msg=P("Message", "Messaggio", "Mensaje"),
    f_ok=P('I have read the <a href="/privacy/">privacy notice</a> and consent to the processing of my data so that I can be contacted.',
           'Ho letto l\'<a href="/privacy/">informativa privacy</a> e acconsento al trattamento dei miei dati per essere ricontattato.',
           'Leí la <a href="/privacy/">política de privacidad</a> y acepto el tratamiento de mis datos para que me contacten.'),
    f_send=P("Send", "Invia", "Enviar"),
    f_done=P("Sent. I will reply as soon as possible.", "Inviato. Ti rispondo al più presto.", "Enviado. Te respondo lo antes posible."),
    f_err=P("Not sent. Check the fields and try again.", "Non inviato. Controlla i campi e riprova.", "No se envió. Revisá los campos e intentá de nuevo."),
)
SVC = [
    ("studio", P("Studio in Argentina", "Studio in Argentina", "Estudio en Argentina")),
    ("online", P("Online lessons or consulting", "Lezioni o consulenza online", "Clases o consultoría en línea")),
    ("hybrid", P("Hybrid recording (STEMS Recording Studio, Naples)", "Registrazione ibrida (STEMS Recording Studio, Napoli)", "Grabación híbrida (STEMS Recording Studio, Nápoles)")),
    ("songwriting", P("Songwriting", "Composizione di canzoni", "Composición de canciones")),
    ("christian", P("Christian media (music, soundtrack, voice)", "Media cristiani (musica, colonna sonora, voce)", "Medios cristianos (música, banda sonora, voz)")),
    ("band", P("Iossa Live Band (wedding, concert)", "Iossa Live Band (matrimonio, concerto)", "Iossa Live Band (boda, concierto)")),
    ("other", P("Something else", "Altro", "Otra cosa")),
]


def reviews(L):
    import json, pathlib
    from reviews_tr import TR
    here = pathlib.Path(__file__).parent
    D = json.load(open(here / "reviews.json", encoding="utf-8"))
    order = json.load(open(here / "reviews_order.json", encoding="utf-8"))

    def done(n):
        if n == 1:
            return tr(P("1 project completed with me", "1 lavoro completato con me", "1 trabajo completado conmigo"))
        return tr(P(f"{n} projects completed with me", f"{n} lavori completati con me", f"{n} trabajos completados conmigo"))

    MORE = ('<button type="button" class="rmore">' + tr(P("Read more", "Leggi tutto", "Leer más")) + '</button>'
            '<button type="button" class="rless">' + tr(P("Show less", "Chiudi", "Cerrar")) + '</button>')
    cards = ""
    for o in order:
        n, lg, t = D[o["id"] - 1]
        txt = dict(TR[o["id"]]); txt[lg] = t
        q = "".join(f'<span class="l" lang="{x}">{esc(txt[x])}</span>' for x in LG)
        cards += (f'<figure class="rev"><blockquote>{q}</blockquote>{MORE}'
                  f'<figcaption>{esc(n)}<span class="rn">{done(o["n"])}</span><span>SoundBetter</span></figcaption></figure>')
    return (
        f'<div class="revs-wrap chaps" id="reviews"><details class="chap"><summary>{tr(S["rv_t"])}</summary>'
        f'<div class="revs" data-revs>{cards}</div>'
        f'<div class="btns"><button type="button" class="btn ghost rv-prev" aria-label="←">←</button>'
        f'<button type="button" class="btn ghost rv-next" aria-label="→">→</button></div></details></div>'
    )


def ask(svc, key="ask"):
    return f'<a class="btn" href="#contact" data-svc="{svc}">{tr(S[key])}</a>'


def blend(pic_html, cls=""):
    return f'<div class="bl-img {cls}" aria-hidden="true">{pic_html}</div>'


def services(L, pic, simg, V):
    logo = simg("mcn-logo.webp", 1000, 1265, "mcn-logo", "Madre del Canto Nuovo, Casa de Música Tandil")
    import os
    def lg(url, img, label):
        return f'<a class="mode-logo" href="{url}" target="_blank" rel="noopener" aria-label="{label}">{img}</a>'
    logos = {"m1_t": lg(L["mcn_site"], logo, "Madre del Canto Nuovo")}
    if os.path.exists(os.path.join(os.path.dirname(__file__), "images", "stems-logo.webp")):
        logos["m2_t"] = lg("https://stemsrecording.com", simg("stems-logo.webp", 600, 300, "stems-logo", "STEMS Recording Studio"), "STEMS Recording Studio")
    modes = "".join(
        f'<div class="mode">{logos.get(t, "")}<h3>{tr(S[t])}</h3><p>{tr(S[x])}</p><div class="btns">{b}</div></div>'
        for t, x, b in (
            ("m1_t", "m1_x", f'<a class="btn" href="{L["mcn_book"]}" target="_blank" rel="noopener">{tr(S["book"])} ↗</a>'
                              ),
            ("m2_t", "m2_x", ask("online")),
        )
    )
    items = "".join(f"<li>{tr(i)}</li>" for i in S["list_items"])
    return (
        '<section id="services" class="sec bl sv">'
        + blend(simg("mcn-studio.webp", 1600, 900, "", ""))
        + f'<div class="wrap"><div class="sv-head"><h2>{tr(S["sv_t"])}</h2><p class="lead2">{tr(S["sv_x"])}</p></div>'
        f'<div class="modes">{modes}</div>'
        f'<div class="svl chaps"><details class="chap"><summary>{tr(S["list_t"])}</summary><ul class="chips">{items}</ul>'
        f'<div class="btns">{ask("songwriting")}</div></details></div>'
        + reviews(L) +
        '</div></section>'
    )


RANK = [  # titolo, cover, id YouTube, visualizzazioni del video principale (dati del 21 dicembre 2026)
    ("Figlio di Re", "figlio-di-re", "_mFWwdc7bC4", 2232034),
    ("M' Shalem", "mshalem", "hqAg9V_n3LI", 411768),
    ("Toccami", "toccami", "2T6rzF4-kXU", 206346),
    ("'A Fede 'e Maria", "a-fede", "RhGhSU8ac0Y", 169526),
    ("Vieni dal Libano", "libano", "YX32fzKjOvI", 156526),
    ("Tu Sei L'Eternità", "eternita", "X81kdOSDVfQ", 145495),
]


def _views(n):
    if n >= 1_000_000:
        v = f"{n/1e6:.1f}"
        return P(v + "M", v.replace(".", ",") + " mln", v.replace(".", ",") + " M")
    k = round(n / 1000)
    return P(f"{k}K", f"{k} mila", f"{k} mil")


def christian(L, simg, V):
    top = RANK[0][3]
    rows = ""
    for t, c, yid, n in RANK:
        w = max(2.5, n / top * 100)
        rows += (f'<li><img src="/images/cg/{c}.webp" width="200" height="200" alt="" loading="lazy" decoding="async">'
                 f'<div><a href="https://www.youtube.com/watch?v={yid}" target="_blank" rel="noopener">{esc(t)}</a>'
                 f'<span class="bar"><i style="width:{w:.1f}%"></i></span></div><b>{tr(_views(n))}</b></li>')
    facts = "".join(f"<li>{tr(S[k])}</li>" for k in ("f1", "f2", "f3", "f4"))
    offers = "".join(f'<li><h4>{tr(S[f"of{i}_t"])}</h4><p>{tr(S[f"of{i}_x"])}</p></li>' for i in (1, 2, 3, 4))
    return (
        '<section id="christian-content" class="sec bl ch">'
        + blend(simg("musicals-d.webp", 1800, 1012, "", ""), "bl-r")
        + f'<div class="wrap"><h2>{tr(S["ch_t"])}</h2><p class="lead2">{tr(S["ch_x"])}</p>'
        f'<div class="chaps"><details class="chap"><summary>{tr(S["imp_t"])}</summary><div class="imp">'
        f'<ul class="facts">{facts}</ul></div></details>'
        f'<details class="chap"><summary>{tr(S["of_t"])}</summary><div class="offer"><ul class="offers">{offers}</ul></div></details></div>'
        f'<div class="btns">{ask("christian", "ch_cta")}</div></div></section>'
    )


REEL = ['v1', 'h1', 'v2', 'h2', 'v3', 'v4', 'h3', 'v5', 'v6', 'v7', 'h4', 'v8']


REELS_T = P("Watch the reels", "Guarda i reel", "Mirá los reels")
YT_REELS = ["_LRENsk8ao4", "R7Bc9bCeo3k", "JnYSHFtVa0c", "p1fveyeO9qA", "C34yUi5hyhA", "Myis5d48uOA", "h:5W5MUZypZWQ", "h:x1wus3K0PJo", "h:43yeFB6vQaU"]  # prefisso h: = orizzontale 16:9


def yt_reels():
    from build_argentina import tile
    def one(v):
        if v.startswith("h:"):
            return tile(v[2:], "Iossa live band")
        return tile(v, "Iossa live band", None, True)
    tiles = "".join(one(v) for v in YT_REELS)
    car = (f'<div class="bcarw"><button class="bar bl2" type="button" aria-label="Previous" data-d="-1">\u2039</button>'
           f'<div class="bcar">{tiles}</div>'
           f'<button class="bar br2" type="button" aria-label="Next" data-d="1">\u203a</button></div>')
    return f'<div class="chaps ytreels"><details class="chap"><summary>{tr(REELS_T)}</summary>{car}</details></div>'


def reel():
    def one(n):
        return (f'<figure class="rt {n[0]}"><video muted loop playsinline preload="none" disablepictureinpicture '
                f'poster="/reel/{n}.webp" data-src="/reel/{n}.mp4" tabindex="-1"></video></figure>')
    items = "".join(one(n) for n in REEL)
    return f'<div class="bl-img bl-r reelbg" aria-hidden="true"><div class="reel-track">{items}{items}</div></div>'


def band(L, pic, simg):
    return (
        '<section id="live-band" class="sec bl bd">'
        + reel()
        + f'<div class="wrap"><h2>{tr(S["bd_t"])}</h2><div class="lead2">{pp(S["bd_x"])}</div>'
        + yt_reels() +
        f'<div class="modes">'
        f'<div class="mode"><h3>{tr(S["bd_ar_t"])}</h3><div class="btns">{ask("band", "book")}</div></div>'
        f'<div class="mode"><a class="mode-logo sm" href="{L["sonmusic"]}" target="_blank" rel="noopener" aria-label="Son Music Live">'
        f'{simg("porta/son-music-live.webp", 386, 209, "son-logo", "Son Music Live")}</a>'
        f'<h3>{tr(S["bd_it_t"])}</h3>'
        f'<div class="btns">{ask("band", "book")}</div></div></div>'
        '</div></section>'
    )


def bio(text, pic):
    out = []
    for lg in LG:
        pass
    paras = {lg: [x.strip() for x in text[lg].strip().split("\n\n")] for lg in LG}
    # capitoli: 1 | 2 | 3+4 | 5 | 6 | 7
    groups = [[0], [1], [2, 3], [4], [5], [6]]
    chs = []
    for i, g in enumerate(groups):
        body = tr({lg: "\n\n".join(paras[lg][j] for j in g) for lg in LG}, "div", lambda s: "".join(f"<p>{link(x)}</p>" for x in s.split("\n\n")))
        op = " open" if i == 0 else ""
        chs.append(f'<details class="chap"{op}><summary>{tr(S["chapters"][i])}</summary>{body}</details>')
    return (
        '<section id="biography" class="sec bl bio2">'
        + blend(pic("bio"), "bl-r")
        + f'<div class="wrap"><h2>{tr(S["bio_t"])}</h2><p><a class="btn" href="/albero/">{tr(TREE_LINK)}</a></p><div class="chaps">{"".join(chs)}</div></div></section>'
    )


def contact(cbtns, mail, pic):
    opts = "".join(
        f'<option value="{k}" data-en="{esc(v["en"])}" data-it="{esc(v["it"])}" data-es="{esc(v["es"])}"></option>' for k, v in SVC
    )
    return (
        '<section id="contact" class="sec bl ct">'
        + f'<div class="wrap"><h2>{tr(S["ct_t"])}</h2><p class="lead2">{tr(S["ct_x"])}</p>'
        f'<form class="lead-form" id="lead" novalidate data-endpoint="https://script.google.com/macros/s/AKfycbyIMsHndwt0c_vVpyChFdAldCEQAkuDdp8PgE7KZ98s3Ix8GhcADtig4jUJkR3RIgju/exec" data-mail="{mail}">'
        f'<div class="g2"><label>{tr(S["f_name"])}<input name="name" required autocomplete="name"></label>'
        f'<label>{tr(S["f_mail"])}<input name="email" type="email" required autocomplete="email"></label></div>'
        f'<label>{tr(S["f_svc"])}<select name="svc">{opts}</select></label>'
        f'<label>{tr(S["f_msg"])}<textarea name="msg" rows="4"></textarea></label>'
        f'<label class="ck"><input type="checkbox" name="ok" required><span>{tr(S["f_ok"], "span", lambda s: s)}</span></label>'
        '<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
        f'<button class="btn" type="submit">{tr(S["f_send"])}</button><p class="fmsg" id="lmsg" hidden></p></form>'
        f'<div class="cbtns">{cbtns}</div></div></section>'
    )
