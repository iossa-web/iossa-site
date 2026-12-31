#!/usr/bin/env python3
"""Genera JesusTheGreatIAM/index.html (pagina di lavoro EN/IT/ES, stesso meccanismo lingua del sito: <span class="l" lang="xx">)."""
import shutil
import html as _h
import re
import json
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "JesusTheGreatIAM" / "index.html"
LANGS = ("en", "it", "es")
SHOW_TRILOGY_LINK = True
BASE = "/JesusTheGreatIAM"
CONTENT = json.loads((ROOT / "jesus_content.json").read_text(encoding="utf-8"))
LYR = json.loads((ROOT / "jesus_lyrics.json").read_text(encoding="utf-8"))
STEMS = "https://stemsrecording.com"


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
            "The songs pair real human struggles with redemptive truth, and meet the listener wherever he or she is: in doubt, despair, sin or searching. The album is both evangelistic and devotional, for those meeting Jesus for the first time and for those who have walked with Him for years. The music moves between pop, intimate acoustic moments and rock, and is meant to be heard from the first song to the last as one unfolding story. It is also a devotional: each song comes with Scripture to read and a prayer, so the album can be listened to, read and prayed.",
            "Le canzoni accostano lotte umane reali e verità che redime, e incontrano chi ascolta ovunque si trovi: nel dubbio, nella disperazione, nel peccato o nella ricerca. L'album è insieme evangelizzante e devozionale, per chi incontra Gesù per la prima volta e per chi lo segue da anni. La musica passa dal pop ai momenti acustici più intimi fino al rock, e va ascoltata dalla prima all'ultima canzone come un'unica storia. È anche un devozionale: ogni canzone ha con sé brani della Scrittura da leggere e una preghiera, così l'album si può ascoltare, leggere e pregare.",
            "Las canciones unen luchas humanas reales con una verdad que redime, y encuentran al oyente donde esté: en la duda, la desesperación, el pecado o la búsqueda. El álbum es a la vez evangelizador y devocional, para quien conoce a Jesús por primera vez y para quien lo sigue desde hace años. La música pasa del pop a los momentos acústicos más íntimos y al rock, y está pensada para escucharse de la primera a la última canción como una sola historia. Es también un devocional: cada canción viene con pasajes de la Escritura para leer y una oración, de modo que el álbum puede escucharse, leerse y orarse.",
        ),
        P(
            "Every song has a painting by Dean as its cover, and every painting is a piece of the face of Jesus. Each song is also tied to a title of Jesus and a scene from the Gospels. The twelve paintings together form the complete portrait, which will be revealed with the last song.",
            "Ogni canzone ha per copertina un dipinto di Dean, e ogni dipinto è un frammento del volto di Gesù. Ogni brano è legato anche a un titolo di Gesù e a una scena del Vangelo. I dodici dipinti, messi insieme, compongono il ritratto completo, che sarà rivelato con l'ultimo brano.",
            "Cada canción tiene como portada una pintura de Dean, y cada pintura es un fragmento del rostro de Jesús. Cada canción está unida además a un título de Jesús y a una escena del Evangelio. Las doce pinturas juntas forman el retrato completo, que se revelará con la última canción.",
        ),
        P(
            "The songs come out one at a time, in three EPs (The Way, The Truth, The Life) plus a final hymn. Four pieces are out so far, collected in the EP <i>Come to My Table</i>. The songs are being revealed from the last to the first, like a Christology from below. In the final track list the album runs from <i>My Lighthouse</i> to <i>Born To You</i>, with <i>Jesus The Great I AM</i> as the closing track.",
            "Le canzoni escono una alla volta, in tre EP (The Way, The Truth, The Life) più un inno finale. Finora sono usciti quattro tasselli, raccolti nell'EP <i>Come to My Table</i>. Le canzoni vengono rivelate dall'ultima alla prima, come una cristologia dal basso. Nella tracklist finale l'album va da <i>My Lighthouse</i> a <i>Born To You</i>, con <i>Jesus The Great I AM</i> in coda a chiuderlo.",
            "Las canciones salen una a una, en tres EP (The Way, The Truth, The Life) más un himno final. Hasta ahora han salido cuatro piezas, reunidas en el EP <i>Come to My Table</i>. Las canciones se van revelando de la última a la primera, como una cristología desde abajo. En la lista final, el álbum va de <i>My Lighthouse</i> a <i>Born To You</i>, con <i>Jesus The Great I AM</i> como tema de cierre.",
        ),
        P(
            "For Dean, the album is an answered prayer: that people everywhere would know how much Jesus loves them, and that He wants to meet them at every stage of life.",
            "Per Dean l'album è una preghiera esaudita: che le persone, ovunque, sappiano quanto Gesù le ama e che vuole incontrarle in ogni stagione della vita.",
            "Para Dean, el álbum es una oración respondida: que personas en todo el mundo sepan cuánto las ama Jesús y que Él quiere encontrarse con ellas en cada etapa de la vida.",
        ),
    ],
    "h_out": P("The Life EP", "The Life EP", "The Life EP"),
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
    "lyrics": P("Lyrics", "Testo", "Letra"),
    "credits": P("Full credits", "Crediti completi", "Créditos completos"),
    "prayer": P("Prayer", "Preghiera", "Oración"),
    "lyr_draft": P(
        "Draft text from the pre-production document. To be confirmed against the released version.",
        "Testo provvisorio dal documento di pre-produzione. Da confermare con la versione pubblicata.",
        "Texto provisional del documento de preproducción. Por confirmar con la versión publicada.",
    ),
    "stems": P("STEMS Recording Studio", "STEMS Recording Studio", "STEMS Recording Studio"),
    "video_t": P("Lyric video", "Lyric video", "Lyric video"),
    "buy": P("Original painting available for purchase", "Dipinto originale disponibile per l'acquisto", "Pintura original disponible para su compra"),
    "ph2": P("The Truth EP", "The Truth EP", "The Truth EP"),
    "ph3": P("The Way EP", "The Way EP", "The Way EP"),
    "ep_way_s": P("Tracks 1–4", "Brani 1–4", "Pistas 1–4"),
    "ep_truth_s": P("Tracks 5–8", "Brani 5–8", "Pistas 5–8"),
    "ep_life_s": P("Tracks 9–12", "Brani 9–12", "Pistas 9–12"),
    "fin_h": P("Jesus The Great I AM", "Jesus The Great I AM", "Jesus The Great I AM"),
    "fin_s": P("Track 13 · the finale", "Brano 13 · il finale", "Pista 13 · el final"),
    "about": P("About the song", "Sul brano", "Sobre la canción"),
    "streams": P("Listen on", "Ascolta su", "Escucha en"),
    "rel_h": P("Related projects", "Progetti correlati", "Proyectos relacionados"),
    "rel_t": P("The Trinity Trilogy", "La trilogia della Santissima Trinità", "La trilogía de la Santísima Trinidad"),
    "rel_s": P("Three songs on the love of God the Father, the Son and the Holy Spirit", "Tre canzoni sull'amore di Dio Padre, Figlio e Spirito Santo", "Tres canciones sobre el amor de Dios Padre, Hijo y Espíritu Santo"),
    "back": P("← Jesus The Great I AM", "← Jesus The Great I AM", "← Jesus The Great I AM"),
    "tri_h": P("Appendix · The Trinity Trilogy", "Appendice · La trilogia della Santissima Trinità", "Apéndice · La trilogía de la Santísima Trinidad"),
    "soon": P("Cover to be revealed", "Copertina da rivelare", "Portada por revelar"),
    "play": P("Play", "Ascolta", "Escuchar"),
    "close": P("Close player", "Chiudi il player", "Cerrar el reproductor"),
    "trk_n": P("Track", "Brano", "Pista"),
    "more": P("Read more", "Leggi tutto", "Leer más"),
    "less": P("Read less", "Riduci", "Leer menos"),
    "back": P("← IOSSA", "← IOSSA", "← IOSSA"),
}

ROLES = {
    "songwriters": P("Songwriters", "Autori", "Autores"),
    "lyrics": P("Words", "Parole", "Letra"),
    "music": P("Music (melody)", "Musica (melodia)", "Música (melodía)"),
    "arr": P("Arrangement", "Arrangiamento", "Arreglos"),
    "vocarr": P("Vocal arrangement", "Arrangiamento vocale", "Arreglo vocal"),
    "prod": P("Production", "Produzione", "Producción"),
    "exec": P("Executive production", "Produzione esecutiva", "Producción ejecutiva"),
    "vocprod": P("Vocal production", "Produzione vocale", "Producción vocal"),
    "prog": P("Beats, programming, sound design", "Basi, programmazione, sound design", "Bases, programación, diseño sonoro"),
    "lead": P("Lead vocals", "Voce solista", "Voz principal"),
    "bgv": P("Backing vocals and choir", "Cori", "Coros"),
    "drums": P("Drums", "Batteria", "Batería"),
    "bass": P("Bass", "Basso", "Bajo"),
    "gtr": P("Guitars", "Chitarre", "Guitarras"),
    "keys": P("Piano and keyboards", "Piano e tastiere", "Piano y teclados"),
    "rec": P("Recording", "Registrazione", "Grabación"),
    "vrec": P("Vocal engineering", "Ingegneria vocale", "Ingeniería vocal"),
    "mix": P("Mix", "Mix", "Mezcla"),
    "master": P("Mastering", "Mastering", "Masterización"),
    "studio": P("Studio", "Studio", "Estudio"),
    "daw": P("Software", "Software", "Software"),
    "art": P("Cover painting, illustration and layout", "Dipinto di copertina, illustrazione e grafica", "Pintura de portada, ilustración y diseño"),
    "len": P("Length", "Durata", "Duración"),
    "main": P("Artists", "Artisti", "Artistas"),
    "feat": P("Featured vocals", "Voce ospite", "Voz invitada"),
    "lang": P("Language of the lyrics", "Lingua del testo", "Idioma de la letra"),
}
DEAN, IOSSA, STEF = "Dean Mark Hilario Enoza", "Angelo Iossa", "Stefano Formato"


def credits(song, lyr, mus, drums, bass, keys, length):
    """righe di credito (ruolo, valore) dalla scheda crediti dell'album"""
    return [
        ("songwriters", song), ("lyrics", lyr), ("music", mus),
        ("arr", f"{IOSSA}, {STEF}"), ("vocarr", IOSSA),
        ("prod", f"{DEAN}, {IOSSA}, {STEF}"), ("exec", DEAN), ("vocprod", IOSSA),
        ("prog", f"{IOSSA}, {STEF}"),
        ("lead", IOSSA), ("bgv", IOSSA),
        ("drums", drums), ("bass", bass), ("gtr", STEF), ("keys", keys),
        ("rec", STEF), ("vrec", f"{IOSSA}, {STEF}"), ("mix", STEF), ("master", STEF),
        ("studio", "STUDIO"), ("daw", "Logic Pro, Pro Tools"),
        ("art", DEAN), ("len", length), ("lang", "LANG"),
    ]


