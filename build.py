#!/usr/bin/env python3
"""Genera il sito statico iossa.me (pagina unica, lingua automatica EN/IT/ES).

Uso: python3 build.py   ->  scrive index.html + redirect /eng /ita /esp
Tutti i testi e i link sono in questo file.
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).parent
LANGS = ["en", "it", "es"]

# ---------------------------------------------------------------- LINKS
L = dict(
    site="https://iossa.me",
    yt_channel="https://www.youtube.com/@iossa",
    spotify_artist="https://open.spotify.com/intl-it/artist/2AczWWagD4DfWLfJVASu5r",
    mcn_ig="https://www.instagram.com/cantonuovotandil/",
    cantammo_yt="https://www.youtube.com/cantammoagesu",
    cantammo_site="https://www.cantammoagesu.com",
    mcn_site="https://www.madredelcantonuovo.musica.ar",
    mcn_book="https://www.madredelcantonuovo.musica.ar/reservar",
    mcn_map="https://maps.app.goo.gl/ob9vDQBQcPEF6bf28",
    mail="mailto:info.iossa@gmail.com",
    soundcloud="https://soundcloud.com/iossaofficial",
    instagram="",  # Instagram personale: se inserito, compare nei contatti
    soundbetter="https://soundbetter.com/profiles/26228-angelo-iossa",
    sonmusic="https://sonmusiclive.com",
    scugnizzi="https://www.youtube.com/watch?v=GJB-COh_0Z8",
    spotify="4x7YbmsLGeAACXqSfAy5D7",
)
V = dict(
    mshalem_ac="ZCmD5gbqy1E",
    lwas_list="OLAK5uy_l7nxfUkJOiRFyH0taycMn-7kUIPRTUX6g",
    surrender="izqMdVx11E0",
    band="5W5MUZypZWQ",
    libano="YX32fzKjOvI",
    spero="vZ-0mwLVoHw",
    c1="_mFWwdc7bC4",
    c2="X81kdOSDVfQ",
    c3="koUrO4YCdLQ",
    rallegrati_list="PLDEhCumCSZcNYssOgdABoQZtbAaTeOilZ",
    mshalem_musical="E-30WHc-n80",
    bibbia_list="PLsX01tEq6gVeDG4ToFZ_rXsbAADubudOU",
    presepe="tpWv9IUVo1Q",
)
# ID di un video qualsiasi della playlist, usato solo per l'immagine di anteprima
PLTHUMB = dict(lwas_list="", rallegrati_list="pd_WPPrkkUs", bibbia_list="")

# piattaforme di streaming (solo link verificati; aggiungerne altri = una riga)
PLATFORMS = [
    ("Apple Music", "applemusic", "https://music.apple.com/artist/517491723"),
    ("Spotify", "spotify", L["spotify_artist"]),
    ("YouTube", "youtube", L["yt_channel"]),
    ("Deezer", "deezer", "https://www.deezer.com/artist/4742006"),
    ("SoundCloud", "soundcloud", L["soundcloud"]),
    ("Beatport", "beatport", "https://www.beatport.com/artist/iossa/260758"),
]
ICONS = json.load(open(ROOT / "assets" / "platform-icons.json"))

# ---------------------------------------------------------------- TESTI
UI = dict(
    more=dict(en="Read more", it="Leggi tutto", es="Leer más"),
    less=dict(en="Show less", it="Mostra meno", es="Leer menos"),
    menu=dict(en="Menu", it="Menu", es="Menú"),
    close=dict(en="Close", it="Chiudi", es="Cerrar"),
    visit=dict(en="Visit the website", it="Visita il sito", es="Visitar el sitio"),
    listen=dict(en="Listen on your platform", it="Ascolta sulla tua piattaforma", es="Escucha en tu plataforma"),
    portfolio=dict(en="Portfolio", it="Portfolio", es="Portafolio"),
    services=dict(en="Services", it="Servizi", es="Servicios"),
    new=dict(en="NEW PROJECT", it="NEW PROJECT", es="NUEVO PROYECTO"),
    sb_btn=dict(en="Angelo Iossa on SoundBetter", it="Angelo Iossa su SoundBetter", es="Angelo Iossa en SoundBetter"),
)

NAV = [
    ("discography", dict(en="Discography", it="Discografia", es="Discografía")),
    ("artist-development", dict(en="Artist Development", it="Artist Development", es="Desarrollo artístico")),
    ("madre-del-canto-nuovo", dict(en="Madre del Canto Nuovo", it="Madre del Canto Nuovo", es="Madre del Canto Nuovo")),
    ("live-band", dict(en="Iossa Live Band", it="Iossa Live Band", es="Iossa banda en vivo")),
    ("songwriting", dict(en="Songwriting", it="Songwriting", es="Composición")),
    ("cantammo-a-gesu", dict(en="Cantàmmo a Gesù!", it="Cantàmmo a Gesù!", es="Cantàmmo a Gesù!")),
    ("musicals", dict(en="Productions", it="Produzioni", es="Producciones")),
    ("narration", dict(en="Video and Voiceover", it="Video e doppiaggio", es="Video y narración")),
    ("biography", dict(en="Biography", it="Biografia", es="Biografía")),
    ("soundbetter", dict(en="SoundBetter", it="SoundBetter", es="SoundBetter")),
    ("contact", dict(en="Contact", it="Contatti", es="Contactos")),
]

META_DESC = dict(
    en="This is Angelo Iossa. Father, Husband, fan of Jesus, Musician.",
    it="Sono Angelo Iossa. Papà, marito, fan di Gesù Cristo, Musicista.",
    es="Este es Angelo Iossa. Padre, esposo, seguidor de Jesucristo, músico.",
)

QUOTE = dict(
    en="“Whatever your work is, put your heart into it as done for the Lord and not for human beings.”",
    it="“Qualunque cosa facciate, fatela di buon animo, come per il Signore e non per gli uomini.”",
    es="“Cualquiera que sea su trabajo, háganlo de corazón, como para el Señor y no para los hombres.”",
)

T = {}

T["disc_intro"] = dict(
    en="I wrote and performed [hundreds of songs](#streaming), between solo projects and collaborations, formerly in Electronic Dance Music, currently in Contemporary Christian Music. Here is some of my favourites works:",
    it="Ho scritto e interpretato [centinaia di canzoni](#streaming), tra progetti solisti e collaborazioni, precedentemente nel campo della Musica Dance Elettronica e attualmente nel panorama della Musica Cristiana Contemporanea. Ecco alcuni dei miei lavori preferiti:",
    es="He escrito y cantado [cientos de temas](#streaming), en proyectos como solista y colaboraciones, antes en Música Electrónica y actualmente en Música Cristiana Contemporánea. Acá te dejo algunas de mis obras favoritas:",
)

T["artist_title"] = dict(
    en="Nurturing Artistry with Purpose: A Decade of Passionate Artist Development",
    it="Coltivare i Talenti: Un Decennio di Appassionato Sviluppo Artistico",
    es="Una Década de Apasionado Desarrollo Artístico",
)
T["artist_text"] = dict(
    en="I've been immersed in music for over a decade, working on numerous projects. Thrilled to share my expertise in online artist development classes. Whether it's singing, songwriting, or navigating the music world, I've got you. I’m not just a vocal coach. My passion for helping young artists is fueled by faith. Let's turn your passion into artistry—join me, and let's create some music magic together! 🌟🎶",
    it="Sono immerso nell’industria musicale da oltre un decennio, lavorando dietro le quinte di numerosi progetti. Mi emoziona condividere la mia esperienza nelle mie lezioni di Artist Development. Che si tratti di canto, composizione, navigare le acque del music business o semplicemente assisterti come coach durante la tua registrazione vocale, sono qui per te. Ma non sono solo un vocal coach. La mia passione nell'aiutare giovani artisti è alimentata dalla fede. Trasformiamo la tua passione in arte: iniziamo un percorso personalizzato per te e creiamo insieme qualcosa di meraviglioso! 🌟🎶",
    es="He estado inmerso en la música por más de una década, trabajando en numerosos proyectos. Emocionado de compartir mi experiencia en clases de desarrollo artístico en línea. Ya sea cantando, escribiendo canciones o navegando en el mundo musical, estoy aquí para ti. No soy solo un entrenador vocal. Mi pasión por ayudar a jóvenes artistas está impulsada por la fe. Transformemos tu pasión en arte. Únete a mí y creemos juntos música hermosa. 🌟🎶",
)
T["artist_cta"] = dict(
    en="BOOK YOUR ONLINE LESSON NOW",
    it="PRENOTA LA TUA LEZIONE ONLINE",
    es="RESERVA TU CLASE EN LÍNEA AHORA",
)

T["mcn_sub"] = dict(en="Music House, Tandil", it="Casa di Musica, Tandil", es="Casa de Música, Tandil")
T["mcn_text"] = dict(
    en="More than a recording studio or a music school: a home to nurture talent. Professional record production services, lessons and workshops.",
    it="Più di uno studio di registrazione o di una scuola di musica: una casa dove coltivare il talento. Servizi professionali discografici, lezioni e laboratori.",
    es="Más que un estudio de grabación o una escuela de música: un hogar para cultivar talento. Servicios profesionales discográficos, clases y talleres.",
)

T["live_title"] = dict(
    en="Live Band Performance For Your Wedding",
    it="Live Band Performance Per Wedding",
    es="Shows En Vivo Para Fiestas",
)
T["live_text"] = dict(
    en="As a catholic musician, I’m thrilled to let you know that I can perform at both your wedding church ceremony and after party. Take a look at my band [here](https://sonmusiclive.com):",
    it="In qualità di musicista cattolico, è un onore per me poter cantare durante entrambi i momenti cruciali del matrimonio: sia la celebrazione del rito liturgico, sia il ricevimento successivo. Per conoscere meglio la mia band e il mio progetto, ti invito a dare un'occhiata [qui](https://sonmusiclive.com):",
    es="Como músico católico, me emociona informarte que puedo tocar tanto en la ceremonia religiosa de tu boda como en la fiesta posterior. Échale un vistazo a mi banda [aquí](https://sonmusiclive.com):",
)

T["song_title"] = dict(
    en="Songdesign: Technique vs Inspiration",
    it="Songdesign: Tecnica vs Ispirazione",
    es="Diseño de Canciones: Técnica vs Inspiración",
)
T["song_text"] = dict(
    en="I really enjoy writing songs—it just comes to me naturally. Not every song is perfect, but I'd love [to share how I do it](#contact). Check out this playlist of songs I made for myself and other artists. It has stories and feelings in each one. Let's explore them together!",
    it="Mi diverto molto a scrivere canzoni, è qualcosa che mi viene naturale. Non tutte le canzoni escono fuori perfette, ma mi piace [condividere con te come lo faccio](#contact). Dai un'occhiata a questa playlist di brani che ho creato per me stesso e per altri artisti. Ognuno ha storie e sentimenti. Esploriamoli insieme!",
    es="Disfruto mucho escribir canciones, es algo que me sale naturalmente. No todas las canciones son perfectas, pero me encantaría [compartir cómo lo hago](#contact). Échale un vistazo a esta lista de reproducción con canciones que hice para mí y otros artistas. Cada una tiene sus propias historias y sentimientos. ¡Vamos a explorarlas juntos!",
)

T["cantammo_text"] = dict(
    en="In the heart of Naples, Italy, I am deeply honored to share the project that fills my heart with immense pride— the art collective 'Cantàmmo a Gesù!' This venture goes beyond crafting music; it is a testament to our encounter with Jesus Christ and a shared journey towards holiness. It's more than a band; it's a canvas for expressing faith and devotion through Catholic content, ranging from soul-stirring songs to inspiring musicals.",
    it="Dal cuore di Napoli, è per me un profondo onore condividere un progetto che riempie il mio cuore di immensa fierezza: il collettivo artistico 'Cantàmmo a Gesù!'. Questa iniziativa va oltre la creazione musicale; è una testimonianza del nostro incontro con Gesù Cristo e di un percorso condiviso verso la santità. È più di una band; è una tela su cui rappresentare l'arte secondo il cuore di Dio attraverso contenuti cattolici, che spaziano da canti ispirati a veri e propri musical...",
    es="En el corazón de Nápoles, Italia, me llena de orgullo compartir el proyecto que me llena el alma: el colectivo artístico 'Cantàmmo a Gesù!' Esto va más allá de hacer música; es un testimonio de nuestro encuentro con Jesucristo y un viaje compartido hacia la santidad. No es solo una banda; es un lienzo para expresar la fe y la devoción a través de contenido católico, desde canciones que te llegan al fondo del alma hasta musicales que te inspiran. ¡Te invito a sumergirte en este viaje con nosotros!",
)

T["musicals_title"] = dict(
    en="Crafting Christian Musicals: Bringing Bible Stories to Life",
    it="Creazione di Musical Cristiani: Dare Vita alle Storie della Bibbia",
    es="Creando Musicales Cristianos: Dando Vida a las Historias Bíblicas",
)
T["musicals_text"] = dict(
    en="I played a big role in a national musical, '[C'era una volta... Scugnizzi](https://www.youtube.com/watch?v=GJB-COh_0Z8)', and Disney classics have always been my thing. That musical passion led me to join the spiritual journey with Cantàmmo a Gesù, where I put all my creativity into two special musicals: 'Rallégrati,' telling the story of Jesus' birth, and 'M' Shalem,' about His journey to the Crucifixion. I wrote and produced the music for these works, and my amazing youth family in Naples performed them. It's not just music; it's our way of sharing faith and art together.",
    it="Anni fa ho preso parte ad un musical stupendo, '[C'era una volta... Scugnizzi](https://www.youtube.com/watch?v=GJB-COh_0Z8)', e sono sempre stato innamorato dei classici Disney. Questa passione per il musical, unita alle ispirazioni del Signore e le iniziative della comunità per il progetto Cantàmmo a Gesù!, ha dato vita a due musical in cui ho messo tutta la mia arte: 'Rallégrati,' che racconta la storia della natività di Gesù, e 'M' Shalem', che rivive la Sua dolorosa Passione. Ho composto e prodotto la colonna sonora di queste opere, che i miei giovani hanno realizzato. Non è solo musica; è un modo meraviglioso per evangelizzare e allo stesso tempo cambiare il proprio cuore.",
    es="Tuve un rol importante en un musical nacional, '[C'era una volta... Scugnizzi](https://www.youtube.com/watch?v=GJB-COh_0Z8)', y siempre me fascinaron los clásicos de Disney. Esa pasión por los musicales me llevó a sumarme al viaje espiritual con Cantàmmo a Gesù, donde volqué toda mi creatividad en dos musicales especiales: 'Rallégrati', contando la historia del nacimiento de Jesús, y 'M' Shalem', sobre Su camino hacia la Crucifixión. Escribí y produje la música para estas obras, y mi increíble familia juvenil en Nápoles las interpretó. No es solo música; es nuestra manera de compartir fe y arte juntos.",
)

T["narr_title"] = dict(
    en="Faithful Narration",
    it="Voce di uno che grida nel deserto...",
    es="Narrando lo Sagrado en Proyectos de Evangelización",
)
T["narr_text"] = dict(
    en="I've found my vocation in giving voice to the sacred in as many forms as possible. With a humble spirit, I've had the honor of contributing to projects for the \"Servizio Nuove Forme di Evangelizzazione\" in the Archdiocese of Naples—creating videos, producing soundtracks, and most significantly, lending my voice. Among these endeavors, a project close to my heart involves narrating the Bible for Don Michele Madonna's YouTube channel—with more projects like this to come.",
    it="Ho scoperto nuovi doni nel tentativo di 'dare voce' al sacro in molte forme possibili. Ho avuto l'onore di contribuire a progetti per il 'Servizio Nuove Forme di Evangelizzazione' dell'Arcidiocesi di Napoli: creando video, producendo colonne sonore e, soprattutto, prestando la mia voce. Tra questi lavori, un progetto a cui tengo particolarmente è la lettura della Bibbia per il canale YouTube di Don Michele Madonna, con altri progetti simili in arrivo.",
    es="He encontrado mi vocación al dar voz a lo sagrado en tantas formas como sea posible. He tenido el honor de contribuir a proyectos para el \"Servizio Nuove Forme di Evangelizzazione\" en la Arquidiócesis de Nápoles: creando videos, produciendo bandas sonoras y, lo más significativo, prestando mi voz. Entre estos esfuerzos, un proyecto muy querido para mí implica narrar la Biblia para el canal de YouTube de Don Michele Madonna, con más proyectos como este en camino.",
)
T["narr_cap2"] = dict(
    en="VIDEO PRODUCTION AND VOICEOVER",
    it="PRODUZIONE VIDEO E DOPPIAGGIO",
    es="PRODUCCIÓN DE VIDEO Y NARRACIÓN",
)

T["bio_title"] = dict(en="Biography", it="Biografia", es="Biografía")
T["bio_text"] = dict(
    en="""Angelo Iossa, known as Iossa, comes from the small town of Villa Literno, a few kilometres from Naples, and is an Italian singer, songwriter and producer. As a Catholic Christian music artist rooted in contemporary popular music, in his works he sings in Italian, Neapolitan, English or Spanish, according to the cultural and stylistic expression of each project.

