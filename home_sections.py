# Sezioni della home riorganizzate: Servizi, Contenuti cristiani, Band, Biografia, Contatti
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


S = dict(
    nav_services=P("Services", "Servizi", "Servicios"),
    nav_christian=P("Christian content", "Contenuti cristiani", "Contenidos cristianos"),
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

    ch_t=P("Christian content", "Contenuti cristiani", "Contenidos cristianos"),
    imp_big=P("4.2 million", "4,2 milioni", "4,2 millones"),
    imp_top=P("Most watched", "I più visti", "Los más vistos"),
    ch_site=P("Cantàmmo a Gesù! website", "Sito di Cantàmmo a Gesù!", "Sitio de Cantàmmo a Gesù!"),
    ch_x=P("In Naples I saw what happens when a simple song, in dialect, reaches the alleys and the churches: people learn it, carry it with them, translate it. If you too want to make God known through music, a voice or a video, I will write and produce what your project needs.",
           "A Napoli ho visto cosa succede quando un canto semplice, in dialetto, arriva nei vicoli e nelle chiese: la gente lo impara, lo porta con sé, lo traduce. Se anche tu vuoi far conoscere Dio con la musica, con la voce o con un video, scrivo e produco quello che serve al tuo progetto.",
           "En Nápoles vi lo que pasa cuando un canto simple, en dialecto, llega a los callejones y a las iglesias: la gente lo aprende, lo lleva consigo, lo traduce. Si vos también querés dar a conocer a Dios con la música, con la voz o con un video, escribo y produzco lo que necesite tu proyecto."),
    imp_t=P("What happened in Naples", "Cosa è successo a Napoli", "Lo que pasó en Nápoles"),
    imp_cap=P("views on the Cantàmmo a Gesù! YouTube channel alone",
              "visualizzazioni solo sul canale YouTube di Cantàmmo a Gesù!",
              "reproducciones solo en el canal de YouTube de Cantàmmo a Gesù!"),
    imp_note=P("It does not count the other streaming platforms, or the videos published on other channels. Main video of each release, as of 21 December 2026.",
               "Non conta le altre piattaforme né i video pubblicati su altri canali. Video principale di ogni uscita, dato al 21 dicembre 2026.",
               "No cuenta las otras plataformas ni los videos publicados en otros canales. Video principal de cada lanzamiento, dato al 21 de diciembre de 2026."),
    f1=P("Cantàmmo a Gesù! began with an idea: to bring Jesus to people in the alleys of the city. Since 2018, 48 songs, EPs and albums have come out of it, and many were born in the adoration chapel.",
         "Cantàmmo a Gesù! è nato da un'idea: portare Gesù alle persone nei vicoli della città. Dal 2018 a oggi ne sono uscite 48 tra canzoni, EP e album, e molte sono nate nella cappella dell'adorazione.",
         "Cantàmmo a Gesù! nació de una idea: llevar a Jesús a la gente en los callejones de la ciudad. Desde 2018 salieron 48 entre canciones, EPs y álbumes, y muchas nacieron en la capilla de adoración."),
    f2=P("The two musicals, Rallégrati and M' Shalem, have never stopped being staged. In 2026 Rallégrati toured the whole diocese of Naples and reached Poggioreale prison on 18 December.",
         "I due musical, Rallégrati e M' Shalem, non hanno mai smesso di andare in scena. Nel 2026 Rallégrati ha girato tutta la diocesi di Napoli ed è arrivato anche nel carcere di Poggioreale, il 18 dicembre.",
         "Los dos musicales, Rallégrati y M' Shalem, nunca dejaron de ponerse en escena. En 2026 Rallégrati recorrió toda la diócesis de Nápoles y llegó también a la cárcel de Poggioreale, el 18 de diciembre."),
    f3=P("M' Shalem has gone beyond our community: it is among the most sung Christian songs in Italy, evangelical communities have adopted it, and unofficial translations exist in Portuguese, Polish and Croatian.",
         "M' Shalem è uscito dai confini della nostra comunità: è tra i canti cristiani più cantati in Italia, l'hanno adottato anche comunità evangeliche e circolano traduzioni non ufficiali in portoghese, polacco e croato.",
         "M' Shalem salió de los límites de nuestra comunidad: es uno de los cantos cristianos más cantados de Italia, lo adoptaron también comunidades evangélicas y circulan traducciones no oficiales al portugués, polaco y croata."),
    f4=P("My voice reads the Bible on Don Michele Madonna's YouTube channel, and my music and videos accompany the work of the Servizio Nuove Forme di Evangelizzazione of the Archdiocese of Naples.",
         "La mia voce legge la Bibbia sul canale YouTube di Don Michele Madonna, e le mie musiche e i miei video accompagnano il lavoro del Servizio Nuove Forme di Evangelizzazione dell'Arcidiocesi di Napoli.",
         "Mi voz lee la Biblia en el canal de YouTube de Don Michele Madonna, y mi música y mis videos acompañan el trabajo del Servizio Nuove Forme di Evangelizzazione de la Arquidiócesis de Nápoles."),
    of_t=P("What I can do for you", "Cosa posso fare per te", "Qué puedo hacer por vos"),
    of1_t=P("A song for your project", "Una canzone per il tuo progetto", "Una canción para tu proyecto"),
    of1_x=P("I start from what you want to say, write an original song, and produce it until the record is finished.", "Parto da quello che vuoi dire, scrivo una canzone originale e la produco fino al disco finito.", "Parto de lo que querés decir, escribo una canción original y la produzco hasta tener el disco terminado."),
    of2_t=P("Music for your videos", "Musica per i tuoi video", "Música para tus videos"),
    of2_x=P("Soundtracks and themes for videos, films and evangelization initiatives, composed on your images.", "Colonne sonore e sigle per video, film e iniziative di evangelizzazione, composte sulle tue immagini.", "Bandas sonoras y temas para videos, películas e iniciativas de evangelización, compuestos sobre tus imágenes."),
    of3_t=P("A voice for your text", "Una voce per il tuo testo", "Una voz para tu texto"),
    of3_x=P("You write a text on a theme; I read it and accompany it with music and images.", "Tu scrivi un testo su un tema; io lo leggo e lo accompagno con musica e immagini.", "Vos escribís un texto sobre un tema; yo lo leo y lo acompaño con música e imágenes."),
    of4_t=P("An honest opinion", "Un parere sincero", "Una opinión sincera"),
    of4_x=P("If your project is already under way, I listen and tell you what I would do.", "Se il tuo progetto è già avviato, ascolto e ti dico cosa farei io.", "Si tu proyecto ya está en marcha, escucho y te digo qué haría yo."),
    bd_x=P("On your wedding day the music has two jobs: to help you pray in church, and to let you celebrate afterwards. I play for both, and before the day I help you choose the songs that really speak of you two. The band also plays concerts in churches.",
           "Il giorno del tuo matrimonio la musica ha due compiti: aiutarvi a pregare in chiesa e farvi festa dopo. Suono per entrambi i momenti e, prima del giorno, ti aiuto a scegliere i canti che parlano davvero di voi. La band suona anche in concerti nelle chiese.",
           "El día de tu boda la música tiene dos tareas: ayudarlos a rezar en la iglesia y hacerlos festejar después. Toco en los dos momentos y, antes del día, te ayudo a elegir los cantos que hablen de verdad de ustedes. La banda también toca en conciertos en iglesias."),
    bd_ar_x=P("I answer you myself. Write to me with the date and the place, and we talk it over.", "Rispondo io, di persona. Scrivimi la data e il luogo e ne parliamo.", "Te respondo yo, personalmente. Escribime la fecha y el lugar y lo hablamos."),
    bd_it_x=P("In Italy I only play in short, set periods, mostly at weddings. To book me, go through Son Music Live.", "In Italia suono solo in periodi brevi e già stabiliti, per lo più ai matrimoni. Per richiedermi passa da Son Music Live.", "En Italia toco solo en períodos cortos y ya definidos, sobre todo en bodas. Para contratarme pasá por Son Music Live."),
    bd_live_x=P("Una porta di speranza, my concert recorded live.", "Una porta di speranza, il mio concerto registrato dal vivo.", "Una porta di speranza, mi concierto grabado en vivo."),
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
    bd_live=P("Hear me live", "Ascoltami dal vivo", "Escuchame en vivo"),
    bd_a=P("Una porta di speranza", "Una porta di speranza", "Una porta di speranza"),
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
    ("christian", P("Christian content (music, soundtrack, voice)", "Contenuti cristiani (musica, colonna sonora, voce)", "Contenidos cristianos (música, banda sonora, voz)")),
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
        f'<div class="revs-wrap" id="reviews"><h3>{tr(S["rv_t"])}</h3>'
        f'<div class="revs" data-revs>{cards}</div>'
        f'<div class="btns"><button type="button" class="btn ghost rv-prev" aria-label="←">←</button>'
        f'<button type="button" class="btn ghost rv-next" aria-label="→">→</button></div></div>'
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
        f'<div class="svl"><h3>{tr(S["list_t"])}</h3><ul class="chips">{items}</ul>'
        f'<div class="btns">{ask("songwriting")}</div></div>'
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
    facts = "".join(f"<li>{tr(S[k])}</li>" for k in ("f1", "f2", "f3"))
    f4 = (f'<li>{tr(S["f4"])} <a class="more" href="https://www.youtube.com/playlist?list={V["bibbia_list"]}" '
          f'target="_blank" rel="noopener">{tr(S["listen"])} ↗</a></li>')
    offers = "".join(f'<li><h4>{tr(S[f"of{i}_t"])}</h4><p>{tr(S[f"of{i}_x"])}</p></li>' for i in (1, 2, 3, 4))
    return (
        '<section id="christian-content" class="sec bl ch">'
        + blend(simg("musicals-d.webp", 1800, 1012, "", ""), "bl-r")
        + f'<div class="wrap"><h2>{tr(S["ch_t"])}</h2><p class="lead2">{tr(S["ch_x"])}</p>'
        f'<div class="imp"><h3>{tr(S["imp_t"])}</h3>'
        f'<div class="imp-grid"><div class="imp-l"><p class="big">{tr(S["imp_big"])}</p>'
        f'<p class="cap">{tr(S["imp_cap"])}</p><p class="note">{tr(S["imp_note"])}</p></div>'
        f'<div class="imp-r"><h4>{tr(S["imp_top"])}</h4><ol class="rank">{rows}</ol></div></div>'
        f'<ul class="facts">{facts}{f4}</ul>'
        f'<div class="btns"><a class="btn ghost" href="{L["cantammo_site"]}" target="_blank" rel="noopener">{tr(S["ch_site"])} ↗</a></div></div>'
        f'<div class="offer"><h3>{tr(S["of_t"])}</h3><ul class="offers">{offers}</ul>'
        f'<div class="btns">{ask("christian", "ch_cta")}</div></div></div></section>'
    )


def band(L, pic, simg):
    return (
        '<section id="live-band" class="sec bl bd">'
        + blend(pic("band"), "bl-r")
        + f'<div class="wrap"><h2>{tr(S["bd_t"])}</h2><p class="lead2">{tr(S["bd_x"])}</p>'
        f'<div class="modes">'
        f'<div class="mode"><h3>{tr(S["bd_ar_t"])}</h3><p>{tr(S["bd_ar_x"])}</p><div class="btns">{ask("band")}</div></div>'
        f'<div class="mode"><a class="mode-logo sm" href="{L["sonmusic"]}" target="_blank" rel="noopener" aria-label="Son Music Live">'
        f'{simg("porta/son-music-live.webp", 386, 209, "son-logo", "Son Music Live")}</a>'
        f'<h3>{tr(S["bd_it_t"])}</h3><p>{tr(S["bd_it_x"])}</p>'
        f'<div class="btns"><a class="btn" href="{L["sonmusic"]}" target="_blank" rel="noopener">{tr(S["bd_go"])} ↗</a></div></div></div>'
        f'<a class="live" href="/UnaPortaDiSperanza/">{simg("porta/porta-cover.webp", 480, 480, "", "Una porta di speranza")}'
        f'<span><b>{tr(S["bd_live"])}</b>{tr(S["bd_live_x"])}</span><i aria-hidden="true">→</i></a>'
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
        + f'<div class="wrap"><h2>{tr(S["bio_t"])}</h2><div class="chaps">{"".join(chs)}</div></div></section>'
    )


def contact(cbtns, mail, pic):
    opts = "".join(
        f'<option value="{k}" data-en="{esc(v["en"])}" data-it="{esc(v["it"])}" data-es="{esc(v["es"])}"></option>' for k, v in SVC
    )
    return (
        '<section id="contact" class="sec bl ct">'
        + f'<div class="wrap"><h2>{tr(S["ct_t"])}</h2><p class="lead2">{tr(S["ct_x"])}</p>'
        f'<form class="lead-form" id="lead" novalidate data-endpoint="" data-mail="{mail}">'
        f'<div class="g2"><label>{tr(S["f_name"])}<input name="name" required autocomplete="name"></label>'
        f'<label>{tr(S["f_mail"])}<input name="email" type="email" required autocomplete="email"></label></div>'
        f'<label>{tr(S["f_svc"])}<select name="svc">{opts}</select></label>'
        f'<label>{tr(S["f_msg"])}<textarea name="msg" rows="4"></textarea></label>'
        f'<label class="ck"><input type="checkbox" name="ok" required><span>{tr(S["f_ok"], "span", lambda s: s)}</span></label>'
        '<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
        f'<button class="btn" type="submit">{tr(S["f_send"])}</button><p class="fmsg" id="lmsg" hidden></p></form>'
        f'<div class="cbtns">{cbtns}</div></div></section>'
    )