TEAM = [
    (P("Concept, paintings, executive production", "Ideazione, dipinti, produzione esecutiva", "Concepto, pinturas, producción ejecutiva"),
     P("Dean Mark Hilario Enoza", "Dean Mark Hilario Enoza", "Dean Mark Hilario Enoza")),
    (P("Voice and co-writing", "Voce e coautore", "Voz y coautor"), P("Iossa", "Iossa", "Iossa")),
    (P("Production", "Produzione", "Producción"), P("Dean Mark Hilario Enoza, Iossa, Stefano Formato", "Dean Mark Hilario Enoza, Iossa, Stefano Formato", "Dean Mark Hilario Enoza, Iossa, Stefano Formato")),
    (P("Recording, mix, mastering, guitars", "Registrazione, mix, mastering, chitarre", "Grabación, mezcla, masterización, guitarras"),
     P('Stefano Formato · <a href="https://stemsrecording.com" target="_blank" rel="noopener">STEMS Recording Studio</a>, Naples · <a href="https://www.instagram.com/stems_recordingstudio" target="_blank" rel="noopener">Instagram</a>', 'Stefano Formato · <a href="https://stemsrecording.com" target="_blank" rel="noopener">STEMS Recording Studio</a>, Napoli · <a href="https://www.instagram.com/stems_recordingstudio" target="_blank" rel="noopener">Instagram</a>', 'Stefano Formato · <a href="https://stemsrecording.com" target="_blank" rel="noopener">STEMS Recording Studio</a>, Nápoles · <a href="https://www.instagram.com/stems_recordingstudio" target="_blank" rel="noopener">Instagram</a>')),
    (P("Piano and keyboards (some songs)", "Piano e tastiere (alcuni brani)", "Piano y teclados (algunas canciones)"), P("Roger Ryan", "Roger Ryan", "Roger Ryan")),
    (P("Drums", "Batteria", "Batería"), P("Simone Formato", "Simone Formato", "Simone Formato")),
    (P("Bass", "Basso", "Bajo"), P("Roberto Bozza", "Roberto Bozza", "Roberto Bozza")),
]

TRACKS = [
    dict(
        img="dean-table", n=9, name="Come to My Table",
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
        art=("Jesus the Bread of Life", P("acrylic on canvas", "acrilico su tela", "acrílico sobre lienzo")),
        lyr="table", draft=False,
        cred=credits(f"{DEAN}, Iossa", f"{DEAN}, Iossa", f"{DEAN}, Iossa", "Simone Formato", "Roberto Bozza", "Roger Ryan", "3:49"),
        prayer=P(
            "Jesus, the Bread of Life, thank You for inviting me to Your table and filling the deepest hunger of my soul. Thank You for nourishing me with Your presence and truth. You are enough: Your love, grace, and Word satisfy me fully. Teach me to seek You daily, finding fullness only in You. In Jesus’ name we pray, Amen.",
            "Gesù, Pane della Vita, grazie perché mi inviti alla tua tavola e sazi la fame più profonda della mia anima. Grazie perché mi nutri con la tua presenza e con la tua verità. Tu sei abbastanza: il tuo amore, la tua grazia e la tua Parola mi saziano pienamente. Insegnami a cercarti ogni giorno, trovando la pienezza solo in te. Nel nome di Gesù preghiamo. Amen.",
            "Jesús, Pan de Vida, gracias por invitarme a tu mesa y saciar el hambre más profunda de mi alma. Gracias por alimentarme con tu presencia y tu verdad. Tú eres suficiente: tu amor, tu gracia y tu Palabra me sacian por completo. Enséñame a buscarte cada día y a encontrar la plenitud solo en ti. En el nombre de Jesús oramos. Amén.",
        ),
    ),
    dict(
        img="dean-body", n=10, name="As My Body Breaks",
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
        lyr="body", draft=False,
        quote=("Your struggle might just become your song.", "ChristianDance.eu", "https://www.christiandance.eu/2026/02/as-my-body-breaks-by-iossa-faith-that.html"),
        cred=credits(f"{DEAN}, Jyel Tagbo, {IOSSA}", f"{DEAN}, Jyel Tagbo", f"{DEAN}, {IOSSA}", "Simone Formato", "Roberto Bozza", IOSSA, "3:30"),
        prayer=P(
            "Jesus, Resurrection and Life, I exalt You for conquering death and offering eternal hope. Thank You for turning my suffering into a song and reminding me that even as my body breaks, my spirit rises in You. Teach me to live with the hope of resurrection and to comfort others with that same promise. In Your holy name we pray, Amen.",
            "Gesù, Risurrezione e Vita, ti esalto perché hai vinto la morte e doni una speranza eterna. Grazie perché trasformi la mia sofferenza in un canto e mi ricordi che, anche mentre il mio corpo si spezza, il mio spirito risorge in te. Insegnami a vivere nella speranza della risurrezione e a consolare gli altri con la stessa promessa. Nel tuo santo nome preghiamo. Amen.",
            "Jesús, Resurrección y Vida, te exalto porque venciste la muerte y ofreces esperanza eterna. Gracias por convertir mi sufrimiento en canción y recordarme que, aun cuando mi cuerpo se quiebra, mi espíritu se levanta en ti. Enséñame a vivir con la esperanza de la resurrección y a consolar a otros con esa misma promesa. En tu santo nombre oramos. Amén.",
        ),
    ),
    dict(
        img="dean-healed", n=11, name="Do You Want to Be Healed?",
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
        lyr="healed", draft=False,
        cred=credits(IOSSA, IOSSA, IOSSA, None, None, "Roger Ryan", "5:32"),
        prayer=P(
            "Jesus, our Healer, I honor You for seeing my brokenness and meeting me with compassion. Thank You for restoring my soul and lifting me from pain. I invite You into every broken place: make me whole again, Lord. In You, I find my healing and my peace. In You, nothing is impossible. Teach me to trust and believe that I can be healed. In Jesus’ name we pray, Amen.",
            "Gesù, nostro Guaritore, ti onoro perché vedi la mia fragilità e mi incontri con compassione. Grazie perché restauri la mia anima e mi sollevi dal dolore. Ti invito in ogni luogo spezzato del mio cuore: rendimi di nuovo intero, Signore. In te trovo guarigione e pace. In te nulla è impossibile. Insegnami a fidarmi e a credere che posso essere guarito. Nel nome di Gesù preghiamo. Amen.",
            "Jesús, nuestro Sanador, te honro porque ves mi quebranto y me recibes con compasión. Gracias por restaurar mi alma y levantarme del dolor. Te invito a cada lugar roto de mi vida: hazme íntegro de nuevo, Señor. En ti encuentro sanación y paz. En ti nada es imposible. Enséñame a confiar y a creer que puedo ser sanado. En el nombre de Jesús oramos. Amén.",
        ),
    ),
    dict(
        img="dean-born", n=12, name="Born To You",
        press=("Jesus is not merely a symbol of peace—He is Peace itself", "Your Music Hub", "https://yourmusichub.substack.com/p/born-to-you-where-sound-and-canvas"),
        art=("Jesus the Prince of Peace", P("acrylic on canvas", "acrilico su tela", "acrílico sobre lienzo")),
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
        lyr="born", draft=False,
        cred=credits(IOSSA, IOSSA, IOSSA, None, None, "Roger Ryan", "4:45"),
        prayer=None,
    ),
]

# posizione nella griglia 3x4 (riga*3+colonna) -> (file, ritardo, partenza x, y, rotazione)
REL = {
    8: ("dean-table", 2.7, "45%", "-25%", "3deg"),
    9: ("dean-body", 1.9, "-30%", "45%", "-4deg"),
    10: ("dean-healed", 1.1, "0%", "55%", "2deg"),
    11: ("dean-born", 0.3, "30%", "45%", "-3deg"),
}


BOOKS = {  # EN: (IT, ES)
    "John": ("Gv", "Jn"), "1 John": ("1 Gv", "1 Jn"), "Psalm": ("Sal", "Sal"), "Isaiah": ("Is", "Is"), "Luke": ("Lc", "Lc"),
    "Exodus": ("Es", "Éx"), "Hebrews": ("Eb", "Heb"), "Matthew": ("Mt", "Mt"), "Mark": ("Mc", "Mc"), "Genesis": ("Gn", "Gn"),
    "Ephesians": ("Ef", "Ef"), "Revelation": ("Ap", "Ap"), "Hosea": ("Os", "Os"), "Jeremiah": ("Ger", "Jer"),
    "Lamentations": ("Lam", "Lm"), "Romans": ("Rm", "Ro"), "2 Corinthians": ("2 Cor", "2 Co"), "James": ("Gc", "Stg"), "Micah": ("Mic", "Mi"),
}


def scrP(en):
    refs = re.split(r", (?=(?:[1-3] )?[A-Z])", en)
    out = {"en": [], "it": [], "es": []}
    for r in refs:
        m = re.match(r"((?:[1-3] )?[A-Za-z]+) (.+)$", r)
        b, v = m.group(1), m.group(2)
        out["en"].append(f"{b} {v}")
        out["it"].append(f"{BOOKS[b][0]} {v.replace(':', ',')}")
        out["es"].append(f"{BOOKS[b][1]} {v.replace(':', ',')}")
    return P(*[" · ".join(out[k]) for k in ("en", "it", "es")])


SCR = {
    "My Lighthouse": "John 8:12, Psalm 27:1, Psalm 119:105, John 1:4-5",
    "Red": "John 1:29, John 10:9, Exodus 12:13, Hebrews 10:19-22",
    "Lost Then Found": "Luke 15:4-7, John 10:11-14, Psalm 23:1-3, Isaiah 53:6",
    "I Choose You": "John 15:1-5, Ephesians 5:25-27, Revelation 19:6-9, Hosea 2:19-20",
    "I See You": "Matthew 1:23, Psalm 139:1-12, Genesis 16:13, Isaiah 43:1-2",
    "Learning Love": "John 14:6, Matthew 11:28-30, Luke 24:27, 1 John 4:10-11",
    "Tomorrow Needs You": "Revelation 22:16, Lamentations 3:22-23, Psalm 34:18, Jeremiah 29:11",
    "Trust In Me": "Jeremiah 1:5-8, John 6:68, Psalm 1:1-3, Isaiah 55:10-11",
    "Come to My Table": "John 6:35, Psalm 34:8, Isaiah 55:1-3, Luke 22:19-20",
    "As My Body Breaks": "John 11:25-26, 2 Corinthians 4:16-18, Romans 8:11, Psalm 73:26",
    "Do You Want to Be Healed?": "John 5:1-9, Psalm 147:3, Mark 10:46-52, James 5:13-16",
    "Born To You": "Isaiah 9:6, Luke 2:10-14, John 1:14, Micah 5:2",
}

for _t in TRACKS:
    _t["scr"] = scrP(SCR[_t["name"]])