He began his artistic path in 2009 on the Italian talent show “Amici di Maria De Filippi” and then took part in the musical “C’Era Una Volta… Scugnizzi” in 2010.

After that, Angelo focused on electronic music, collaborating with various DJs and producers. One of his hits in this genre, “Surrender”, co-produced with Daddy’s Groove and Mindshake, became popular in 2013 thanks to David Guetta, who included it in his shows and shared the stage with Iossa.

He released his first live album, “Unplugged Live”, in 2015, and his first studio album, “Life Will Always Shine”, in 2019.

Seeking a deeper connection with his faith, Angelo chose a short break from the spotlight to focus on his family and support new talents in Naples, where he lived for 10 years.

As co-founder of “Cantàmmo a Gesù!”, a Catholic music company in Naples, Angelo created content unique in its genre, with the aim of evangelization. The Cantàmmo a Gesù! catalogue includes two musicals and a great many albums with international and national Catholic music hits, such as “M’ Shalem” and “Figlio di Re”, and Iossa’s discography is enriched with many more gems, as well as new collaborations with artists and producers such as Roger Ryan and Jonatan Narváez.

Since 2023, Angelo Iossa has lived in Tandil, Argentina, with his family. He sings among the tenors of the Coro Estable de Tandil and studies lyric singing and piano at the Isaías Orbe Conservatory. In his music studio, called Madre Del Canto Nuovo, in the city centre, he puts his gifts at the service of local artists through record production, collaborations, music education and artistic development.""",
    it="""Angelo Iossa, conosciuto come Iossa, è originario del piccolo paese di Villa Literno, a pochi chilometri da Napoli, ed è un cantante, compositore e produttore italiano. Come artista di musica cristiana cattolica di radice popolare contemporanea, nelle sue opere lo si ascolta cantare in italiano, napoletano, inglese o spagnolo, secondo l’espressione culturale e stilistica di ciascun progetto.

