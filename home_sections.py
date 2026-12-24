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
    ch_x=P("You make content that helps people know God: evangelization, formation, Christian music records. I can compose or produce music made for your project, write a soundtrack, or lend my voice to a text written on your theme, with music and images to go with it. I can also give you advice.",
           "Produci contenuti che fanno conoscere Dio: evangelizzazione, formazione, dischi di musica cristiana. Posso comporre o produrre musica fatta apposta per il tuo progetto, scrivere una colonna sonora, o prestare la mia voce a un testo scritto su un tema, con musica e immagini che lo accompagnano. Posso anche darti un consiglio.",
           "Hacés contenidos que ayudan a conocer a Dios: evangelización, formación, discos de música cristiana. Puedo componer o producir música hecha a medida para tu proyecto, escribir una banda sonora, o poner mi voz en un texto escrito sobre un tema, con música e imágenes que lo acompañen. También puedo darte un consejo."),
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
    bd_x=P("Music for your wedding: the liturgical celebration in church and the reception afterwards. Also concerts in churches. In Italy, requests go through Son Music Live; in Argentina, you deal with me directly.",
           "Musica per il tuo matrimonio: la celebrazione del rito in chiesa e il ricevimento. Anche concerti in chiesa. In Italia le richieste passano da Son Music Live; in Argentina rispondo io.",
           "Música para tu boda: la celebración del rito en la iglesia y la fiesta posterior. También conciertos en iglesias. En Italia las consultas pasan por Son Music Live; en Argentina respondo yo."),
    bd_a=P("Una porta di speranza", "Una porta di speranza", "Una porta di speranza"),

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


def christian(L, simg, V):
    def card(t, x, b):
        return f'<div class="work"><h3>{tr(S[t])}</h3><p>{tr(S[x])}</p><div class="btns">{b}</div></div>'
    cards = (
        card("w1_t", "w1_x", f'<a class="btn ghost" href="{L["cantammo_site"]}" target="_blank" rel="noopener">{tr(S["visit"])} ↗</a>')
        + card("w2_t", "w2_x", f'<a class="btn ghost" href="{L["cantammo_site"]}" target="_blank" rel="noopener">{tr(S["visit"])} ↗</a>')
        + card("w3_t", "w3_x", f'<a class="btn ghost" href="https://www.youtube.com/playlist?list={V["bibbia_list"]}" target="_blank" rel="noopener">{tr(S["listen"])} ↗</a>')
    )
    return (
        '<section id="christian-content" class="sec bl ch">'
        + blend(simg("cantammo-group.webp", 1600, 1219, "", ""), "bl-r")
        + f'<div class="wrap"><h2>{tr(S["ch_t"])}</h2><p class="lead2">{tr(S["ch_x"])}</p>'
        f'<div class="works">{cards}</div><div class="btns">{ask("christian", "ch_cta")}</div></div></section>'
    )


def band(L, pic):
    return (
        '<section id="live-band" class="sec bl bd">'
        + blend(pic("band"), "bl-r")
        + f'<div class="wrap"><h2>{tr(S["bd_t"])}</h2><p class="lead2">{tr(S["bd_x"])}</p>'
        f'<div class="btns">{ask("band")}<a class="btn ghost" href="/UnaPortaDiSperanza/">{tr(S["bd_a"])}</a>'
        f'<a class="btn ghost" href="{L["sonmusic"]}" target="_blank" rel="noopener">Son Music Live ↗</a></div></div></section>'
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