IC = {
    "youtube": '<path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1c.4-1.6.5-3.2.5-4.8s-.1-3.200-.5-4.800ZM9.800 15V9l5.200 3Z"/>',
    "spotify": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm4.600 14.400a.6.6 0 0 1-.8.200c-2.200-1.300-4.900-1.600-8.100-.9a.6.6 0 1 1-.3-1.200c3.500-.8 6.500-.5 8.900 1a.6.6 0 0 1 .3.900Zm1.200-2.700a.7.700 0 0 1-1 .2c-2.500-1.500-6.200-2-9.100-1.100a.7.700 0 1 1-.4-1.300c3.300-1 7.400-.5 10.300 1.200a.7.700 0 0 1 .2 1Zm.1-2.800C15 9.200 10.200 9 7.400 9.900a.8.800 0 1 1-.5-1.500c3.200-1 8.500-.8 11.800 1.100a.8.800 0 0 1-.8 1.400Z"/>',
    "apple": '<path d="M9 18V6l10-2v12"/><circle cx="6.500" cy="18" r="2.500"/><circle cx="16.500" cy="16" r="2.500"/>',
    "amazon": '<path d="M6 9.500c0-2.200 1.700-3.500 4-3.500s4 1.300 4 3.500V15m0-4.500c-3.500 0-8 .2-8 3 0 3.200 6 3.200 8 .5" fill="none" stroke="currentColor" stroke-width="1.800"/><path d="M4 18c4 3 10 3 15 0m-2.500-1 2.500 0-.500 2.500" fill="none" stroke="currentColor" stroke-width="1.600" stroke-linecap="round"/>',
}
LINKS = {  # link generali (artista); sostituire con i link del singolo brano quando disponibili
    "youtube": "https://www.youtube.com/@iossa",
    "apple": "https://music.apple.com/us/artist/iossa/517491723",
    "spotify": "https://open.spotify.com/artist/2AczWWagD4DfWLfJVASu5r",
    "amazon": "https://music.amazon.co.uk/artists/B09TVMV26Z/dean-mark-hilario-enoza",
}
LABEL = {"youtube": "YouTube", "apple": "Apple Music", "spotify": "Spotify", "amazon": "Amazon Music"}
TRACK_LINKS = {"Come to My Table": {"youtube": "https://youtu.be/jHV7t9E2OM0"}}  # es. {"Born To You": {"youtube": "https://youtu.be/..."}}


def streams(name, out):
    h = ""
    for k in ("youtube", "apple", "spotify", "amazon"):
        svg = f'<svg viewBox="0 0 24 24" width="20" height="20" fill="{"currentColor" if k in ("youtube","spotify") else "none"}" stroke="{"none" if k in ("youtube","spotify") else "currentColor"}" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>'
        if out:
            u = TRACK_LINKS.get(name, {}).get(k, LINKS[k])
            h += f'<a href="{u}" target="_blank" rel="noopener" aria-label="{LABEL[k]}" title="{LABEL[k]}">{svg}</a>'
        else:
            h += f'<span aria-disabled="true" aria-label="{LABEL[k]}" title="{LABEL[k]}">{svg}</span>'
    return f'<div class="st{"" if out else " off"}"><span class="stl">{tr(T["streams"])}</span>{h}</div>'


BYIMG = {t["img"]: t for t in TRACKS}


def buy_link(title):
    import urllib.parse as _u
    subj = _u.quote(f"Painting inquiry: {title}", safe="")
    body = _u.quote(f'I would like to inquire about the painting "{title}". Is it still available?', safe="")
    href = f"mailto:deanmarkenoza@gmail.com?cc=info.iossa@gmail.com&subject={subj}&body={body}"
    return f'<a class="buy" href="{_h.escape(href)}">{tr(T["buy"])}</a>'


def cap_html(t):
    h = f"<b>{_h.escape(t['name'])}</b>"
    if t.get("art"):
        h += f"<i>{_h.escape(t['art'][0])}</i><span>{tr(t['art'][1])}</span>"
    return h + buy_link(t["art"][0] if t.get("art") else t["name"])


def zoom_attrs(t):
    return (
        f' data-full="{BASE}/img/{t["img"]}-full.jpg" data-cap="{_h.escape(cap_html(t), quote=True)}"'
        f' role="button" tabindex="0" alt="{_h.escape(t["name"], quote=True)}"'
    )


def mosaic():
    h = f'<div class="mos" role="group" aria-labelledby="mosl"><span id="mosl" class="sr">{tr(T["mos_label"])}</span>'
    for i in range(12):
        r, c = divmod(i, 3)
        x = REL.get(i)
        img = (
            f'<img src="{BASE}/img/{x[0]}.jpg"{zoom_attrs(BYIMG[x[0]])} style="--d:{x[1]}s;--fx:{x[2]};--fy:{x[3]};--rot:{x[4]}">' if x else ""
        )
        h += f'<i class="t" style="background-position:{c * 50}% {r * 100 / 3:.3f}%">{img}</i>'
    return h + "</div>"


def credit_rows(t):
    rows = ""
    for k, v in t["cred"]:
        if v is None:
            continue
        if v == "STUDIO":
            val = f'<a href="{STEMS}" target="_blank" rel="noopener">Stems Recording Studio, Napoli</a>'
        elif v == "LANG":
            val = tr(P("English", "Inglese", "Inglés"))
        else:
            val = _h.escape(v)
        rows += f"<div><dt>{tr(ROLES[k])}</dt><dd>{val}</dd></div>"
    return rows


def lyrics_block(n):
    c = CONTENT[str(n)]
    en = _h.escape(c["lyrics"])
    sub = P("Original text (English)", "Testo originale (inglese)", "Texto original (inglés)")
    lab = {"it": "Traduzione italiana", "es": "Traducción al español"}
    inner = f'<div class="l" lang="en"><pre class="lyr" lang="en">{en}</pre></div>'
    for lg in ("it", "es"):
        inner += (f'<div class="l" lang="{lg}"><p class="lsub">{lab[lg]}</p><pre class="lyr" lang="{lg}">{_h.escape(c["lyrics_" + lg])}</pre>'
                  f'<p class="lsub">{sub[lg]}</p><pre class="lyr" lang="en">{en}</pre></div>')
    return f'<details class="dt"><summary>{tr(T["lyrics"])}</summary><div class="lc">{inner}</div></details>'


def track(t):
    rows = [("lbl_title", t["title"]), ("lbl_scene", t["scene"]), ("lbl_part", t["part"])]
    if t["stage"]:
        rows.append(("lbl_stage", t["stage"]))
    rows.append(("lbl_scr", t["scr"]))
    dl = "".join(f"<div><dt>{tr(T[k])}</dt><dd>{tr(v)}</dd></div>" for k, v in rows)
    lyrics = lyrics_block(t["n"])
    pr = (
        f'<details class="dt"><summary>{tr(T["prayer"])}</summary><p class="pray">{tr(t["prayer"])}</p></details>'
        if t.get("prayer") else ""
    )
    cr = f'<details class="dt"><summary>{tr(T["credits"])}</summary><dl class="cr">{credit_rows(t)}</dl></details>'
    d = CONTENT.get(str(t["n"]), {}).get("dev")
    about = ""
    if d:
        li = "".join(f"<li>{tr(b)}</li>" for b in d["bullets"])
        about = (f'<details class="dt"><summary>{tr(T["about"])}</summary><p class="pray">{tr(d["story"])}</p>'
                 f'<ul class="med">{li}</ul></details>')
    pq = ""
    if t.get("press"):
        q, src, u = t["press"]
        pq = f'<blockquote class="pq" lang="en"><p>“{_h.escape(q)}”</p><a href="{u}" target="_blank" rel="noopener">{_h.escape(src)} ↗</a></blockquote>'
    cap = ""
    if t.get("art"):
        cap = f'<figcaption><b>{_h.escape(t["art"][0])}</b><span>{tr(t["art"][1])}</span>{buy_link(t["art"][0])}</figcaption>'
    q = ""
    if t.get("quote"):
        q = f'<blockquote class="pq" lang="en"><p>“{_h.escape(t["quote"][0])}”</p><cite><a href="{t["quote"][2]}" target="_blank" rel="noopener">{_h.escape(t["quote"][1])} ↗</a></cite></blockquote>'
    return (
        f'<article class="trk"><figure class="fig"><img class="th" src="{BASE}/img/{t["img"]}.jpg"{zoom_attrs(t)} loading="lazy" width="800" height="600">{cap}</figure>'
        f'<div class="tb"><p class="meta">{tr(t["meta"])}</p><h3>{t["name"]}</h3><p class="tx">{tr(t["text"])}</p>{pq}<dl>{dl}</dl>{q}'
        f'<div class="dts">{about}{lyrics}{pr}{cr}</div>{play_btn(t["n"], t["name"], True)}{streams(t["name"], True)}</div></article>'
    )


def lcredits(song, lyr, mus, drums, bass, keys, length, prog=None, feat=None):
    prog = prog or f"{IOSSA}, {STEF}"
    rows = [("songwriters", song), ("lyrics", lyr), ("music", mus)]
    rows += [("arr", f"{IOSSA}, {STEF}"), ("vocarr", IOSSA),
             ("prod", f"{DEAN}, {IOSSA}, {STEF}"), ("exec", DEAN), ("vocprod", IOSSA), ("prog", prog),
             ("lead", IOSSA)]
    if feat:
        rows.append(("feat", feat))
    rows += [("bgv", IOSSA), ("drums", drums), ("bass", bass), ("gtr", STEF), ("keys", keys),
             ("rec", STEF), ("vrec", f"{IOSSA}, {STEF}"), ("mix", STEF), ("master", STEF),
             ("studio", "STUDIO"), ("daw", "Logic Pro, Pro Tools"), ("len", length), ("lang", "LANG")]
    return rows