Ha iniziato il suo percorso artistico nel 2009 nel talent show italiano “Amici di Maria De Filippi” e ha poi partecipato al musical “C’Era Una Volta… Scugnizzi” nel 2010.

Dopo di ciò, Angelo si è concentrato sulla musica elettronica, collaborando con vari DJ e produttori. Uno dei suoi successi in questo genere, “Surrender”, co-prodotto con Daddy’s Groove e Mindshake, è diventato popolare nel 2013 grazie a David Guetta, che lo ha inserito nei suoi show e ha condiviso il palco con Iossa.

Pubblica il suo primo album dal vivo, “Unplugged Live”, nel 2015, e il suo primo album in studio, “Life Will Always Shine”, nel 2019.

Cercando una connessione più profonda con la sua fede, Angelo ha scelto una breve pausa dai riflettori per dedicarsi alla famiglia e sostenere i nuovi talenti a Napoli, dove ha vissuto per 10 anni.

Come co-fondatore di “Cantàmmo a Gesù!”, una compagnia di musica cattolica a Napoli, Angelo è stato creatore di contenuti unici nel loro genere, con l’obiettivo dell’evangelizzazione. Il catalogo di Cantàmmo a Gesù! conta due musical e moltissimi dischi con successi internazionali e nazionali di musica cattolica, come “M’ Shalem” e “Figlio di Re”, e la discografia di Iossa si arricchisce di molte altre perle, oltre a nuove collaborazioni con artisti e produttori come Roger Ryan e Jonatan Narváez.

Dal 2023, Angelo Iossa vive a Tandil, in Argentina, con la sua famiglia. È corista tra i tenori del Coro Estable de Tandil e studente di canto lirico e pianoforte presso il Conservatorio Isaías Orbe. Nel suo studio di musica, intitolato Madre Del Canto Nuovo, nel centro della città, mette i suoi doni al servizio degli artisti locali con registrazioni di dischi, collaborazioni, educazione musicale e sviluppo artistico.""",
    es="""Angelo Iossa, conocido como Iossa, es originario del pequeño pueblo de Villa Literno, a pocos kilómetros de Nápoles, y es un cantante, compositor y productor italiano. Como artista de música cristiana católica de raíz popular contemporánea, en sus obras se le escucha cantar en italiano, napolitano, inglés o español, según la respectiva expresión cultural y estilística de cada proyecto.