SIM, ROB, ROG = "Simone Formato", "Roberto Bozza", "Roger Ryan"
D = DEAN
LOCKED = [
    dict(n=1, ph=3, name="My Lighthouse", idx=0,
         jesus=P("The Light of the World", "La Luce del mondo", "La Luz del mundo"),
         part=P("Upper head, right side", "Parte alta del capo, lato destro", "Parte alta de la cabeza, lado derecho"),
         cred=lcredits(f"{D}, Joel Teo, {IOSSA}", f"{D}, Joel Teo, {IOSSA}", f"{D}, {IOSSA}", SIM, ROB, IOSSA, "5:19")),
    dict(n=2, ph=3, name="Red", idx=1,
         jesus=P("The Lamb of God and the Door", "L'Agnello di Dio e la Porta", "El Cordero de Dios y la Puerta"),
         part=P("Upper head, centre", "Parte alta del capo, al centro", "Parte alta de la cabeza, al centro"),
         cred=lcredits(f"{D}, Gabriel Im, John DeCruz, Max Jordan Tan, {IOSSA}", f"{D}, Gabriel Im, John DeCruz, Max Jordan Tan, {IOSSA}", D, SIM, ROB, IOSSA, "3:31",
                       prog=f"{SIM}, {IOSSA}, {STEF}")),
    dict(n=3, ph=3, name="Lost Then Found", idx=2,
         jesus=P("The Good Shepherd", "Il Buon Pastore", "El Buen Pastor"),
         part=P("Upper head, left side", "Parte alta del capo, lato sinistro", "Parte alta de la cabeza, lado izquierdo"),
         cred=lcredits(f"{D}, Gabriel Im, John DeCruz, {IOSSA}", f"{D}, Gabriel Im, John DeCruz, {IOSSA}", f"{D}, Gabriel Im, John DeCruz, {IOSSA}", SIM, ROB, IOSSA, "4:20")),
    dict(n=4, ph=3, name="I Choose You", idx=3,
         jesus=P("The Bridegroom and the True Vine", "Lo Sposo e la Vera Vite", "El Esposo y la Vid verdadera"),
         part=P("Upper right ear and upper cheek", "Orecchio destro in alto e guancia alta", "Oreja derecha superior y mejilla superior"),
         cred=[("main", f"{IOSSA}, Kim Iglesia, {D}")] + lcredits(f"{D}, Joelle Foong, Shardei Bueno, Ashley Ler…", f"{D}, Joelle Foong, Shardei Bueno, Ashley Ler…", D, SIM, ROB, IOSSA, "4:29", feat="Kim Iglesia")),
    dict(n=5, ph=2, name="I See You", idx=4,
         jesus=P("Emmanuel", "Emmanuele", "Emanuel"),
         part=P("The eyes", "Gli occhi", "Los ojos"),
         cred=lcredits(f"{D}, {IOSSA}", f"{D}, {IOSSA}", f"{D}, {IOSSA}", SIM, ROB, IOSSA, "3:32")),
    dict(n=6, ph=2, name="Learning Love", idx=5,
         jesus=P("The Teacher, the Way, the Truth and the Life", "Il Maestro, la Via, la Verità e la Vita", "El Maestro, el Camino, la Verdad y la Vida"),
         part=P("Upper left ear and cheek", "Orecchio sinistro in alto e guancia", "Oreja izquierda superior y mejilla"),
         cred=lcredits(f"{IOSSA}, {D}", f"{IOSSA}, {D}", IOSSA, SIM, ROB, IOSSA, "5:25")),
    dict(n=7, ph=2, name="Tomorrow Needs You", idx=6,
         jesus=P("The Morning Star", "La Stella del Mattino", "La Estrella de la Mañana"),
         part=P("Lower right cheek and lower left ear", "Guancia destra in basso e orecchio sinistro in basso", "Mejilla derecha inferior y oreja izquierda inferior"),
         cred=lcredits(f"{D}, Ashley Seah, {IOSSA}, Believer Baeha", f"{D}, Ashley Seah, {IOSSA}", f"{D}, Ashley Seah, {IOSSA}, Believer Baeha", SIM, ROB, IOSSA, "3:16",
                       prog=f"{SIM}, {IOSSA}, {STEF}")),
    dict(n=8, ph=2, name="Trust In Me", idx=7,
         jesus=P("The Word of Life", "La Parola di Vita", "La Palabra de Vida"),
         part=P("Nose and mouth", "Naso e bocca", "Nariz y boca"),
         cred=lcredits(IOSSA, IOSSA, IOSSA, None, None, ROG, "5:55")),
]


LOCKED.append(dict(n=13, ph=4, name="Jesus The Great I AM", idx=None,
    jesus=P("The Beginning and the End, King of Kings", "Il Principio e la Fine, Re dei re", "El Principio y el Fin, Rey de reyes"),
    part=P("The full portrait", "Il ritratto completo", "El retrato completo"),
    cred=lcredits(f"{D}, Cathelen Reyes", f"{D}, Cathelen Reyes", D, SIM, ROB, IOSSA, "3:49")))
SCR["Jesus The Great I AM"] = "Exodus 3:14, John 8:58, Revelation 1:8, Philippians 2:9-11"
BOOKS["Philippians"] = ("Fil", "Flp")


def locked_card(t):
    r, c = divmod(t["idx"], 3) if t["idx"] is not None else (0, 0)
    dl = (f'<div><dt>{tr(T["lbl_title"])}</dt><dd>{tr(t["jesus"])}</dd></div>'
          f'<div><dt>{tr(T["lbl_part"])}</dt><dd>{tr(t["part"])}</dd></div>'
          f'<div><dt>{tr(T["lbl_scr"])}</dt><dd>{tr(scrP(SCR[t["name"]]))}</dd></div>')
    cr = f'<details class="dt"><summary>{tr(T["credits"])}</summary><dl class="cr">{credit_rows(t)}</dl></details>'
    c_ = CONTENT.get(str(t["n"]), {})
    ex = ""
    if c_.get("dev"):
        li = "".join(f"<li>{tr(b)}</li>" for b in c_["dev"]["bullets"])
        ex += (f'<details class="dt"><summary>{tr(T["about"])}</summary><p class="pray">{tr(c_["dev"]["story"])}</p>'
               f'<ul class="med">{li}</ul></details>')
    if c_.get("lyrics"):
        ex += lyrics_block(t["n"])
    if c_.get("prayer"):
        ex += f'<details class="dt"><summary>{tr(T["prayer"])}</summary><p class="pray">{tr(c_["prayer"])}</p></details>'
    cr = ex + cr
    return (
        f'<article class="trk lock"><figure class="fig"><div class="bl{' all' if t["idx"] is None else ''}" style="background-position:{c * 50}% {r * 100 / 3:.3f}%" aria-hidden="true"></div>'
        f'<span class="lk">{tr(T["soon"])}</span></figure>'
        f'<div class="tb"><p class="meta">{tr(T["trk_n"])} {t["n"]}</p><h3>{t["name"]}</h3><dl>{dl}</dl>'
        f'<div class="dts">{cr}</div>{streams(t["name"], False)}</div></article>'
    )


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def play_btn(n, name, out=False):
    f = f"audio/{slug(name)}.mp3"
    if out and (ROOT / "JesusTheGreatIAM" / f).exists():
        return (f'<button class="pl" type="button" data-src="{BASE}/{f}" data-name="{_h.escape(name, quote=True)}">'
                f'<span aria-hidden="true">▶</span> {tr(T["play"])}</button>')
    return ""


TLYR = json.load(open(ROOT / "trilogy_lyrics.json", encoding="utf-8"))


def _refs(en, it, es):
    return P(en, it, es)


TRI = [
    dict(
        img="masterpiece", role=P("God the Father", "Dio Padre", "Dios Padre"),
        en="The Masterpiece", it="Il Capolavoro", es="La Obra Maestra",
        yt={"en": "Ug1LzNJ-Hh4", "it": "T7SRlnuLHiA", "es": "D9TYB6_ky7o"},
        about=P(
            "A prayer written as a father who embraces God's plan, even in the parts he does not fully understand. The song comes from the testimony of a couple with two children on the autism spectrum: in their encounter with Christ, even the inscrutable cosmos of these children is revealed to their parents' hearts as part of God's marvelous design.",
            "Una preghiera scritta come quella di un padre che abbraccia il piano di Dio, perfino nelle parti che non comprende del tutto. Il brano nasce dalla testimonianza di una coppia di genitori con due figli nello spettro autistico: nell'incontro con Cristo Gesù, perfino il cosmo imperscrutabile dei due bambini viene rivelato al cuore di un genitore come parte del meraviglioso disegno di Dio.",
            "Una oración escrita como la de un padre que acepta plenamente el plan de Dios, incluso en las partes que no comprende del todo. La canción nace del testimonio de una pareja de padres con dos hijos dentro del espectro autista: en el encuentro con Cristo Jesús, incluso el cosmos inescrutable de estos niños se revela al corazón de sus padres como parte del maravilloso diseño de Dios.",
        ),
        scr=P("Jeremiah 29:11 · Psalm 139:14 · Ephesians 2:10 · Matthew 19:14; 18:3; 11:25 · Luke 10:21",
              "Geremia 29,11 · Salmo 139,14 · Efesini 2,10 · Matteo 19,14; 18,3; 11,25 · Luca 10,21",
              "Jeremías 29,11 · Salmo 139,14 · Efesios 2,10 · Mateo 19,14; 18,3; 11,25 · Lucas 10,21"),
        cred=[
            (P("Composed and written by", "Composta e scritta da", "Compuesta y escrita por"), "Dean Mark Hilario Enoza"),
            (P("Performed by", "Adattata in italiano e interpretata da", "Adaptada al español e interpretada por"), "Iossa"),
            (P("Arranged by", "Arrangiata da", "Arreglada por"), "Spinal Chords"),
            (P("Produced by", "Prodotta da", "Producida por"), "Dean Mark Hilario Enoza, Iossa"),
            (P("Bass", "Basso", "Bajo"), "Livio Cenni"),
            (P("Guitars, mix and master", "Chitarre, mix e master", "Guitarras, mezcla y masterización"), "Stefano Formato"),
            (P("Artwork", "Artwork", "Arte"), "Dean Mark Hilario Enoza"),
            (P("Lyric video", "Lyric video", "Lyric video"), "Iossa"),
        ],
    ),
    dict(
        img="already-loved", role=P("God the Son", "Dio Figlio", "Dios Hijo"),
        en="Already Loved", it="Già Amato", es="Ya Amado",
        yt={"en": "4uXOTtA7qr8", "it": "uJ39-n6XINY", "es": "ipsVZq7Hwr8"},
        sold=True,
        art=("Thank You for Saving Me", P("2022, 80×80 cm, acrylic on canvas", "2022, 80×80 cm, acrilico su tela", "2022, 80×80 cm, acrílico sobre lienzo")),
        about=P(
            "A reminder of God's unconditional love, grounded in grace and not in human effort: we are saved and cherished by faith, because Jesus' sacrifice on the cross has already made us whole. The song invites believers to rest in God's completed work and to find freedom in knowing they are already fully loved. Dean wrote it during his first semester in Awaken Generation's Worship Songwriting class in Singapore, and it was a top 10 finalist at the 2024 Worship Collective Songwriting Competition. The lyric video shows his painting as a timelapse.",
            "Un promemoria dell'amore incondizionato di Dio, fondato sulla grazia e non sullo sforzo umano: siamo salvati e amati per fede, perché il sacrificio di Gesù sulla croce ci ha già resi completi. Il brano invita a riposare nell'opera già compiuta di Dio e a trovare libertà nella certezza di essere già pienamente amati. Dean l'ha scritto durante il primo semestre del corso di Worship Songwriting di Awaken Generation a Singapore, ed è stato tra i 10 finalisti del Worship Collective Songwriting Competition 2024. Il lyric video mostra il suo dipinto in timelapse.",
            "Un recordatorio del amor incondicional de Dios, basado en la gracia y no en el esfuerzo humano: somos salvados y amados por la fe, porque el sacrificio de Jesús en la cruz ya nos ha hecho completos. La canción invita a descansar en la obra terminada de Dios y a encontrar libertad en saber que ya somos plenamente amados. Dean la escribió durante su primer semestre en la clase de Worship Songwriting de Awaken Generation en Singapur, y fue finalista del Top 10 en el Worship Collective Songwriting Competition 2024. El lyric video muestra su pintura en timelapse.",
        ),
        scr=P("Ephesians 2:8-9", "Efesini 2,8-9", "Efesios 2,8-9"),
        cred=[
            (P("Composed and written by", "Composta e scritta da", "Compuesta y escrita por"), "Dean Mark Hilario Enoza"),
            (P("Performed and adapted in Spanish and Italian by", "Interpretata e adattata in italiano da", "Interpretada y adaptada al español por"), "Iossa"),
            (P("Produced by", "Prodotta da", "Producida por"), "Dean Mark Hilario Enoza, Iossa"),
            (P("Arranged by", "Arrangiata da", "Arreglada por"), "Shardei Bueno"),
            (P("Guitars, mix and master", "Chitarre, mix e master", "Guitarras, mezcla y masterización"), "Stefano Formato"),
            (P("Artwork", "Artwork", "Arte"), "Dean Mark Hilario Enoza"),
            (P("Lyric video", "Lyric video", "Lyric video"), "Iossa"),
        ],
    ),
    dict(
        img="outpour", role=P("God the Holy Spirit", "Dio Spirito Santo", "Dios Espíritu Santo"),
        en="Outpour", it="Il Tuo Amor", es="Tu Amor",
        yt={"en": "a9sK_rrEqb0", "it": "sMQuUnNk9i4", "es": "U7ib6w5NGm4"},
        art=("The Waterfall of Grace", P("acrylic on cardboard", "acrilico su cartone", "acrílico sobre cartón")),
        about=P(
            "A Spirit-led cry for revival that floods every dry and broken place in our lives: a love poured out without measure. From the Crucifixion flows the purest form of God's love, a flood of grace between the Father and the Son, which is the Holy Spirit, poured out freely on all humanity because of Jesus' \"yes\" on the cross. A \"yes\" that turns slaves into children, free, risen, truly alive. Come, Holy Spirit, let Your Love outpour. Amen.",
            "Un grido guidato dallo Spirito, un'invocazione di risveglio che inonda ogni luogo arido e spezzato della nostra vita: un amore riversato senza misura. Dalla Crocifissione sgorga l'amore di Dio nella forma più pura, un diluvio di grazia tra Padre e Figlio, che è lo Spirito Santo, riversato gratuitamente sull'umanità intera per il «sì» di Gesù sulla croce. Un «sì» che, da schiavi, ci rende figli: liberi, risorti, pienamente vivi. Vieni, Spirito Santo, col Tuo Amor. Amen.",
            "Un clamor guiado por el Espíritu, una súplica de avivamiento que inunda cada lugar seco y roto de nuestra vida: un amor derramado sin medida. De la Crucifixión brota el amor de Dios en su forma más pura, un diluvio de gracia entre el Padre y el Hijo, que es el Espíritu Santo, derramado gratuitamente sobre toda la humanidad por el «sí» de Jesús en la cruz. Un «sí» que nos hace pasar de esclavos a hijos: libres, resucitados, plenamente vivos. Ven, Espíritu Santo, con Tu Amor. Amén.",
        ),
        scr=P("Isaiah 44:3", "Isaia 44,3", "Isaías 44,3"),
        cred=[
            (P("Composed and written by", "Composta e scritta da", "Compuesta y escrita por"), "Dean Mark Hilario Enoza, Iossa"),
            (P("Performed and adapted in Spanish and Italian by", "Interpretata e adattata in spagnolo e italiano da", "Interpretada y adaptada al español y al italiano por"), "Iossa"),
            (P("Produced by", "Prodotta da", "Producida por"), "Dean Mark Hilario Enoza, Iossa"),
            (P("Drums", "Batteria", "Batería"), "Simone Formato"),
            (P("Guitars, mix and master", "Chitarre, mix e master", "Guitarras, mezcla y masterización"), "Stefano Formato"),
            (P("Artwork", "Artwork", "Arte"), "Dean Mark Hilario Enoza"),
            (P("Lyric video", "Lyric video", "Lyric video"), "Iossa"),
        ],
    ),
]
TRI_LINKS = {
    "youtube": "https://www.youtube.com/@iossa",
    "apple": "https://music.apple.com/us/artist/dean-mark-hilario-enoza/1724205362",
    "spotify": "https://open.spotify.com/artist/1K9VuzbpQq3zxws6pjEp6V",
    "amazon": "https://music.amazon.co.uk/artists/B09TVMV26Z/dean-mark-hilario-enoza",
}
TRI_T = {
    "intro": P(
        "Before <i>Jesus The Great I AM</i>, Dean and Iossa released a trilogy of three songs on the love of God: the Father, the Son and the Holy Spirit. Each song comes with a painting by Dean, is published in English, Italian and Spanish for a wider evangelisation, and is performed by Iossa.",
        "Prima di <i>Jesus The Great I AM</i>, Dean e Iossa hanno pubblicato una trilogia di tre canzoni sull'amore di Dio: il Padre, il Figlio e lo Spirito Santo. Ogni canzone è accompagnata da un dipinto di Dean, esce in inglese, italiano e spagnolo per un'evangelizzazione più ampia ed è interpretata da Iossa.",
        "Antes de <i>Jesus The Great I AM</i>, Dean e Iossa publicaron una trilogía de tres canciones sobre el amor de Dios: el Padre, el Hijo y el Espíritu Santo. Cada canción va acompañada de una pintura de Dean, sale en inglés, italiano y español para una evangelización más amplia y la interpreta Iossa.",
    ),
    "ep": P("Released in 2025 as the EP <i>Outpour</i>", "Uscito nel 2025 come EP <i>Outpour</i>", "Publicado en 2025 como EP <i>Outpour</i>"),
    "titles": P("Titles", "Titoli", "Títulos"),
    "video": P("Lyric video", "Lyric video", "Lyric video"),
    "credits": P("Full credits", "Crediti completi", "Créditos completos"),
    "pk": P("The painting", "Il dipinto", "La pintura"),
    "sold": P("Sold", "Venduto", "Vendido"),
    "play": P("Play lyric video", "Guarda il lyric video", "Ver el lyric video"),
    "back": P("← Jesus The Great I AM", "← Jesus The Great I AM", "← Jesus The Great I AM"),
}

TRI_H = 785


def _yv(vid, title, label=""):
    t = _h.escape(title, quote=True)
    return (f'<button class="yv" type="button" data-id="{vid}" aria-label="{t}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" width="480" height="360" alt="" loading="lazy">'
            f'<span class="yp" aria-hidden="true">▶</span><span class="yl">{_h.escape(label)}</span></button>')


def trilogy():
    cards = ""
    for t in TRI:
        vids = "".join(
            f'<span class="l" lang="{lg}">{_yv(t["yt"][lg], t[lg] + " · " + TRI_T["video"][lg], TRI_T["video"][lg] + " · " + lg.upper())}</span>' for lg in LANGS
        )
        art = ""
        if t.get("art"):
            med = P(*[t["art"][1][lg].replace(", ", " · ") for lg in LANGS])
            sold = f'<span class="sold">{tr(TRI_T["sold"])}</span>' if t.get("sold") else ""
            art = f'<div class="pnt"><p class="pk">{tr(TRI_T["pk"])}</p><p class="pn">{_h.escape(t["art"][0])}</p><p class="pm">{tr(med)}</p>{sold}</div>'
        cr = "".join(f"<div><dt>{tr(k)}</dt><dd>{_h.escape(v)}</dd></div>" for k, v in t["cred"])
        ttl = P(t["en"], t["it"], t["es"])
        ly = TLYR.get(t["img"], {})
        lyb = ""
        if ly:
            sub = P("Original text (English)", "Testo originale (inglese)", "Texto original (inglés)")
            inner = ""
            for lg in LANGS:
                if lg in ly:
                    inner += f'<div class="l" lang="{lg}"><pre class="lyr" lang="{lg}">{_h.escape(ly[lg])}</pre></div>'
                else:
                    inner += f'<div class="l" lang="{lg}"><p class="lsub">{sub[lg]}</p><pre class="lyr" lang="en">{_h.escape(ly["en"])}</pre></div>'
            lyb = f'<details class="dt"><summary>{tr(T["lyrics"])}</summary><div class="lc">{inner}</div></details>'
        cards += (
            f'<article class="trk tri"><div class="fig"><img class="th" src="img/{t["img"]}.webp" width="1100" height="1100" alt="{_h.escape(t["art"][0]) if t.get("art") else ""}" loading="lazy"></div>'
            f'<div class="tb"><p class="meta">{tr(t["role"])}</p><h3>{tr(ttl)}</h3>'
            f'<p class="tx tri-tx">{tr(t["about"])}</p><p class="meta2">{tr(t["scr"])}</p>{art}'
            f'<div class="vidl">{vids}</div>{lyb}'
            f'<details class="dt"><summary>{tr(TRI_T["credits"])}</summary><dl class="cr">{cr}</dl></details></div></article>'
        )
    st = '<div class="st"><span class="stl">' + tr(T["streams"]) + "</span>"
    for k in ("youtube", "apple", "spotify", "amazon"):
        svg = f'<svg viewBox="0 0 24 24" width="20" height="20" fill="{"currentColor" if k in ("youtube","spotify") else "none"}" stroke="{"none" if k in ("youtube","spotify") else "currentColor"}" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>'
        st += f'<a href="{TRI_LINKS[k]}" target="_blank" rel="noopener" aria-label="{LABEL[k]}" title="{LABEL[k]}">{svg}</a>'
    st += "</div>"
    return (
        f'<section class="sec tri-intro"><div class="txt"><p>{tr(TRI_T["intro"])}</p></div>'
        f'<div class="trks">{cards}</div>{st}</section>'
    )