Comenzó su camino artístico en 2009 en el talent show italiano “Amici di Maria De Filippi” y después participó en el musical “C’Era Una Volta… Scugnizzi” en 2010.

Luego de eso, Angelo se enfocó en la música electrónica, colaborando con varios DJs y productores. Uno de sus éxitos en este género, “Surrender”, coproducido con Daddy’s Groove y Mindshake, se hizo popular en 2013 gracias a David Guetta, quien la incluyó en sus shows y compartió el escenario con Iossa.

Publica su primer álbum en vivo, “Unplugged Live” 2015, y su primer álbum de estudio, “Life Will Always Shine” 2019.

Buscando una conexión más profunda con su fe, Angelo optó por un breve receso de los focos para centrarse en su familia y apoyar a nuevos talentos en Nápoles, donde vivió durante 10 años.

Como cofundador de “Cantàmmo a Gesù!”, una compañía de música católica en Nápoles, Angelo fue creador de contenido único en su género, con el objetivo de la evangelización. El catálogo de Cantàmmo a Gesù! cuenta con dos musicales y muchísimos discos con éxitos internacionales y nacionales de música católica, como “M’ Shalem” y “Figlio di Re”, y la discografía de Iossa se enriquece con muchas joyas más, además de nuevas colaboraciones con artistas y productores como Roger Ryan y Jonatan Narváez.