CSS = """
@font-face{font-family:"Helios Antique";font-weight:300;font-style:normal;font-display:swap;src:url(/assets/fonts/HeliosAntique-light.woff2) format("woff2")}
@font-face{font-family:"Helios Antique";font-weight:400;font-style:normal;font-display:swap;src:url(/assets/fonts/HeliosAntique-regular.woff2) format("woff2")}
@font-face{font-family:"Helios Antique";font-weight:900;font-style:normal;font-display:swap;src:url(/assets/fonts/HeliosAntique-heavy.woff2) format("woff2")}
@font-face{font-family:"Helios Antique";font-weight:600;font-style:normal;font-display:swap;src:url(/assets/fonts/HeliosAntique-semibold.woff2) format("woff2")}
@font-face{font-family:"Helios Antique";font-weight:800;font-style:normal;font-display:swap;src:url(/assets/fonts/HeliosAntique-semibold.woff2) format("woff2")}
@font-face{font-family:"Helios Antique";font-weight:650;font-style:normal;font-display:swap;src:url(/assets/fonts/HeliosAntique-bold.woff2) format("woff2")}
:root{--bg:#0c1222;--fg:#f3ead8;--muted:#a8aec4;--accent:#e2b66b;--line:#e2b66b33;--card:#131b30;
  --f-disp:"Helios Antique","Helvetica Neue",Arial,sans-serif;--f-head:"Helios Antique","Helvetica Neue",Arial,sans-serif;--f-body:"Newsreader",Georgia,"Times New Roman",serif;
  --gut:max(16px,env(safe-area-inset-left,0px));--gutr:max(16px,env(safe-area-inset-right,0px));color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:400 1.0625rem/1.6 var(--f-body);overflow-x:hidden}
a{color:inherit}img{max-width:100%;display:block}[hidden]{display:none!important}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
html[lang="en"] .l:not([lang="en"]),html[lang="it"] .l:not([lang="it"]),html[lang="es"] .l:not([lang="es"]){display:none!important}
.wrap{max-width:1180px;margin:0 auto;padding-left:var(--gut);padding-right:var(--gutr)}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:20;background:linear-gradient(#0c1222e6,#0000);backdrop-filter:blur(6px)}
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
.hero::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(160deg,#1a2442,#0c1222 70%)}
.hero::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(to top,#0c1222 2%,#0000 60%)}
.hero .wrap{padding-top:34px;padding-bottom:34px}
.hero-row{display:flex;flex-direction:column;gap:22px}
.mosbox{order:-1;width:min(78vw,360px);margin-inline:auto}
.mosbox .mcap{justify-content:center}
.hero .ln{font-size:1.1rem;color:#e6dcc7;margin:10px 0 0;max-width:40rem}
.mcap{display:flex;align-items:center;gap:12px;margin-top:12px;font:700 .72rem/1 var(--f-head);letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.rep{font:800 .7rem/1 var(--f-head);letter-spacing:.1em;text-transform:uppercase;color:var(--fg);background:#0008;border:1px solid #e2b66b55;border-radius:99px;padding:9px 12px;cursor:pointer}
.rep:hover{border-color:var(--accent)}
@media (min-width:860px){
  .hero .wrap{padding-top:70px;padding-bottom:44px}
  .hero-row{flex-direction:row;align-items:flex-end;justify-content:space-between;gap:48px}
  .mosbox{order:0;width:min(38vw,420px);flex:0 0 auto;margin-inline:0}
  .mosbox .mcap{justify-content:flex-start}
  .hero-tx{max-width:34rem}
}
.mos{position:relative;aspect-ratio:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(4,1fr);background:#0f1628;box-shadow:0 14px 40px #000a}
.mos .t{position:relative;display:block;background:url(/JesusTheGreatIAM/img/dean-ghost.jpg) 0 0/300% 400% #131b30;box-shadow:inset 0 0 0 1px #0009}
.mos .t img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:1;opacity:0;transform:translate(var(--fx),var(--fy)) rotate(var(--rot)) scale(1.18);box-shadow:0 8px 22px #000b;transition:opacity .45s ease var(--d),transform .8s cubic-bezier(.2,.85,.25,1) var(--d)}
.mos.on .t img,html:not(.js) .mos .t img{opacity:1;transform:none}
.sec{padding-top:38px}
.sec h2{font:800 .76rem/1 var(--f-head);letter-spacing:.16em;text-transform:uppercase;color:var(--accent);margin:0 0 14px}
.txt{max-width:44rem}.txt p{margin:0 0 1em}
.trks{display:grid;gap:22px;grid-template-columns:1fr}
.pq{margin:16px 0 0;padding:0 0 0 14px;border-left:2px solid var(--accent)}
.pq p{margin:0;font:italic 400 1.05rem/1.5 var(--f-body);color:#e6dcc7}
.pq cite{display:block;margin-top:6px;font:700 .72rem/1.4 var(--f-head);letter-spacing:.1em;text-transform:uppercase;font-style:normal}
.pq cite a{color:var(--muted);text-decoration:none}
.dts{margin-top:16px;display:grid;gap:8px}
.dt{border-top:1px solid var(--line);padding-top:8px}
.dt summary{cursor:pointer;font:800 .7rem/1.4 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--fg);padding:6px 0;list-style:none;display:flex;align-items:center;gap:8px}
.dt summary::-webkit-details-marker{display:none}
.dt summary::before{content:"+";display:inline-grid;place-items:center;width:20px;height:20px;border:1px solid #e2b66b55;border-radius:50%;font-size:.9rem;line-height:1;color:var(--accent)}
.dt[open] summary::before{content:"–"}
.rm summary{cursor:pointer;list-style:none;color:var(--accent);font:800 .72rem/1.4 var(--f-head);letter-spacing:.12em;text-transform:uppercase;margin:0 0 1em}
.rm summary::-webkit-details-marker{display:none}.rm .lo,.rm[open] .mo{display:none}.rm[open] .lo{display:inline}
.rm[open] summary{margin-top:1em}.rm[open] summary{order:2}
.lc.cl{max-height:15em;overflow:hidden;position:relative}
.lc.cl::after{content:"";position:absolute;left:0;right:0;bottom:0;height:5em;background:linear-gradient(transparent,var(--card))}
.lmore{background:none;border:0;color:var(--accent);font:800 .72rem/1.4 var(--f-head);letter-spacing:.12em;text-transform:uppercase;cursor:pointer;padding:6px 0}
.lyr{margin:8px 0 4px;white-space:pre-wrap;font:400 1rem/1.7 var(--f-body);color:#e6dcc7;max-width:34rem}
.lsub{margin:14px 0 2px;font:800 .66rem/1.3 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.lsub:first-child{margin-top:6px}
.lnote{margin:6px 0 0;font-size:.84rem;color:var(--muted);border:1px dashed #e2b66b55;border-radius:8px;padding:8px 10px;max-width:34rem}
.pray{margin:8px 0 4px;font-style:italic;color:#e6dcc7;font-size:1rem;line-height:1.65;max-width:34rem}
.cr{margin:8px 0 0;display:grid;gap:6px}
.trk .cr div{display:grid;grid-template-columns:minmax(0,11rem) minmax(0,1fr);gap:10px;font-size:.86rem;line-height:1.4}
.trk .cr dt{color:var(--muted);font:400 .86rem/1.4 var(--f-body);letter-spacing:0;text-transform:none}.trk .cr dd{margin:0}
@media (max-width:560px){.trk .cr div{grid-template-columns:1fr;gap:0}}
.trk{min-width:0;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.pq{margin:0 0 14px;padding:2px 0 2px 14px;border-left:2px solid var(--accent)}.pq p{margin:0 0 4px;font-style:italic;color:#e6dcc7}.pq a{font-size:.78rem;color:var(--muted)}
.fig{margin:0;position:relative;overflow:hidden;min-width:0}
.fig figcaption{position:absolute;left:0;right:0;bottom:0;padding:34px 14px 12px;background:linear-gradient(transparent,#000c);display:grid;gap:2px;opacity:0;transform:translateY(8px);transition:opacity .25s,transform .25s;pointer-events:none}
.fig figcaption b{font:800 .95rem/1.25 var(--f-head);letter-spacing:.02em}
.fig figcaption span{font-size:.8rem;color:var(--muted)}
.fig:hover figcaption,.fig:focus figcaption,.fig:focus-within figcaption{opacity:1;transform:none}
@media (hover:none){.fig figcaption{opacity:1;transform:none}}
.trk .th{display:block;width:100%;height:auto;aspect-ratio:3/5;object-fit:cover}
@media (min-width:560px) and (max-width:899px){.trk .th{aspect-ratio:4/3}}
img[data-full]{cursor:zoom-in}
.mos.on .t img{cursor:zoom-in}.mos:not(.on) .t img{pointer-events:none}
.lb{position:fixed;inset:0;z-index:100;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:max(16px,env(safe-area-inset-top)) 14px max(16px,env(safe-area-inset-bottom));cursor:zoom-out}
.lb[hidden]{display:none}
.lb img{max-width:100%;max-height:calc(100dvh - 190px);object-fit:contain;box-shadow:0 10px 50px #000}
.lbc{display:flex;flex-wrap:wrap;gap:4px 12px;justify-content:center;align-items:baseline;text-align:center}
.lbc b{font:800 1rem/1.3 var(--f-head)}.lbc i{font-style:normal;color:var(--fg)}.lbc span{color:var(--muted);font-size:.88rem}
.buy{display:block;font:700 .72rem/1.4 var(--f-head);letter-spacing:.08em;text-transform:uppercase;color:var(--muted);border-bottom:1px dashed #e2b66b66;cursor:pointer;width:fit-content;max-width:100%;text-align:center;text-decoration:none}.buy{pointer-events:auto}.buy:hover{color:var(--fg);border-bottom-style:solid}
.lbc{flex-direction:column;align-items:center}
.lb{transition:background .5s ease,backdrop-filter .5s ease;background:#000000}
.lb.in{background:#000f}
.lb::before{content:"";position:absolute;inset:0;background:radial-gradient(60% 50% at 50% 46%,#e2b66b33,#0000 70%);opacity:0;transition:opacity .9s ease;pointer-events:none}
.lb.in::before{opacity:1}
.lb .lbc{opacity:0;transform:translateY(14px);transition:opacity .5s ease .35s,transform .5s ease .35s}
.lb.in .lbc{opacity:1;transform:none}
.lb img{will-change:transform,clip-path}
.lbx{position:absolute;top:max(10px,env(safe-area-inset-top));right:12px;width:42px;height:42px;border-radius:50%;border:1px solid #e2b66b66;background:#0009;color:#fff;font-size:1.4rem;line-height:1;cursor:pointer}
.trk .tb{padding:16px 18px 18px;min-width:0}
.trk .meta{font:800 .66rem/1 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin:0 0 8px}
.trk h3{font:700 1.25rem/1.2 var(--f-head);margin:0 0 10px;overflow-wrap:anywhere}
.trk .tx{margin:0 0 14px;color:#e6dcc7;font-size:.98rem;line-height:1.55}
.trk dl{margin:0;display:grid;gap:8px}
.trk dl div{display:grid;grid-template-columns:minmax(0,9rem) minmax(0,1fr);gap:10px;font-size:.88rem;line-height:1.4}
.trk dt{color:var(--muted);font:700 .66rem/1.5 var(--f-head);letter-spacing:.1em;text-transform:uppercase}
.trk dd{margin:0}
@media (min-width:900px){.trk{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr)}.trk .fig{align-self:start}.trk .th{aspect-ratio:4/3;height:auto}.trk .tb{padding:22px 24px}}
.lock .fig{aspect-ratio:4/3;background:#0f1628}
.lock .bl{position:absolute;inset:-10%;background:url(/JesusTheGreatIAM/img/dean-ghost.jpg) 0 0/300% 400% #131b30;filter:blur(14px) saturate(.8) brightness(.8);transform:scale(1.1)}
.lock .bl.all{background-size:cover;background-position:center}
.lock .lk{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font:800 .72rem/1.3 var(--f-head);letter-spacing:.14em;text-transform:uppercase;color:#fff;background:#000a;border:1px solid #e2b66b55;border-radius:99px;padding:9px 14px;white-space:nowrap}
.lock .th{display:none}
@media (min-width:900px){.lock .fig{aspect-ratio:4/3;height:auto}}
.brand img{display:block;height:34px;width:auto}
.epd>summary{cursor:pointer;list-style:none;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.epd>summary::-webkit-details-marker{display:none}
.epd>summary h2{margin:0}
.epd>summary::after{content:"+";display:inline-grid;place-items:center;width:28px;height:28px;flex:0 0 auto;border:1px solid #e2b66b55;border-radius:50%;font-size:1.15rem;line-height:1;color:var(--accent)}
.epd[open]>summary::after{content:"−"}
.epd[open]>summary{margin-bottom:18px}
.epd>summary:hover h2{color:var(--fg)}
.epd .eps{margin-top:0}
.sec.ep{padding-top:22px}
.eps{margin:-6px 0 18px;font:700 .72rem/1.3 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.med{margin:8px 0 4px;padding-left:1.1em;max-width:34rem;color:#e6dcc7}.med li{margin:0 0 6px}
.st{display:flex;align-items:center;gap:6px;margin-top:16px;flex-wrap:wrap}
.stl{font:700 .66rem/1 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-right:4px}
.st a,.st>span:not(.stl){width:38px;height:38px;display:inline-grid;place-items:center;border:1px solid #e2b66b44;border-radius:50%;color:var(--fg)}
.st a:hover{border-color:var(--accent);color:var(--accent)}
.st.off{opacity:.35}.st.off>span:not(.stl){cursor:default}
.tri .vids{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.vid{font:800 .7rem/1 var(--f-head);letter-spacing:.1em;text-transform:uppercase;border:1px solid #e2b66b55;border-radius:99px;padding:9px 12px;color:var(--fg);text-decoration:none}
.vid:hover{border-color:var(--accent)}
.meta2{margin:10px 0 0;color:var(--muted);font-size:.88rem}
.rel{display:block;max-width:44rem;border:1px solid #e2b66b33;border-radius:12px;overflow:hidden;color:var(--fg);text-decoration:none;background:#0c1222}
.rel img{display:block;width:100%;height:auto;transition:transform .5s}.rel:hover img{transform:scale(1.03)}
.rel .rt{display:block;padding:14px 18px 18px;overflow:hidden;position:relative;background:#0c1222}.rel b{display:block;font:800 1.05rem/1.3 var(--f-head);margin-bottom:4px}.rel .rt>span{color:var(--muted);font-size:.9rem}
.rel:hover{border-color:var(--accent)}
.back{font:800 .72rem/1 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--fg);text-decoration:none;padding:20px 0 4px;display:inline-block}
.triban{display:block;width:100%;max-width:44rem;height:auto;border-radius:10px;margin:0 0 18px}
.tricr{max-width:44rem;margin-top:16px}
.tri .th{aspect-ratio:1;object-fit:cover}
.trk .tri-tx{margin:14px 0 0}
.tri .meta2{margin:10px 0 0}
.vidl{margin-top:16px}.vidl .l{display:block}
.yv{position:relative;display:block;width:100%;max-width:30rem;aspect-ratio:16/9;padding:0;border:0;border-radius:8px;overflow:hidden;background:#000;cursor:pointer}
.yv img{width:100%;height:100%;object-fit:cover;opacity:.85}
.yv .yp{position:absolute;inset:0;margin:auto;width:56px;height:56px;border-radius:50%;background:#000a;border:2px solid #fff;color:#fff;display:grid;place-items:center;font-size:1.2rem;padding-left:4px}
.yv:hover .yp{background:var(--accent)}
.vidl iframe{display:block;width:100%;max-width:30rem;aspect-ratio:16/9;border:0;border-radius:8px}
.pl{margin-top:14px;font:800 .72rem/1 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--fg);background:#0008;border:1px solid #e2b66b55;border-radius:99px;padding:11px 16px;cursor:pointer;display:inline-flex;gap:8px;align-items:center}
.pl:hover,.pl.on{border-color:var(--accent)}.pl span{color:var(--accent)}
.sc{margin-top:14px;font:800 .72rem/1 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--fg);background:#0008;border:1px solid #e2b66b55;border-radius:99px;padding:11px 16px;cursor:pointer;display:inline-flex;gap:8px;align-items:center}
.sc:hover{border-color:var(--accent)}.sc span{color:var(--accent)}
.dock{position:fixed;left:0;right:0;bottom:0;z-index:60;background:#000e;border-top:1px solid #e2b66b44;padding:8px max(12px,env(safe-area-inset-right)) max(8px,env(safe-area-inset-bottom)) max(12px,env(safe-area-inset-left));display:flex;gap:10px;align-items:center}
.dock[hidden]{display:none}
.dock iframe{flex:1;min-width:0;height:120px;border:0}
.dock button{flex:0 0 auto;background:none;border:1px solid #e2b66b55;color:#fff;border-radius:50%;width:34px;height:34px;cursor:pointer}
.fut{border:1px dashed #e2b66b55;border-radius:12px;padding:18px;color:var(--muted)}
.fut .meta{font:800 .66rem/1 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin:0 0 8px}
.fut h3{font:700 1.25rem/1.2 var(--f-head);margin:0 0 8px;color:var(--fg)}
.fut p{margin:0}
.team{display:grid;gap:10px;max-width:44rem;margin:0}
.team div{display:grid;grid-template-columns:minmax(0,13rem) minmax(0,1fr);gap:12px;font-size:.95rem;border-bottom:1px solid var(--line);padding-bottom:10px}
.team dt{color:var(--muted)}.team dd{margin:0}
@media (max-width:560px){.team div{grid-template-columns:1fr;gap:2px}}
.btns{display:flex;flex-wrap:wrap;gap:10px}
.btn{display:inline-block;font:800 .76rem/1.2 var(--f-head);letter-spacing:.1em;text-transform:uppercase;text-decoration:none;border:1px solid #e2b66b55;border-radius:99px;padding:14px 18px}
.btn:hover{background:var(--accent);border-color:var(--accent)}
.foot{padding:40px 0 60px;color:var(--muted);font-size:.85rem}
/* Candela */
body{font:400 1.1875rem/1.65 var(--f-body)}
.top{background:linear-gradient(#0c1222ee,#0c122200)}
.brand{font:600 1.05rem/1 var(--f-head);letter-spacing:.32em;color:var(--accent)}
h1{font:650 clamp(2.3rem,8vw,4.4rem)/1.06 var(--f-disp);letter-spacing:-.005em;text-transform:none}
.hero::before{background:radial-gradient(70% 60% at 50% 30%,#e2b66b22,#0000 70%),linear-gradient(170deg,#18213a,#0c1222 75%)}
.eyebrow,.sec h2{letter-spacing:.2em;font-weight:600}
.sec h2{font-size:.78rem}
.pq p,.pray,.lyr{font-family:var(--f-body)}
.btn:hover,.yv:hover .yp{color:#0c1222}
.trk h3{font:650 1.6rem/1.15 var(--f-head)}
.trk .meta,.trk .meta2{font-family:var(--f-head)}
.rel{background:var(--bg);border:1px solid var(--line)}
.rimgs{display:grid;grid-template-columns:repeat(3,1fr);margin:6px 6px 0}
.rimgs img{width:100%;height:auto;aspect-ratio:1;object-fit:cover}
.rel .rt{background:none}
.rel b{font:300 1.5rem/1.2 var(--f-head)}
.rel:hover img{transform:none}
.trk.tri{background:none;border:0;border-radius:0;overflow:visible;display:block;margin-bottom:56px}
.tri .fig{margin:0 calc(-1*var(--gut));overflow:visible}
.tri .fig::before{content:"";position:absolute;inset:6% 4%;background:radial-gradient(closest-side,#e2b66b33,#0000);z-index:0;pointer-events:none}
.tri .th{position:relative;z-index:1;width:100%;aspect-ratio:1;object-fit:contain}
.trk.tri .tb{padding:6px 0 0}
.tri h3{font:650 clamp(1.9rem,6.5vw,2.5rem)/1.08 var(--f-head);margin:0 0 14px}
.tri .meta{color:var(--accent);font:600 .72rem/1 var(--f-head);letter-spacing:.22em}
.tri .tri-tx{font-size:1.15rem}
.pnt{margin:22px 0 0;padding:14px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.pnt .pk{font:600 .68rem/1 var(--f-head);letter-spacing:.22em;text-transform:uppercase;color:var(--accent);margin:0 0 8px}
.pnt .pn{margin:0;font:italic 400 1.2rem/1.3 var(--f-body)}
.pnt .pm{margin:4px 0 0;color:var(--muted);font-size:.95rem}
.sold{display:inline-block;margin-top:10px;font:600 .64rem/1 var(--f-head);letter-spacing:.2em;text-transform:uppercase;color:var(--accent);border:1px solid var(--accent);border-radius:99px;padding:7px 11px}
.vidl{margin-top:22px}
.hero .wrap>.hero-tx{max-width:52rem}
.yv{max-width:none;border-radius:6px;border:1px solid var(--line);background:#05080f}
.yv img{opacity:.8}
.yv iframe{position:absolute;inset:0;width:100%;height:100%;border:0;pointer-events:none;max-width:none}
.yv .yp{width:62px;height:62px;background:#0c1222aa;border:1.5px solid var(--accent);color:var(--accent);z-index:2;transition:opacity .3s}
.yv.pv .yp{opacity:0}
.yv .yl{position:absolute;left:14px;bottom:12px;z-index:2;font:600 .66rem/1 var(--f-head);letter-spacing:.2em;text-transform:uppercase;color:var(--fg);text-shadow:0 1px 6px #000}
.yv:hover .yp{background:var(--accent)}
.vidl>iframe,.vidl .l>iframe{max-width:none;border-radius:6px}
@media (min-width:900px){
 .trk.tri{display:grid;grid-template-columns:minmax(0,500px) minmax(0,1fr);gap:48px;align-items:center}
 .tri .fig{margin:0}
 .trk.tri:nth-child(even) .fig{order:2}
 .sec.proj{max-width:none;text-align:center}
 .sec.proj .txt{max-width:66rem;margin-left:auto;margin-right:auto}
 .sec.proj .more,.sec.proj .rm{margin-left:auto;margin-right:auto}
 .hero .wrap>.hero-tx.tri-hero{margin-left:auto;margin-right:auto;text-align:center}
 .tri-intro h2{text-align:center}
 .tri-intro .txt{margin-left:auto;margin-right:auto;text-align:center;max-width:46rem}
}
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
var au=null,cb=null;
[].forEach.call(document.querySelectorAll('.pl'),function(b){b.addEventListener('click',function(){
 if(!au){au=new Audio();au.addEventListener('ended',function(){if(cb){cb.classList.remove('on');cb.firstChild.textContent='▶';}});}
 if(cb===b&&!au.paused){au.pause();b.classList.remove('on');b.firstChild.textContent='▶';return;}
 if(cb&&cb!==b){cb.classList.remove('on');cb.firstChild.textContent='▶';}
 if(cb!==b){au.src=b.dataset.src;cb=b;}
 au.play();b.classList.add('on');b.firstChild.textContent='❚❚';});});
var lb=document.querySelector('.lb'),lbi=lb.querySelector('img'),lbc=lb.querySelector('.lbc'),cur=null,anim=null,E='cubic-bezier(.2,.8,.2,1)',RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
function kf(S,T){var s=Math.max(S.width/T.width,S.height/T.height),ix=Math.max(0,(T.width-S.width/s)/2),iy=Math.max(0,(T.height-S.height/s)/2);
 var dx=(S.left+S.width/2)-(T.left+T.width/2),dy=(S.top+S.height/2)-(T.top+T.height/2);
 return [{transform:'translate('+dx+'px,'+dy+'px) scale('+s+') rotate(-3deg)',clipPath:'inset('+iy+'px '+ix+'px)',filter:'brightness(1.25) saturate(1.2)'},{transform:'none',clipPath:'inset(0px 0px)',filter:'none'}];}
function openLb(el){cur=el;lbi.onload=null;lbi.alt=el.alt||'';lbc.innerHTML=el.dataset.cap||'';
 function go(){lb.hidden=false;document.body.style.overflow='hidden';
  var S=el.getBoundingClientRect(),T=lbi.getBoundingClientRect();
  requestAnimationFrame(function(){lb.classList.add('in');});
  if(RM||!T.width){return;}
  el.style.visibility='hidden';
  if(anim)anim.cancel();
  anim=lbi.animate(kf(S,T),{duration:760,easing:E,fill:'both'});}
 lbi.src=el.dataset.full;
 if(lbi.complete&&lbi.naturalWidth){lb.hidden=false;go();}else{lb.hidden=false;lbi.onload=go;}}
function closeLb(){if(lb.hidden)return;var el=cur;lb.classList.remove('in');
 function done(){lb.hidden=true;lbi.removeAttribute('src');document.body.style.overflow='';if(el){el.style.visibility='';el.focus({preventScroll:true});}}
 if(RM||!el||!anim){done();return;}
 var S=el.getBoundingClientRect(),T=lbi.getBoundingClientRect();
 var vis=S.bottom>0&&S.top<innerHeight;
 if(!vis){done();return;}
 var k=kf(S,T).reverse();k[0].filter='none';
 anim.cancel();anim=lbi.animate(k,{duration:520,easing:'cubic-bezier(.5,0,.2,1)',fill:'both'});anim.onfinish=done;}
[].forEach.call(document.querySelectorAll('img[data-full]'),function(el){el.addEventListener('click',function(){openLb(el)});el.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();openLb(el)}})});
lb.addEventListener('click',closeLb);document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!lb.hidden)closeLb()});
[].forEach.call(document.querySelectorAll('.dt'),function(d){var c=d.querySelector('.lc');if(!c)return;
 var b=document.createElement('button');b.type='button';b.className='lmore';b.hidden=true;
 b.innerHTML='<span class="l" lang="en">Read more</span><span class="l" lang="it">Leggi tutto</span><span class="l" lang="es">Leer más</span>';
 var open=false;b.addEventListener('click',function(){open=!open;c.classList.toggle('cl',!open);b.innerHTML=open?'<span class="l" lang="en">Read less</span><span class="l" lang="it">Riduci</span><span class="l" lang="es">Leer menos</span>':'<span class="l" lang="en">Read more</span><span class="l" lang="it">Leggi tutto</span><span class="l" lang="es">Leer más</span>'});
 c.parentNode.insertBefore(b,c.nextSibling);
 function chk(){if(!d.open||open)return;c.classList.add('cl');b.hidden=c.scrollHeight<=c.clientHeight+4;if(b.hidden)c.classList.remove('cl')}
 d.addEventListener('toggle',chk);});
})();"""


def build():
    lang_btns = "".join(f'<button type="button" data-lang="{l}" aria-pressed="false">{l.upper()}</button>' for l in LANGS)
    ps = [f"<p>{tr(p)}</p>" for p in T["intro"]]
    intro = "".join(ps[:2]) + f'<details class="rm"><summary><span class="mo">{tr(T["more"])}</span><span class="lo">{tr(T["less"])}</span></summary>' + "".join(ps[2:]) + "</details>"
    tracks = "".join(track(t) for t in TRACKS)
    ph2 = "".join(locked_card(t) for t in LOCKED if t["ph"] == 2)
    ph3 = "".join(locked_card(t) for t in LOCKED if t["ph"] == 3)
    fin = "".join(locked_card(t) for t in LOCKED if t["ph"] == 4)
    rel = f'''<section class="sec"><h2>{tr(T["rel_h"])}</h2><a class="rel" href="/TrinityTrilogy/"><span class="rimgs"><img src="/TrinityTrilogy/img/masterpiece.webp" width="1100" height="1100" alt="" loading="lazy"><img src="/TrinityTrilogy/img/already-loved.webp" width="1100" height="1100" alt="" loading="lazy"><img src="/TrinityTrilogy/img/outpour.webp" width="1100" height="1100" alt="" loading="lazy"></span><span class="rt"><b>{tr(T["rel_t"])}</b><span>{tr(T["rel_s"])}</span></span></a></section>''' if SHOW_TRILOGY_LINK else ""
    team = "".join(f"<div><dt>{tr(k)}</dt><dd>{tr(v)}</dd></div>" for k, v in TEAM)
    desc = "Jesus – The Great I Am, an album-project by Dean Mark Hilario Enoza and Iossa: twelve paintings, thirteen songs, one face."
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Jesus The Great I AM · Dean Mark Hilario Enoza &amp; Iossa</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow">
<link rel="icon" href="/images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" href="/assets/fonts/HeliosAntique-light.woff2" as="font" type="font/woff2" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&display=swap" rel="stylesheet">
<script>{INIT}</script>
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="/" aria-label="IOSSA"><img src="/assets/iossa-wordmark.svg" alt="IOSSA" width="2082" height="1896"></a>
  <div class="tools"><div class="langs" role="group" aria-label="Language">{lang_btns}</div></div>