Desde 2023, Angelo Iossa vive en Tandil, Argentina, con su familia. Es coreuta entre los tenores del Coro Estable de Tandil y estudiante de canto lírico y piano en el Conservatorio Isaías Orbe. En su estudio de música, intitulado Madre Del Canto Nuovo, desde el centro de la ciudad, se ocupa de brindar sus dones al servicio de los artistas locales con grabaciones de discos, colaboraciones, educación musical y desarrollo artístico.""",
)

T["sb_title"] = dict(
    en="I’m music services provider on SoundBetter",
    it="Puoi ingaggiarmi su SoundBetter",
    es="Soy proveedor de servicios musicales en SoundBetter",
)
T["sb_text"] = dict(
    en="Ready to take your music to the next level? Whether it's songwriting, production, or recording, I've got you covered. Book my services on SoundBetter and let's create something extraordinary together. With SoundBetter, your investment is safeguarded, guaranteeing a smooth and secure collaboration. Elevate your sound, and let's make music that stands out. Your journey to exceptional music starts here!",
    it="Pronto a portare la tua musica al livello successivo? Che si tratti di scrittura di canzoni, produzione o registrazione, sono qui per te. Prenota i miei servizi su SoundBetter e creiamo qualcosa di straordinario insieme. Con SoundBetter, il tuo investimento è protetto, garantendo una collaborazione fluida e sicura. Eleva il tuo suono e facciamo musica che si distingua. Il tuo viaggio verso la musica eccezionale inizia qui!",
    es="¿Listo para llevar tu música al siguiente nivel? Ya sea en composición, producción o grabación, estoy aquí para ayudarte. Reserva mis servicios en SoundBetter y creemos algo extraordinario juntos. Con SoundBetter, tu inversión está protegida, garantizando una colaboración fluida y segura. Mejora tu sonido y hagamos música que se destaque. ¡Tu camino hacia una música excepcional comienza aquí!",
)

T["contact_title"] = dict(en="Say Hello!", it="Contatti", es="Contactos")

CAPTIONS = dict(
    lwas=dict(en="LIFE WILL ALWAYS SHINE (2019)", it="LIFE WILL ALWAYS SHINE (2019)", es="LIFE WILL ALWAYS SHINE (2019)"),
)


# ---------------------------------------------------------------- HELPERS
def md(s):
    s = html.escape(s, quote=False)

    def link(m):
        url = m.group(2)
        ext = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
        return f'<a href="{url}"{ext}>{m.group(1)}</a>'

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, s)


def paras(s):
    out = []
    for p in s.strip().split("\n\n"):
        out.append("<p>" + "<br>".join(md(x.strip()) for x in p.strip().split("\n")) + "</p>")
    return "".join(out)


def tr(d, tag="span", fmt=md):
    return "".join(f'<{tag} class="l" lang="{l}">{fmt(d[l])}</{tag}>' for l in LANGS)


def yt(vid=None, lst=None, caption=None, label="YouTube", thumb=None):
    if vid:
        href = f"https://www.youtube.com/watch?v={vid}"
        data = f'data-id="{vid}"'
        inner = (
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" '
            f'loading="lazy" width="480" height="360">'
        )
        cls = "yt"
    else:
        href = f"https://www.youtube.com/playlist?list={lst}"
        data = f'data-list="{lst}"'
        if thumb:
            inner = (
                f'<img src="https://i.ytimg.com/vi/{thumb}/hqdefault.jpg" alt="" '
                f'loading="lazy" width="480" height="360">'
            )
            cls = "yt"
        else:
            inner = f'<span class="pl-title">{html.escape(caption or "")}</span>'
            cls = "yt pl"
    cap = f"<figcaption>{html.escape(caption)}</figcaption>" if (caption and (vid or thumb)) else ""
    return (
        f'<figure class="vid"><a class="{cls}" href="{href}" {data} '
        f'aria-label="{html.escape(label)}" target="_blank" rel="noopener">'
        f'{inner}<span class="play" aria-hidden="true"></span></a>{cap}</figure>'
    )


DIMS = {
    "hero": ((2400, 1388), (1100, 954)), "artist": ((1600, 1000), (900, 1125)),
    "band": ((2000, 1333), (1000, 667)), "bio": ((1100, 1374), (800, 1000)),
    "contact": ((1300, 1625), (1000, 1498)), "songwriting": ((2000, 1333), (1000, 667)),
    "musicals": ((1800, 1012), (900, 1126)),
}


def pic(name, alt="", cls="ph", eager=False):
    (dw, dh), (mw, mh) = DIMS[name]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (
        f'<picture class="{cls}">'
        f'<source media="(max-width:859px)" srcset="/images/{name}-m.webp" width="{mw}" height="{mh}">'
        f'<img src="/images/{name}-d.webp" width="{dw}" height="{dh}" alt="{html.escape(alt)}" {load} decoding="async">'
        f"</picture>"
    )


def simg(name, w, h, cls="", alt="", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="/images/{name}" width="{w}" height="{h}" alt="{html.escape(alt)}" '
            f'{load} decoding="async">')


def h2(label_dict, extra=""):
    return f'<h2>{tr(label_dict)}{extra}</h2>'


def clamp(inner):
    return f'<div class="clamp" data-clamp>{inner}</div>'


def section(sid, title_html, body_html, media_html="", cls="", photo=""):
    ph = f'<div class="photo">{photo}</div>' if photo else ""
    media = f'<div class="media">{media_html}</div>' if media_html else ""
    split = " split" if (media_html or photo) else ""
    return (
        f'<section id="{sid}" class="sec {cls}"><div class="wrap">'
        f'{title_html}<div class="cols{split}">{ph}<div class="txt">{body_html}</div>{media}</div>'
        f"</div></section>"
    )


def icon(kind):
    paths = {
        "youtube": '<path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1c.4-1.6.5-3.2.5-4.8s-.1-3.200-.5-4.800ZM9.800 15V9l5.200 3Z"/>',
        "mail": '<path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm1 2.300V17h16V7.300l-8 5.300Z"/>',
        "soundcloud": '<path d="M17.500 17H7a4 4 0 0 1-.6-8A5.500 5.500 0 0 1 17 8.500 4.300 4.300 0 0 1 17.500 17Z"/>',
        "spotify": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm4.600 14.400a.6.6 0 0 1-.8.200c-2.200-1.300-4.900-1.600-8.100-.9a.6.6 0 1 1-.3-1.200c3.500-.8 6.500-.5 8.900 1a.6.6 0 0 1 .3.900Zm1.200-2.700a.7.700 0 0 1-1 .2c-2.500-1.500-6.200-2-9.100-1.100a.7.700 0 1 1-.4-1.300c3.300-1 7.400-.5 10.300 1.200a.7.700 0 0 1 .2 1Zm.1-2.800C15 9.200 10.200 9 7.400 9.900a.8.800 0 1 1-.5-1.500c3.200-1 8.500-.8 11.800 1.100a.8.800 0 0 1-.8 1.400Z"/>',
        "instagram": '<path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5Zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3Zm5 3.500A4.500 4.500 0 1 1 7.500 12 4.500 4.500 0 0 1 12 7.500Zm0 2A2.500 2.500 0 1 0 14.500 12 2.500 2.500 0 0 0 12 9.500Zm5.300-3.800a1.100 1.100 0 1 1-1.100 1.100 1.100 1.100 0 0 1 1.100-1.100Z"/>',
    }
    return f'<svg viewBox="0 0 24 24" width="28" height="28" fill="currentColor" aria-hidden="true">{paths[kind]}</svg>'


def contact_btn(kind, label, url):
    ext = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
    return f'<a class="cbtn" href="{url}"{ext}>{icon(kind)}<span>{label}</span></a>'


# ---------------------------------------------------------------- PAGINA
DSLIDES = [
    dict(k="dean", href="/JesusTheGreatIAM/",
         lab=dict(en="with Dean Mark Hilario Enoza", it="con Dean Mark Hilario Enoza", es="con Dean Mark Hilario Enoza"),
         title=dict(en="PROPHETIC ART\nAND TESTIMONY", it="ARTE PROFETICA\nE TESTIMONIANZA", es="ARTE PROFÉTICO\nY TESTIMONIO"),
         txt=dict(en="Rock-Gospel infused Christian Music listening experience powered by original paintings", it="Esperienza d'ascolto di musica cristiana intrisa di Rock-Gospel, alimentata da dipinti originali", es="Experiencia de escucha de música cristiana con influencias de Rock-Gospel, impulsada por pinturas originales"),
         sub='<a href="/JesusTheGreatIAM/">Jesus The Great I AM</a> · <a href="/TrinityTrilogy/">Trinity Trilogy</a>'),
    dict(k="jon", href="/MusicaCatolicaArgentina/", lab=dict(en="For Evangelization", it="Per l'Evangelizzazione", es="Para la Evangelización"),
         title=dict(en="Catholic Music in Argentina", it="Musica Cattolica in Argentina", es="Música Católica en Argentina"),
         txt=dict(en="Enjoy the session recorded live in Rosario with Jonatan Narváez, and much more.", it="Goditi la sessione registrata dal vivo a Rosario con Jonatan Narváez e tanto altro.", es="Disfruta la sesión grabada en vivo en Rosario con Jonatan Narváez y mucho más.")),
    dict(k="porta", href="/UnaPortaDiSperanza/",
         lab=dict(en="For Evangelization", it="Per l'Evangelizzazione", es="Para la Evangelización"), title="Una porta di speranza",
         txt=dict(en="All the inspirations born from the Cantàmmo a Gesù! project!", it="Tutte le ispirazioni nate dal progetto Cantàmmo a Gesù!", es="¡Todas las inspiraciones nacidas del proyecto Cantàmmo a Gesù!")),
    dict(k="film", img="/images/film-mobile.webp", lab=dict(en="Cinema and theatre", it="Cinema e teatro", es="Cine y teatro"), title="Io voglio di più",
         txt=dict(en="The short film Oltre lo Schermo by Emanuele Palumbo, with my soundtrack, the musical C'era una volta... Scugnizzi and other songs of mine in Neapolitan.", it="Il cortometraggio Oltre lo Schermo di Emanuele Palumbo, con la mia colonna sonora, il musical C'era una volta... Scugnizzi e altre mie canzoni in napoletano.", es="El cortometraje Oltre lo Schermo de Emanuele Palumbo, con mi banda sonora, el musical C'era una volta... Scugnizzi y otras canciones mías en napolitano.")),
    dict(k="dance", lab=dict(en="Dance and EDM", it="Dance ed EDM", es="Dance y EDM"), title="Surrender",
         txt=dict(en="My collaborations in dance music, in English. With Unplugged Live.", it="Le mie collaborazioni nella musica dance, in inglese. Con Unplugged Live.", es="Mis colaboraciones en música dance, en inglés. Con Unplugged Live.")),
    dict(k="lwas", lab=dict(en="Pop in English", it="Pop in inglese", es="Pop en inglés"), title="Life Will Always Shine",
         txt=dict(en="English pop songs that tell stories through my values.", it="Canzoni pop in inglese che raccontano storie attraverso i miei valori.", es="Canciones pop en inglés que cuentan historias a través de mis valores.")),
    dict(k="tib", lab=dict(en="Cinematic pop", it="Pop cinematico", es="Pop cinematográfico"), title="Tiberio Gracco",
         txt=dict(en="Cinematic indie pop in English.", it="Pop cinematico e indie in inglese.", es="Pop indie cinematográfico en inglés.")),
]
DISCOVER = dict(en="Discover", it="Scopri", es="Descubrir")


def disc_slide(s):
    bg = ""
    if s["k"] == "dean":
        paints = "".join(f'<i style="background-image:url(/TrinityTrilogy/img/{n}.webp)"></i>' for n in ("masterpiece", "already-loved", "outpour"))
        panels = "".join(f'<i style="background-image:url(/JesusTheGreatIAM/img/dean-{n}.jpg);animation-delay:{i*4}s"></i>' for i, n in enumerate(("born", "body", "healed", "table")))
        bg = f'<div class="ds-paints" aria-hidden="true">{paints}</div><div class="ds-frame" aria-hidden="true">{panels}</div>'
    elif s["k"] == "jon":
        bg = ('<video class="ds-vid" muted loop playsinline preload="none" poster="/assets/video/jon-poster.jpg" aria-hidden="true">'
              '<source src="/assets/video/jon-loop.webm" type="video/webm"><source src="/assets/video/jon-loop.mp4" type="video/mp4"></video>')
    elif s["k"] == "porta":
        bg = ('<video class="ds-vid" muted loop playsinline preload="none" poster="/assets/video/porta-poster.jpg" aria-hidden="true">'
              '<source src="/assets/video/porta-loop.webm" type="video/webm"><source src="/assets/video/porta-loop.mp4" type="video/mp4"></video>')
    elif s.get("img"):
        bg = f'<div class="ds-img" style="background-image:url({s["img"]})" aria-hidden="true"></div>'
    title_html = tr(s["title"], "span", lambda t: html.escape(t).replace(chr(10), "<br>")) if isinstance(s["title"], dict) else html.escape(s["title"]).replace(chr(10), "<br>")
    txt = (f'<div class="ds-txt"><span class="ds-lab">{tr(s["lab"])}</span><strong class="ds-title">{title_html}</strong>'
           f'<span class="ds-p">{tr(s["txt"])}</span>'
           + (f'<span class="ds-sub">{s["sub"]}</span>' if s.get("sub") else "")
           + (f'<span class="ds-cta">{tr(DISCOVER)} →</span>' if s.get("href") else "") + "</div>")
    cls = f'ds ds-{s["k"]}'
    if s.get("href"):
        return f'<div class="{cls} ds-lnk">{bg}{txt}<a class="ds-main" href="{s["href"]}" aria-label="{html.escape(s["title"]["en"] if isinstance(s["title"], dict) else s["title"]).replace(chr(10), " ")}"></a></div>'
    return f'<div class="{cls}">{bg}{txt}</div>'


def disc_section():
    slides = "".join(disc_slide(s) for s in DSLIDES)
    dots = "".join('<i></i>' for _ in DSLIDES)
    return (
        '<section id="discography" class="sec disc"><div class="wrap">' + h2(NAV[0][1])
        + f'<div class="lead">{tr(T["disc_intro"], "div", lambda s: "<p>" + md(s) + "</p>")}</div></div>'
        f'<div class="dcar" data-dcar><div class="dtrack">{slides}</div>'
        '<button type="button" class="dnav prev" aria-label="Prev">←</button><button type="button" class="dnav next" aria-label="Next">→</button></div>'
        f'<div class="ddots" aria-hidden="true">{dots}</div></section>'
    )



def build_index():
    nav_links = "".join(
        f'<li><a href="#{sid}">{tr(lab)}</a></li>' for sid, lab in NAV
    )
    lang_btns = "".join(
        f'<button type="button" data-lang="{l}" aria-pressed="false">{l.upper()}</button>'
        for l in LANGS
    )

    header = f"""
<header class="top">
  <a class="brand" href="#top" aria-label="IOSSA"><img src="/assets/iossa-wordmark.svg" alt="IOSSA" width="2082" height="1896"></a>
  <div class="tools">
    <div class="langs" role="group" aria-label="Language">{lang_btns}</div>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">
      <span class="bars" aria-hidden="true"></span>
      <span class="sr">{tr(UI["menu"])}</span>
    </button>
  </div>
</header>
<nav id="menu" class="menu" hidden aria-label="Menu"><ul>{nav_links}</ul></nav>
"""

    hero = f"""
<section id="top" class="hero">
  <div class="stage">
    <h1 class="wm"><img src="/assets/iossa-wordmark.svg" alt="IOSSA" width="2082" height="1896" fetchpriority="high"></h1>
    <picture class="cut">
      <source media="(max-width:859px)" srcset="/images/hero-m.webp" width="1100" height="954">
      <img src="/images/hero-d.webp" width="2400" height="1384" alt="" fetchpriority="high" decoding="async">
    </picture>
  </div>
  <div class="hero-txt wrap">
    <blockquote><p>{tr(QUOTE)}</p><cite>Col 3, 23</cite></blockquote>
    <div class="hero-cta">
      <a class="btn" href="#discography">{tr(UI['portfolio'])}</a>
      <a class="btn ghost" href="#artist-development">{tr(UI['services'])}</a>
    </div>
  </div>