</div></header>
<main>
<section class="hero"><div class="wrap">
  <div class="hero-row">
    <div class="hero-tx"><p class="eyebrow">Dean Mark Hilario Enoza &amp; Iossa</p><h1>Jesus The Great I AM</h1><p class="ln">{tr(T["line"])}</p></div>
    <div class="mosbox">{mosaic()}<div class="mcap"><span>{tr(T["cap"])}</span><button class="rep" type="button">{tr(T["replay"])}</button></div></div>
  </div>
</div></section>
<div class="wrap">
  <section class="sec proj"><h2>{tr(T["h_project"])}</h2><div class="txt">{intro}</div></section>
  <section class="sec ep"><details class="epd"><summary><h2>{tr(T["ph3"])}</h2></summary><p class="eps">{tr(T["ep_way_s"])}</p><div class="trks">{ph3}</div></details></section>
  <section class="sec ep"><details class="epd"><summary><h2>{tr(T["ph2"])}</h2></summary><p class="eps">{tr(T["ep_truth_s"])}</p><div class="trks">{ph2}</div></details></section>
  <section class="sec ep"><details class="epd" open><summary><h2>{tr(T["h_out"])}</h2></summary><p class="eps">{tr(T["ep_life_s"])}</p><div class="trks">{tracks}</div></details></section>
  <section class="sec ep"><details class="epd"><summary><h2>{tr(T["fin_h"])}</h2></summary><p class="eps">{tr(T["fin_s"])}</p><div class="trks">{fin}</div></details></section>
  <section class="sec"><h2>{tr(T["h_team"])}</h2><dl class="team">{team}</dl></section>
  {rel}
</div>
</main>
<div class="lb" hidden role="dialog" aria-modal="true"><button class="lbx" type="button" aria-label="Close">×</button><img alt=""><div class="lbc"></div></div>
<script>{JS}</script>
</body>
</html>
"""
    OUT.write_text(page, encoding="utf-8")


JS_MIN = """(function(){var root=document.documentElement;
function setLang(l,st){root.lang=l;try{if(st)localStorage.setItem('lang',l)}catch(e){}
[].forEach.call(document.querySelectorAll('.langs button'),function(b){b.setAttribute('aria-pressed',b.dataset.lang===l?'true':'false')});}
[].forEach.call(document.querySelectorAll('.langs button'),function(b){b.addEventListener('click',function(){setLang(b.dataset.lang,true)})});
var hv=window.matchMedia('(hover:hover)').matches;
[].forEach.call(document.querySelectorAll('.yv'),function(b){var pv=null,tm=null;
function stop(){clearTimeout(tm);if(pv){pv.remove();pv=null;b.classList.remove('pv')}}
if(hv){b.addEventListener('mouseenter',function(){tm=setTimeout(function(){var id=b.dataset.id;pv=document.createElement('iframe');pv.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&mute=1&controls=0&playsinline=1&rel=0&modestbranding=1&disablekb=1&start=40&end=52&loop=1&playlist='+id;pv.setAttribute('tabindex','-1');pv.setAttribute('aria-hidden','true');pv.allow='autoplay';b.appendChild(pv);b.classList.add('pv')},350)});b.addEventListener('mouseleave',stop);}
function ytu(f){var n=0,dn=0;function p(c,a){try{f.contentWindow.postMessage(JSON.stringify({event:'command',func:c,args:a||[]}),'*')}catch(x){}}addEventListener('message',function(e){if(e.source!==f.contentWindow||dn)return;var d;try{d=JSON.parse(e.data)}catch(x){return}if(d&&d.info&&d.info.muted===true){dn=1;p('unMute');p('setVolume',[100])}});f.addEventListener('load',function(){var t=setInterval(function(){try{f.contentWindow.postMessage(JSON.stringify({event:'listening',id:1,channel:'widget'}),'*')}catch(x){}if(++n>10)clearInterval(t)},500)})}b.addEventListener('click',function(){stop();var o=window.__ytA;if(o&&o.isConnected&&o._b)o.replaceWith(o._b);var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1&rel=0&enablejsapi=1&origin='+encodeURIComponent(location.origin);f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=b.getAttribute('aria-label')||'';b.replaceWith(f);f._b=b;window.__ytA=f;ytu(f);f.parentNode&&f.parentNode.classList.add('on')})});
setLang(root.lang,false);})();"""


def build_trilogy():
    lang_btns = "".join(f'<button type="button" data-lang="{l}" aria-pressed="false">{l.upper()}</button>' for l in LANGS)
    out = ROOT / "TrinityTrilogy"
    (out / "img").mkdir(parents=True, exist_ok=True)
    title = P("The Trinity Trilogy", "La trilogia della Santissima Trinità", "La trilogía de la Santísima Trinidad")
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>The Trinity Trilogy · Dean Mark Hilario Enoza &amp; Iossa</title>
<meta name="description" content="The Trinity Trilogy: The Masterpiece, Already Loved and Outpour, three songs on the love of God the Father, the Son and the Holy Spirit, by Dean Mark Hilario Enoza and Iossa.">
<meta name="robots" content="index, follow">
<link rel="icon" href="/images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" href="/assets/fonts/HeliosAntique-light.woff2" as="font" type="font/woff2" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&display=swap" rel="stylesheet">
<script>{INIT}</script>
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="/" aria-label="IOSSA"><img src="/assets/iossa-wordmark.svg" alt="IOSSA" width="2082" height="1896"></a>
  <div class="tools"><div class="langs" role="group" aria-label="Language">{lang_btns}</div></div>
</div></header>
<main>
<section class="hero"><div class="wrap">
  <div class="hero-tx tri-hero"><p class="eyebrow">Dean Mark Hilario Enoza &amp; Iossa</p><h1>{tr(title)}</h1></div>
</div></section>
<div class="wrap">
  {trilogy()}
  <a class="back" href="/JesusTheGreatIAM/">{tr(TRI_T["back"])}</a>
</div>
</main>
<script>{JS_MIN}</script>
</body>
</html>
"""
    (out / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build_trilogy()
    build()
    print("ok", OUT)