</section>
"""

    secs = []

    # DISCOGRAFIA (carosello di progetti)
    secs.append(disc_section())

    # ARTIST DEVELOPMENT
    secs.append(section(
        "artist-development",
        f'<h2>{tr(T["artist_title"])}</h2>',
        clamp(tr(T["artist_text"], "div", lambda s: "<p>" + md(s) + "</p>"))
        + f'<a class="btn" href="{L["mcn_book"]}" target="_blank" rel="noopener">{tr(T["artist_cta"])}</a>',
        yt(vid=V["spero"], caption="SUD IN SOUND - SPERO (2020)", label="Sud in Sound - Spero (2020)"),
        photo=pic("artist"),
    ))

    # MADRE DEL CANTO NUOVO
    secs.append(
        f'<section id="madre-del-canto-nuovo" class="sec mcn"><div class="wrap"><div class="mcn-grid">'
        f'<div class="mcn-brand"><h2 class="sr">Madre del Canto Nuovo — {tr(T["mcn_sub"])}</h2>'
        + simg("mcn-logo.webp", 1000, 1265, "mcn-logo", "Madre del Canto Nuovo, Casa de Música Tandil")
        + '</div><div class="mcn-body">'
        + tr(T["mcn_text"], "div", lambda s: "<p>" + md(s) + "</p>")
        + f'<div class="btns"><a class="btn" href="{L["mcn_site"]}" target="_blank" rel="noopener">{tr(UI["visit"])} ↗</a>'
        f'<a class="btn ghost" href="{L["mcn_ig"]}" target="_blank" rel="noopener">Instagram ↗</a></div>'
        f'<p class="addr"><a href="{L["mcn_map"]}" target="_blank" rel="noopener">Av. Santamarina 261, Tandil, Buenos Aires ↗</a></p>'
        + '</div><div class="mcn-photo">'
        + simg("mcn-studio.webp", 1600, 900, "ph", "Madre del Canto Nuovo — studio")
        + "</div></div></div></section>"
    )

    # LIVE BAND
    secs.append(section(
        "live-band", f'<h2>{tr(T["live_title"])}</h2>',
        tr(T["live_text"], "div", lambda s: "<p>" + md(s) + "</p>"),
        yt(vid=V["band"], caption="IOSSA BAND - SON MUSIC LIVE", label="Iossa Band - Son Music Live")
        + yt(vid=V["libano"], caption="IL RITO CATTOLICO DEL MATRIMONIO - VIENI DAL LIBANO", label="Vieni dal Libano"),
        photo=pic("band"),
    ))

    # SONGWRITING
    secs.append(section(
        "songwriting", f'<h2>{tr(T["song_title"])}</h2>',
        tr(T["song_text"], "div", lambda s: "<p>" + md(s) + "</p>"),
        f'<iframe class="spotify" src="https://open.spotify.com/embed/playlist/{L["spotify"]}?utm_source=generator&theme=0" '
        f'width="100%" height="352" frameborder="0" loading="lazy" title="Spotify" '
        f'allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"></iframe>',
        photo=pic("songwriting"),
    ))

    # CANTAMMO A GESU
    secs.append(section(
        "cantammo-a-gesu", h2(NAV[5][1]),
        clamp(tr(T["cantammo_text"], "div", lambda s: "<p>" + md(s) + "</p>"))
        + f'<div class="btns"><a class="btn" href="{L["cantammo_site"]}" target="_blank" rel="noopener">cantammoagesu.com ↗</a>'
        f'<a class="btn ghost" href="{L["cantammo_yt"]}" target="_blank" rel="noopener">YouTube ↗</a></div>'
        ,
        yt(vid=V["c1"], label="Cantàmmo a Gesù!") + yt(vid=V["c2"], label="Cantàmmo a Gesù!") + yt(vid=V["c3"], label="Cantàmmo a Gesù!"),
        photo=simg("cantammo-group.webp", 1600, 1219, "ph", "Cantàmmo a Gesù!"),
    ))

    # MUSICALS
    secs.append(section(
        "musicals", f'<h2>{tr(T["musicals_title"])}</h2>',
        clamp(tr(T["musicals_text"], "div", paras)),
        yt(lst=V["rallegrati_list"], thumb=PLTHUMB["rallegrati_list"], caption="RALLÉGRATI! (2022)", label="Rallégrati! (2022)")
        + yt(vid=V["mshalem_musical"], caption="M’SHALEM (2023)", label="M’Shalem (2023)"),
        photo=pic("musicals"),
    ))

    # NARRATION
    narr_media = (
        yt(lst=V["bibbia_list"], thumb=PLTHUMB["bibbia_list"], caption="LA BIBBIA AUDIO", label="La Bibbia Audio")
        + '<figure class="vid">'
        + yt(vid=V["presepe"], label="Presepe Vivente").replace('<figure class="vid">', "").replace("</figure>", "")
        + f"<figcaption>{tr(T['narr_cap2'])}</figcaption></figure>"
    )
    secs.append(section(
        "narration", f'<h2>{tr(T["narr_title"])}</h2>',
        clamp(tr(T["narr_text"], "div", lambda s: "<p>" + md(s) + "</p>")),
        narr_media,
    ))

    # BIOGRAPHY
    secs.append(section(
        "biography", f'<h2>{tr(T["bio_title"])}</h2>',
        clamp(tr(T["bio_text"], "div", paras)), cls="bio", photo=pic("bio"),
    ))

    # SOUNDBETTER
    secs.append(section(
        "soundbetter", f'<h2>{tr(T["sb_title"])}</h2>',
        clamp(tr(T["sb_text"], "div", lambda s: "<p>" + md(s) + "</p>"))
        + f'<a class="btn" href="{L["soundbetter"]}" target="_blank" rel="noopener">{tr(UI["sb_btn"])} ↗</a>',
    ))

    # CONTACT
    cbtns = (contact_btn("youtube", "YouTube", L["yt_channel"]) + contact_btn("spotify", "Spotify", L["spotify_artist"])
             + contact_btn("mail", "Email", L["mail"]))
    if L["instagram"]:
        cbtns += contact_btn("instagram", "Instagram", L["instagram"])
    cbtns += contact_btn("soundcloud", "SoundCloud", L["soundcloud"])
    contact = (
        f'<section id="contact" class="sec contact">{pic("contact", cls="cbg")}<div class="wrap">'
        f'<h2>{tr(T["contact_title"])}</h2><div class="cbtns">{cbtns}</div></div></section>'
    )

    footer = (
        '<footer class="foot">Angelo Iossa © 2026 · <a href="/privacy/">'
        + tr({"en": "Privacy and cookies", "it": "Privacy e cookie", "es": "Privacidad y cookies"}, "span", lambda s: s)
        + "</a></footer>"
    )

    head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>IOSSA</title>
<meta name="description" content="{html.escape(META_DESC['en'])}">
<meta property="og:title" content="IOSSA">
<meta property="og:description" content="{html.escape(META_DESC['en'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{L['site']}/">
<meta property="og:image" content="{L['site']}/images/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{L['site']}/">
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
<body>
"""
    tail = '\n<script src="/assets/app.js" defer></script>\n</body>\n</html>\n'
    ui_json = (
        '<script type="application/json" id="ui">'
        '{"more":{"en":"%s","it":"%s","es":"%s"},"less":{"en":"%s","it":"%s","es":"%s"},'
        '"desc":{"en":"%s","it":"%s","es":"%s"}}</script>'
        % (
            UI["more"]["en"], UI["more"]["it"], UI["more"]["es"],
            UI["less"]["en"], UI["less"]["it"], UI["less"]["es"],
            META_DESC["en"], META_DESC["it"], META_DESC["es"],
        )
    )
    items = "".join(
        f'<li><a href="{u}" target="_blank" rel="noopener" style="--c:#{ICONS[s][0]}">'
        f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{ICONS[s][1]}"/></svg><span>{n}</span></a></li>'
        for n, s, u in PLATFORMS
    )
    stream = (
        '<dialog id="streaming" class="stream" aria-labelledby="st-t"><div class="st-in">'
        f'<h2 id="st-t">{tr(UI["listen"])}</h2><ul class="st-grid">{items}</ul>'
        f'<button type="button" class="st-x" aria-label="{UI["close"]["en"]}">×</button></div></dialog>'
    )
    body = header + "<main>" + hero + "".join(secs) + contact + "</main>" + footer + stream + ui_json
    (ROOT / "index.html").write_text(head + body + tail, encoding="utf-8")

PRIV_UPDATED = {"en": "Last updated: 21 December 2026", "it": "Ultimo aggiornamento: 21 dicembre 2026", "es": "Última actualización: 21 de diciembre de 2026"}
PRIV_TITLE = {"en": "Privacy and cookies", "it": "Privacy e cookie", "es": "Privacidad y cookies"}
PRIV_BACK = {"en": "Back to the site", "it": "Torna al sito", "es": "Volver al sitio"}
PRIV = {
"en": """<h2>Data controller</h2>
<p>Angelo Iossa — <a href="mailto:info.iossa@gmail.com">info.iossa@gmail.com</a></p>
<h2>Cookies and browser storage</h2>
<p>This site does not set cookies of its own and does not use analytics, advertising or profiling tools. It only saves, in your browser (local storage, key “lang”), the language you choose. This value stays on your device and is not sent to anyone.</p>
<h2>Hosting</h2>
<p>The site is hosted by Vercel Inc. When you open it, its servers record technical connection data (such as IP address, date and time, browser type) needed to deliver and protect the service. <a href="https://vercel.com/legal/privacy-policy" target="_blank" rel="noopener">Vercel privacy policy</a>.</p>
<h2>Third-party services loaded by the site</h2>
<ul>
<li><strong>Google Fonts</strong>: the typefaces are loaded from Google servers when the page opens, so Google receives the visitor’s IP address. <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google privacy policy</a>.</li>
<li><strong>YouTube</strong>: video preview images are loaded from YouTube servers (i.ytimg.com) when they appear on the page. The video itself loads only after you tap it, through youtube-nocookie.com. YouTube may then store cookies or access information on your device. <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google/YouTube privacy policy</a>.</li>
<li><strong>Spotify</strong>: the player in the Songwriting section is loaded as you scroll near it. Spotify may use cookies or similar technologies. <a href="https://www.spotify.com/legal/privacy-policy/" target="_blank" rel="noopener">Spotify privacy policy</a>.</li>
</ul>
<p>Data processed by these providers is handled under their own policies. Links to other websites are governed by the policies of those sites.</p>
<h2>Your rights</h2>
<p>Where applicable (for example under the EU General Data Protection Regulation), you can ask for access, correction or deletion of your data and object to its processing by writing to <a href="mailto:info.iossa@gmail.com">info.iossa@gmail.com</a>. You can also lodge a complaint with the competent supervisory authority. If you write to this address, your message and email are used only to reply to you.</p>
<p>This page describes how the site works today and is updated when it changes.</p>""",
"it": """<h2>Titolare del trattamento</h2>
<p>Angelo Iossa — <a href="mailto:info.iossa@gmail.com">info.iossa@gmail.com</a></p>
<h2>Cookie e archiviazione nel browser</h2>
<p>Questo sito non imposta cookie propri e non usa strumenti di analisi, pubblicità o profilazione. Salva solo nel tuo browser (local storage, chiave «lang») la lingua che scegli. Il dato resta sul tuo dispositivo e non viene inviato a nessuno.</p>
<h2>Hosting</h2>
<p>Il sito è ospitato da Vercel Inc. All’apertura, i suoi server registrano dati tecnici di connessione (come indirizzo IP, data e ora, tipo di browser) necessari a erogare e proteggere il servizio. <a href="https://vercel.com/legal/privacy-policy" target="_blank" rel="noopener">Informativa privacy di Vercel</a>.</p>
<h2>Servizi di terze parti caricati dal sito</h2>
<ul>
<li><strong>Google Fonts</strong>: i caratteri tipografici vengono caricati dai server di Google all’apertura della pagina, quindi Google riceve l’indirizzo IP del visitatore. <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Informativa privacy di Google</a>.</li>
<li><strong>YouTube</strong>: le immagini di anteprima dei video vengono caricate dai server di YouTube (i.ytimg.com) quando compaiono nella pagina. Il video vero e proprio si carica solo dopo il tocco, tramite youtube-nocookie.com. A quel punto YouTube può memorizzare cookie o accedere a informazioni sul dispositivo. <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Informativa privacy di Google/YouTube</a>.</li>
<li><strong>Spotify</strong>: il lettore nella sezione Songwriting viene caricato quando ci si avvicina scorrendo la pagina. Spotify può usare cookie o tecnologie simili. <a href="https://www.spotify.com/legal/privacy-policy/" target="_blank" rel="noopener">Informativa privacy di Spotify</a>.</li>
</ul>
<p>I dati trattati da questi fornitori sono gestiti secondo le loro informative. I collegamenti verso altri siti sono regolati dalle politiche di quei siti.</p>
<h2>I tuoi diritti</h2>
<p>Dove applicabile (ad esempio ai sensi del Regolamento UE 2016/679, GDPR), puoi chiedere accesso, rettifica o cancellazione dei tuoi dati e opporti al trattamento scrivendo a <a href="mailto:info.iossa@gmail.com">info.iossa@gmail.com</a>. Puoi inoltre presentare reclamo all’autorità di controllo competente. Se scrivi a questo indirizzo, il tuo messaggio e la tua email sono usati solo per risponderti.</p>
<p>Questa pagina descrive come funziona il sito oggi e viene aggiornata quando cambia.</p>""",
"es": """<h2>Responsable del tratamiento</h2>
<p>Angelo Iossa — <a href="mailto:info.iossa@gmail.com">info.iossa@gmail.com</a></p>
<h2>Cookies y almacenamiento en el navegador</h2>
<p>Este sitio no establece cookies propias y no usa herramientas de análisis, publicidad o elaboración de perfiles. Solo guarda en tu navegador (almacenamiento local, clave «lang») el idioma que eliges. Ese dato permanece en tu dispositivo y no se envía a nadie.</p>
<h2>Alojamiento</h2>
<p>El sitio está alojado por Vercel Inc. Al abrirlo, sus servidores registran datos técnicos de conexión (como dirección IP, fecha y hora, tipo de navegador) necesarios para prestar y proteger el servicio. <a href="https://vercel.com/legal/privacy-policy" target="_blank" rel="noopener">Política de privacidad de Vercel</a>.</p>
<h2>Servicios de terceros cargados por el sitio</h2>
<ul>
<li><strong>Google Fonts</strong>: las tipografías se cargan desde los servidores de Google al abrir la página, por lo que Google recibe la dirección IP del visitante. <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Política de privacidad de Google</a>.</li>
<li><strong>YouTube</strong>: las imágenes de vista previa de los videos se cargan desde los servidores de YouTube (i.ytimg.com) cuando aparecen en la página. El video en sí se carga solo después de tocarlo, a través de youtube-nocookie.com. En ese momento YouTube puede almacenar cookies o acceder a información de tu dispositivo. <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Política de privacidad de Google/YouTube</a>.</li>
<li><strong>Spotify</strong>: el reproductor de la sección Songwriting se carga al acercarte al desplazar la página. Spotify puede usar cookies o tecnologías similares. <a href="https://www.spotify.com/legal/privacy-policy/" target="_blank" rel="noopener">Política de privacidad de Spotify</a>.</li>
</ul>
<p>Los datos tratados por estos proveedores se gestionan según sus propias políticas. Los enlaces a otros sitios se rigen por las políticas de esos sitios.</p>
<h2>Tus derechos</h2>
<p>Cuando corresponda (por ejemplo, según el Reglamento (UE) 2016/679, RGPD), puedes solicitar el acceso, la rectificación o la supresión de tus datos y oponerte a su tratamiento escribiendo a <a href="mailto:info.iossa@gmail.com">info.iossa@gmail.com</a>. También puedes presentar una reclamación ante la autoridad de control competente. Si escribes a esta dirección, tu mensaje y tu correo se usan solo para responderte.</p>
<p>Esta página describe cómo funciona el sitio hoy y se actualiza cuando cambia.</p>""",
}


def build_privacy():
    d = ROOT / "privacy"
    d.mkdir(exist_ok=True)
    lang_btns = "".join(
        f'<button type="button" data-lang="{l}" aria-pressed="false">{l.upper()}</button>' for l in LANGS
    )
    body = "".join(f'<div class="l" lang="{l}">{PRIV[l]}</div>' for l in LANGS)
    h1 = tr(PRIV_TITLE, "span", lambda s: s)
    upd = tr(PRIV_UPDATED, "span", lambda s: s)
    back = tr(PRIV_BACK, "span", lambda s: s)
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Privacy · IOSSA</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{L['site']}/privacy/">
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
<body>
<header class="top">
  <a class="brand" href="/" aria-label="IOSSA">IOSSA</a>
  <div class="tools"><div class="langs" role="group" aria-label="Language">{lang_btns}</div></div>
</header>
<main class="legal"><div class="wrap">
<h1>{h1}</h1>
<p class="upd">{upd}</p>
{body}
<p><a class="btn" href="/">{back}</a></p>
</div></main>
<footer class="foot">Angelo Iossa © 2026</footer>
<script src="/assets/app.js" defer></script>
</body>
</html>
"""
    (d / "index.html").write_text(page, encoding="utf-8")


def build_redirects():
    for folder, code in (("eng", "en"), ("ita", "it"), ("esp", "es")):
        d = ROOT / folder
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(
            f'<!doctype html><html lang="{code}"><head><meta charset="utf-8">'
            f'<meta http-equiv="refresh" content="0;url=/?lang={code}">'
            f'<link rel="canonical" href="{L["site"]}/">'
            f'<script>location.replace("/?lang={code}"+location.hash)</script>'
            f'<title>IOSSA</title></head><body><a href="/?lang={code}">IOSSA</a></body></html>\n',
            encoding="utf-8",
        )


if __name__ == "__main__":
    build_index()
    build_privacy()
    build_redirects()
    print("ok")
