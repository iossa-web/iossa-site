#!/usr/bin/env python3
"""Genera licensing/index.html. Brani in T: titolo|artisti|sezione|lingua|temi|video YouTube|file testo.
Per un inedito, incollare il link SoundCloud in PRIVATE solo fuori dal repository pubblico."""
import json, html, re, unicodedata, os

T = """
Come to My Table|Iossa & Dean Mark Hilario Enoza|jtg|EN|invitation, hunger, home, communion, surrender|XytJdK3INrw|
As My Body Breaks|Iossa & Dean Mark Hilario Enoza|jtg|EN|sacrifice, love, passion, redemption|4uEhPJpqlLE|
Do You Want to Be Healed?|Iossa & Dean Mark Hilario Enoza|jtg|EN|healing, hope, decision, mercy|gds_Ibl6xIo|
Born to You|Iossa & Dean Mark Hilario Enoza|jtg|EN|birth, new life, belonging, identity|_64m5c6y25E|
The Masterpiece|Iossa & Dean Mark Hilario Enoza|tri|EN|identity, worth, creation, childhood|AbRmVGHaS8s|Masterpiece
Already Loved|Iossa & Dean Mark Hilario Enoza|tri|EN|acceptance, love, identity, peace|cgaKDyz0ZfM|
Outpour|Iossa & Dean Mark Hilario Enoza|tri|EN|renewal, spirit, overflow, joy|3BYNvZv_3ZI|
La Obra Maestra|Iossa & Dean Mark Hilario Enoza|tri|ES|identity, worth, creation|X2LmyhO74a0|Masterpiece
Ya Amado|Iossa & Dean Mark Hilario Enoza|tri|ES|acceptance, love, identity|XYSEkvZ0WjE|Already Loved
Tu Amor|Iossa & Dean Mark Hilario Enoza|tri|ES|renewal, love, joy|D1EEUYjKk3Q|Outpour
Il Capolavoro|Iossa & Dean Mark Hilario Enoza|tri|IT|identity, worth, creation|KphCIEq-mdw|Masterpiece
Già Amato|Iossa & Dean Mark Hilario Enoza|tri|IT|acceptance, love, identity|u1xga1Qm_to|Already Loved
Il Tuo Amor|Iossa & Dean Mark Hilario Enoza|tri|IT|renewal, love, joy|RfjHMvWTgqY|Outpour
Eden (In the Beginning)|Iossa & Tiberio Gracco|sel|EN|fall, Adam, deceit, pain, hope|flScdEM4uDA|
I Stand Alone|Iossa & Tiberio Gracco|sel|EN|Gethsemane, agony, abandonment, Jesus, solitude|rzcQn4ZGD2o|
Life Will Always Shine|Iossa|lwas|EN|hope, light, overcoming, finale|jRGRdrIjQqY|
The Price|Iossa|lwas|EN|cost, sacrifice, choice|nhoxezcJ5NM|
War of Love|Iossa|lwas|EN|battle, love, conflict, determination|gFXzKchtMSA|
So Fed Up|Iossa|lwas|EN|frustration, turning point, restlessness|nJExL4LkZ3k|
Saturday|Iossa|lwas|EN|waiting, everyday life, friends|xq2yyIdA4m0|
Mr. Wonder|Iossa|lwas|EN|wonder, mystery, joy|bljtfDBi82E|
Superhero|Iossa|lwas|EN|hero, courage, family, childhood|oQIC1exOW9E|
How Does It Feel (Still Right Here)|Iossa|lwas|EN|presence, faithfulness, question|gu_JpgPIjpQ|
Here I Am|Iossa|solo|EN|availability, calling, surrender|NgvCE0HCopw|
Give a Voice|Iossa|solo|EN|justice, voice, courage|uZJIgkCQ-4g|
God is at Work|GMJ & Iossa|solo|EN|hope, providence, perseverance|FAaUIX4skpE|
N'appoco|Iossa|solo|NAP|Naples, patience, intimacy|SJTM9emOiNU|
Vai, vai|Iossa|solo|IT|sending, journey, mission|F__G4vVCwsg|
Preghiera a San Tammaro|Iossa|solo|IT|prayer, saint, village, tradition|JmYIvtSnvNQ|
Cantàmmo a Gesù|Cantàmmo a Gesù!|cag|NAP|joy, community, praise, Naples|3S_ABdRzNT0|
Ammore è 'o nomme tuojo|Cantàmmo a Gesù!|cag|NAP|love, name of God, devotion|CofQyoKUesU|
'A gente 'e Dio|Cantàmmo a Gesù!|cag|NAP|people, community, procession|i22xDbr1LFk|
'A Fede 'e Maria|Cantàmmo a Gesù!|cag|NAP|faith, Mary, trust|eaENDn6YBqg|
La Voce di Maria|Iossa & Jonatan Narváez|cag|IT|Mary, motherhood, tenderness|fuj2Fn9EfBY|
Il Canto Dei Santi|Cantàmmo a Gesù!|cag|IT|saints, heaven, praise|fNZiGlU6zO0|
A Te la gloria|Cantàmmo a Gesù!|cag|IT|glory, praise, celebration|LXAVVt468nc|
Gesù è vivo!|Cantàmmo a Gesù!|cag|IT|resurrection, victory, joy|yCxQUGc72mE|
Gesù è la mia felicità|Cantàmmo a Gesù!|cag|IT|happiness, youth, joy|HKxNk0f_Bo0|
Gesù Mio (Comunione Spirituale)|Cantàmmo a Gesù!|cag|IT|communion, intimacy, prayer, quiet|iSEXFeQVMp0|Gesù mio comunione spirituale
San Giusè|Cantàmmo a Gesù!|cag|NAP|Saint Joseph, fatherhood, protection|-Dmt7mYmKEY|
Il Sacro Manto|Iossa|cag|IT|Saint Joseph, protection, prayer|B1_DJ8TX4CQ|
Montesanto|Cantàmmo a Gesù!|cag|IT|Naples, place, memory|Amxx9A6gff0|
Liberi|Cantàmmo a Gesù!|cag|IT|freedom, liberation, youth|jqERnMZSvws|
Andate in tutto il mondo|Cantàmmo a Gesù!|cag|IT|mission, sending, travel|iU93PBL4OSs|
Madre del Canto Nuovo|Iossa|cag|IT|Mary, new song, motherhood|j5InVFFkq5Q|
Tu sei l'Eternità|Iossa|cag|IT|eternity, adoration, stillness|0DdU7dNyy7s|
Un cuore nuovo|Cantàmmo a Gesù!|cag|IT|new heart, conversion, change|pc8npmq0U_M|
Grido sì|Cantàmmo a Gesù!|cag|IT|yes, decision, joy|JbElXYI5CkE|
La Via Dell'Amor|Cantàmmo a Gesù!|cag|IT|way, love, journey|yZ80esatrWE|
Il disegno perfetto di Dio|Cantàmmo a Gesù!|cag|IT|plan, providence, trust|hKaq3lxnp0c|
Soffia Forte|Cantàmmo a Gesù!|cag|IT|wind, spirit, energy|aEdYFH0TlqE|
C'è Libertà|Cantàmmo a Gesù!|cag|IT|freedom, spirit, celebration|ZEm8OP9Y308|
Toccami|Cantàmmo a Gesù! & Dylan|cag|IT|touch, healing, longing|JDJ2oIt00HE|
Tócame Señor|Cantàmmo a Gesù! & Dylan|cag|ES|touch, healing, longing|_f6Q4W9mngI|
Tu Sei Prezioso Ai Miei Occhi|Cantàmmo a Gesù! & Dylan|cag|IT|worth, tenderness, identity|2ayZ8muKxfk|Tu sei prezioso ai miei occhi worship version
Vieni e vedi|Cantàmmo a Gesù!|cag|IT|invitation, discovery, friendship|aZPEfnAPyi8|
Vieni Signor Gesù|Cantàmmo a Gesù!|cag|IT|waiting, Advent, longing|IY7eYsKoqfM|
Fornace Ardente|Cantàmmo a Gesù!|cag|IT|fire, heart, devotion|Vrrp4TIDxm0|
Ho scoperto che ci sei|Cantàmmo a Gesù!|cag|IT|discovery, faith, childhood|vd8rJNV2FT8|
Cielo Aperto|Cantàmmo a Gesù!|cag|IT|heaven, openness, worship|X2qy-M8zMnE|
Letizia|Cantàmmo a Gesù!|cag|IT|joy, lightness, celebration|QqRrt-mw1ug|
Ora ho scelto Te|Cantàmmo a Gesù!|cag|IT|choice, vocation, commitment|b7aTS6xDNu8|
Dio sei qui|Francesco De Vita & Cantàmmo a Gesù!|cag|IT|presence, adoration, quiet|u1PsnscaLxc|
Non avrò paura mai|Francesco De Vita & Cantàmmo a Gesù!|cag|IT|fear, courage, trust|fRoyEkR2JUE|
Il mondo non è fatto per te|Francesco De Vita & Cantàmmo a Gesù!|cag|IT|world, belonging, choice|tm9OUQv-iK0|
Ave Maria|Cantàmmo a Gesù!|cag|IT|Mary, prayer, classical|-MLTDn5VMwI|
Alleluia (Loda il Signore)|Iossa & Cantàmmo a Gesù!|cag|IT|praise, celebration, liturgy|HscyuyV6UKE|Alleluia loda il signore
Signore pietà|Iossa & Cantàmmo a Gesù!|cag|IT|mercy, liturgy, repentance|TwPi-Z7MWIQ|
Padre nostro|Iossa & Cantàmmo a Gesù!|cag|IT|prayer, father, liturgy|pmh7V3rDreI|
Agnello di Dio|Iossa & Cantàmmo a Gesù!|cag|IT|peace, liturgy, mercy|XCCDA2t07Hk|
Io accolgo te|Iossa & Cantàmmo a Gesù!|cag|IT|wedding, vows, love|aBEqRZgzs-I|
Ti farò mia sposa|Iossa & Cantàmmo a Gesù!|cag|IT|wedding, promise, love|Gp5SvMpRWn0|
La mia famiglia|Iossa & Cantàmmo a Gesù!|cag|IT|family, home, gratitude|ZM7WzXHjYmI|
Per un breve istante|Iossa & Cantàmmo a Gesù!|cag|IT|time, memory, loss, fragility|-EaViF0V8HI|
Shalom Lakh Miryam|Iossa & Cantàmmo a Gesù!|cag|HE|Mary, Hebrew, ancient, sacred|2CwmG-zODwY|
Al Figlio di Davide|Iossa, Cantàmmo a Gesù! & Vivencias Música|cag|IT|procession, hosanna, crowd, Holy Week|togrKh0E__s|
Al Hijo de David|Iossa, Cantàmmo a Gesù! & Vivencias Música|lat|ES|procession, hosanna, crowd, Holy Week|3u55A4svy-Y|
Dime Solo una Palabra|Iossa & Jonatan Narváez|lat|ES|healing, faith, plea, quiet|_Je_DNKA-4A|
M' Shalem (Fulfilled in You)|Iossa & Cantàmmo a Gesù!|pop|EN|fulfilment, cross, passion||
Alleluia (Praise the Lord)|Iossa & Cantàmmo a Gesù!|pop|EN|praise, worship||
Aleluya (Alaba al Señor)|Iossa & Cantàmmo a Gesù!|lat|ES|praise, worship||
M' Shalem (Todo Se Cumple en Ti)|Iossa & Cantàmmo a Gesù!|lat|ES|fulfilment, cross, passion|||M Shalem - Todo se cumple en ti
M' Shalem|Iossa & Cantàmmo a Gesù!|msh|IT|fulfilment, cross, passion|0RWgdugwWb0|
La fede di Maria|Cantàmmo a Gesù!|msh|IT|Mary, faith, sorrow|fVXHz4BpW_Y|La fede di maria musical version
Rallégrati, piena di grazia|Cantàmmo a Gesù!|ral|IT|annunciation, Mary, Christmas|pd_WPPrkkUs|Rallégrati piena di grazia
Voce di uno|Cantàmmo a Gesù! & Iossa|ral|IT|prophet, desert, announcement|KEeEL4dSito|
Benedetta tu fra le donne|Cantàmmo a Gesù!|ral|IT|visitation, blessing, women|e-DbdUGn6FE|
Lo chiamerai Gesù|Cantàmmo a Gesù!|ral|IT|dream, Joseph, name|peR-UaLDdVM|
Ho fede in Dio, ho fede in te|Cantàmmo a Gesù!|ral|IT|trust, couple, faith|6w4alEEML_g|
E tu Betlemme|Cantàmmo a Gesù!|ral|IT|prophecy, Bethlehem, Christmas|DuHlHrsZVzo|
Nella grotta|Cantàmmo a Gesù!|ral|IT|nativity, night, Christmas|lfQ_dE5C8OE|
Vi annuncio una grande gioia|Cantàmmo a Gesù!|ral|IT|angels, joy, Christmas|prdLz5d95GI|
Andiamo a Betlemme|Cantàmmo a Gesù!|ral|IT|shepherds, journey, Christmas|58DSOKy5wv4|
Il Bambino Gesù|Cantàmmo a Gesù!|ral|IT|nativity, lullaby, Christmas|Rekex9EW0kU|Il bambino gesù
Abbà è con me|Cantàmmo a Gesù!|ral|IT|father, comfort, childhood|T8naG51UH1U|
"""
MSH = ["Anima Christi|adoration, soul","Benedizione|blessing, ending","Deposizione|burial, mourning","Dolce Il Chiodo|cross, sorrow","Ecco Il Mio Servo|servant, suffering","Gesù Gesù Yeshua|name, plea","Getsemani|agony, night, fear","Il Canto Delle Donne Piangenti|lament, women","La Pasqua Dell'Agnello|Passover, supper","O Nazareno|trial, crowd","O Rex Iudaeorum|mockery, king, Latin","Patibulum|cross, execution","Prima Caduta|fall, exhaustion","Seconda Caduta|fall, perseverance","Terza Caduta|fall, collapse","Quest'Uomo Chi è|identity, question","Sia Crocifisso|trial, mob, tension","Ti Adoriamo Cristo|adoration, cross","Tutto è Compiuto|death, fulfilment, silence"]
UNRELEASED = [("My Lighthouse","guidance, storm, light, safety"),("Red","sacrifice, blood, love"),("Lost Then Found","lost, return, redemption"),("I Choose You","choice, commitment, love"),("I See You","being seen, compassion, loneliness"),("Learning Love","growth, forgiveness, love"),("Tomorrow Needs You","hope, staying, future, purpose"),("Trust In Me","trust, fear, reassurance"),("Jesus The Great I AM","identity, majesty, finale")]
SELECTED = ["Come to My Table","As My Body Breaks","Born to You","The Masterpiece","Already Loved","Eden (In the Beginning)","I Stand Alone","Italy","Life Will Always Shine","War of Love","Do You Want to Be Healed?"]
SECTIONS = [("jtg","Jesus The Great I AM"),("sel","Selected For Film"),("es","En español"),("demo","Demos · in production"),("pop","Contemporary pop"),("nap","Neapolitan"),("cag","Cantàmmo a Gesù!"),("live","Live · Una Porta di Speranza"),("msh","M’ Shalem · Passion musical"),("ral","Rallégrati! · Nativity musical"),("tri","Trinity Trilogy"),("cam","Cambia in grazia anche il dolore")]
LANG = {"EN":"English","ES":"Spanish","IT":"Italian","NAP":"Neapolitan","HE":"Hebrew"}
# inediti: percorso privato SoundCloud codificato (non compare in chiaro nel repository)
PRIVATE = [('Italy', 'Iossa & Tiberio Gracco', 'sel', 'EN', 'emigration, homeland, journey, Jonah, Pinocchio, prophet', 'dHJhY2tzLzIyNjI2ODIwODg/c2VjcmV0X3Rva2VuPXMtc2s5U3RUVm1rNXc=', 0, "An emigrant's homeland tribute, layered through the journey of Pinocchio, a modern metaphor of the Biblical story of the prophet Jonah."), ('Madre del Canto Nuevo', 'Iossa & Sofia di Tommaso', 'new', 'ES', 'Virgin Mary, aire de zamba, classical guitar, duet', 'dHJhY2tzLzI0NjY2NjE1NjY/c2VjcmV0X3Rva2VuPXMtMUpVdE42eUhmdDg=', 0, ''), ('Con Vos Mi Jesús', 'Iossa', 'new', 'ES', 'evangelisation, uplifting, youth, mission', 'dHJhY2tzLzI0MTExOTE4MDM/c2VjcmV0X3Rva2VuPXMteWdiVEpxVTk3VHk=', 0, "Inspired by Pope Leo XIV's visit to Argentina."), ('By the River', 'Graceful Movement feat. Iossa', 'demo', 'EN', 'river', 'dHJhY2tzLzEyNzA1ODE2MDQ/c2VjcmV0X3Rva2VuPXMtajBqb2NwMUpUaEE=', 1, ''), ('Isaiah 65, 17 (The Song of Hope)', 'GMJ & Iossa', 'demo', 'EN', 'hope, prophecy, new creation', 'dHJhY2tzLzkwOTE0NjI1Nz9zZWNyZXRfdG9rZW49cy1sM2t0WmZSVVpUTg==', 1, ''), ('The Covenant', 'Iossa', 'demo', 'EN', 'covenant, promise', 'dHJhY2tzLzE4MDI5MjcwODg/c2VjcmV0X3Rva2VuPXMtUXdLSk5xak5valQ=', 1, ''), ('Your Love Makes Me Dream', 'Iossa with Roger Ryan', 'demo', 'EN', 'love, dream', 'dHJhY2tzLzE0MjI2OTg0OTE/c2VjcmV0X3Rva2VuPXMtR2FBU3RQMGltd0E=', 1, ''), ('El Amor No Es Amado', 'Iossa', 'demo', 'ES', 'urban, Latin, collaboration, semi-instrumental', 'dHJhY2tzLzE4MDI4MTc1ODg/c2VjcmV0X3Rva2VuPXMtMUtoVXpNcjJad2Q=', 1, 'Semi-instrumental demo for Latin American Christian urban music: chorus sung by Iossa, verses left open for rappers and other collaborating artists.'), ('El Que Viene de Arriba', 'Iossa', 'demo', 'ES', 'urban, Latin, collaboration, semi-instrumental', 'dHJhY2tzLzE4MDI5MDQ1NjQ/c2VjcmV0X3Rva2VuPXMtY2psZnU2YTFLOHU=', 1, 'Semi-instrumental demo for Latin American Christian urban music: chorus sung by Iossa, verses left open for rappers and other collaborating artists.'), ('De Que Te Quejas', 'Iossa', 'demo', 'ES', 'urban, Latin, collaboration, semi-instrumental', 'dHJhY2tzLzE4MDI5MTc1NTQ/c2VjcmV0X3Rva2VuPXMtU2NTRFVGSlJvS3M=', 1, 'Semi-instrumental demo for Latin American Christian urban music: chorus sung by Iossa, verses left open for rappers and other collaborating artists.')]
COVERS = {}

def key(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]+", "", "".join(c for c in s if not unicodedata.combining(c)))

LY = {}
base = os.environ.get("TESTI", "")
for root, _, files in os.walk(base) if base else []:
    lang = os.path.basename(root)
    for f in sorted(files):
        if f.endswith(".txt"):
            k = key(re.sub(r"^\d+ ", "", f[:-4]))
            txt = open(os.path.join(root, f), encoding="utf-8").read().strip()
            LY.setdefault((k, lang if lang in ("EN","ES","IT") else ""), txt)
store = "licensing/lyrics.json"
saved = json.load(open(store, encoding="utf-8")) if os.path.exists(store) else {}

def lyric(title, lang, name):
    k = key(name or title)
    for l in (lang, "", "EN"):
        if (k, l) in LY: return LY[(k, l)]
    return saved.get(title, "")

cat = json.load(open("catalogo/data.json", encoding="utf-8"))
def spotify(title):
    for x in cat:
        if key(x["t"]).startswith(key(title)) and "open.spotify.com/album/" in x.get("u",""):
            return x["u"].split("/album/")[1].split("?")[0]
    return ""

items = []
for line in T.strip().split("\n"):
    f = (line.split("|") + [""]*7)[:7]
    if "|||" in line:
        t,a,s,l,th = line.split("|")[:5]; yt=""; name=line.split("|||")[1]
    else:
        t,a,s,l,th,yt,name = f
    items.append(dict(t=t,a=a,s=s,l=l,th=th.split(", "),yt=yt,sp="" if yt else spotify(t),ly=lyric(t,l,name),u=0))
for m in MSH:
    t,th = m.split("|")
    items.append(dict(t=t,a="Cantàmmo a Gesù!",s="msh",l="IT",th=th.split(", ")+["passion"],yt="",sp=spotify(t),ly=lyric(t,"IT",""),u=0))
for t,th in UNRELEASED:
    items.append(dict(t=t,a="Iossa & Dean Mark Hilario Enoza",s="jtg",l="EN",th=th.split(", "),yt="",sp="",ly=lyric(t,"EN",""),u=1))

for t,a,sec,l,th,sc,demo,note in PRIVATE:
    items.append(dict(t=t,a=a,s=sec,l=l,th=th.split(", "),yt="",sp="",sc=sc,demo=demo,note=note,ly=lyric(t,l,""),u=1))
cv = json.load(open("albero/covers.json", encoding="utf-8"))
D0 = open("albero/index.html", encoding="utf-8").read()
FR = json.JSONDecoder().raw_decode(D0[D0.index("const D=")+8:])[0]["f"]
for x in items:
    if x["t"] in COVERS:
        x["img"] = next((f["img"] for f in FR if key(f["t"]) == key(COVERS[x["t"]])), "")
# presentazioni scritte dall'artista (SoundCloud)
NOTES = {"Eden (In the Beginning)": "The fall of the first man: deceit, pain, and hope through brokenness, as told by centuries-old Adam.",
 "I Stand Alone": "A peek into the Holy Hour: the agony of Jesus in the garden of Gethsemane, his feeling of abandonment."}
INTRO = {'jtg': 'Dean Mark Hilario Enoza is co-author of most of the songs and the author of the <a href="/JesusTheGreatIAM/" target="_blank" rel="noopener">paintings</a> that accompany the project.', 'tri': 'Written by Dean Mark Hilario Enoza, the third song with Iossa. Dean is also the author of the <a href="/TrinityTrilogy/" target="_blank" rel="noopener">paintings</a> that accompany the project.', 'sel': 'Tiberio Gracco is the composer of the instrumental music and co-author of the songs. A collaboration and fusion between Japanese haiku poetry, Mediterranean and American culture and Christian music. The cinematic flare is palpable, as well as the weight of loneliness of the protagonist of the song.'}
for x in items:
    if x["t"] in NOTES:
        x["note"] = NOTES[x["t"]]
    if x["t"] == "Eden (In the Beginning)":
        x["sc"] = "dHJhY2tzLzIyNjI2ODE0NzM="
# smistamento delle sezioni
for x in items:
    s0,l=x["s"],x["l"]
    if s0 in ("jtg","sel","tri","demo"): continue
    if l=="ES": x["s"]="es"
    elif s0 in ("msh","ral"): continue
    elif l=="NAP" or (l=="IT" and s0=="solo"): x["s"]="nap"
    elif l=="EN": x["s"]="pop"
# brani di studio dello stesso disco o album, con id fisso
for t, i, l in [("Figlio di Re","figliodire","IT"), ("La fede di Maria","lafededimaria-studio","IT"), ("M' Shalem","mshalem-studio","IT"), ("Vieni dal Libano","vienidallibano","IT")]:
    same = next((x for x in items if key(x["t"]) == key(t)), None)
    items.append(dict(t=t,a="Cantàmmo a Gesù!",s="cag",l=l,th=list(same["th"]) if same else [],yt="",sp="",ly=same["ly"] if same else saved.get(t,""),u=0,fid=i))
# l'Ave Maria originale, accanto a quella di Bach-Gounod
items.insert(next(n for n,x in enumerate(items) if x["t"]=="Ave Maria"), dict(t="Ave Maria",a="Cantàmmo a Gesù!",s="cag",l="IT",th=["Mary","prayer"],yt="",sp="",ly="",u=0,fid="avemaria-originale"))
# album dal vivo "Una Porta di Speranza": sezione a sé, nell'ordine del disco
LIVE = ["Ammore è 'o nomme tuojo","Alleluia (Loda il Signore)","Vieni dal Libano","Per un breve istante","Tu sei l'Eternità","La mia famiglia","Ti farò mia sposa","Shalom Lakh Miryam","Montesanto","Figlio di Re","Liberi","Vai, vai","Il Bambino Gesù","Cantàmmo a Gesù","M' Shalem","'A Fede 'e Maria"]
porta = {key(k): v["text"] for k, v in json.load(open("porta_lyrics.json", encoding="utf-8")).items()}
for t in LIVE:
    same = next((x for x in items if key(x["t"]) == key(t)), None)
    ly = saved.get(t + " (live)") or (same and same["ly"]) or porta.get(key(t), "")
    items.append(dict(t=t+" (live)",a="Iossa & Cantàmmo a Gesù!",s="live",l=same["l"] if same else "IT",th=list(same["th"]) if same else [],yt="",sp="",ly=ly,u=0,fid=key(t)+"-live"))
# senza file di studio: restano solo nella sezione Live
items = [x for x in items if not (x["s"] != "live" and x["t"] in ("Vai, vai", "Shalom Lakh Miryam"))]
# musical nell'ordine della storia, come nel disco
TRACKS = {"jtg": ["My Lighthouse","Red","Lost Then Found","I Choose You","I See You","Learning Love","Tomorrow Needs You","Trust In Me","Come to My Table","As My Body Breaks","Do You Want to Be Healed?","Born to You","Jesus The Great I AM"],
          "msh": ["Ti Adoriamo Cristo","La Pasqua Dell'Agnello","Getsemani","Sia Crocifisso","Anima Christi","Patibulum","Prima Caduta","La fede di Maria","O Nazareno","Ecco Il Mio Servo","Seconda Caduta","Il Canto Delle Donne Piangenti","Terza Caduta","Quest'Uomo Chi è","Dolce Il Chiodo","Gesù Gesù Yeshua","O Rex Iudaeorum","Tutto è Compiuto","Deposizione","M' Shalem","Benedizione"],
          "ral": ["Voce di uno","Rallégrati, piena di grazia","Benedetta tu fra le donne","Lo chiamerai Gesù","Ho fede in Dio, ho fede in te","E tu Betlemme","Nella grotta","Vi annuncio una grande gioia","Andiamo a Betlemme","Il Bambino Gesù","Abbà è con me"]}
# Acoustic, remix, Pescador de Hombres e l'album con Don Riccardo Sansone
def dopo(fid_o_titolo, nuovo):
    i = next(n for n,x in enumerate(items) if x["s"]!="live" and fid_o_titolo in (x.get("fid"), x["t"]))
    items.insert(i+1, nuovo)
def nuovo(t,a,s,l,th,fid,ly):
    return dict(t=t,a=a,s=s,l=l,th=th.split(", ") if th else [],yt="",sp="",ly=ly,u=0,fid=fid)
dopo("mshalem-studio", nuovo("M' Shalem (Acoustic Version)","Iossa & Cantàmmo a Gesù!","cag","IT","fulfilment, cross, passion","mshalem-acoustic",saved.get("M' Shalem","")))
dopo("Andate in tutto il mondo", nuovo("Andate in tutto il mondo (Rave 4 Christ Remix)","Cantàmmo a Gesù!, Iossa & Chiara Granato","cag","IT","mission, sending, travel","andateintuttoilmondo-rave4christ",saved.get("Andate in tutto il mondo","")))
items.append(nuovo("Pescador de Hombres","Iossa & Jonatan Narváez","es","ES","calling, fisherman, discipleship","pescadordehombres",saved.get("Pescador de Hombres","")))
for t,l,th,fid in [("Duc in Altum (Ouverture)","IT","overture","ducinaltum"),("Dall'Eternità","IT","calling, identity, chosen","dalleternita"),("Voglio Perdermi in Te","IT","surrender, contemplation","voglioperdermiinte"),
        ("Sorgi e Difendimi","IT","defence, weakness, rescue","sorgiedifendimi"),("Tardi Ti Amai","IT","Saint Augustine, conversion, love","tarditiamai"),("Il Mio Tutto","IT","offering, devotion","ilmiotutto"),
        ("Spezza le Catene","IT","liberation, healing, light","spezzalecatene"),("Mi Consola il Mio Signor","IT","consolation, refuge, comfort","miconsolailmiosignor"),("Papà (feat. Roger Ryan)","NAP","father, fear, trust","papa-rogerryan"),
        ("Cambia in Grazia Anche il Dolore (Finale)","IT","finale, grace, pain","cambiaingrazia-finale")]:
    items.append(nuovo(t,"Don Riccardo Sansone & Cantàmmo a Gesù!","cam",l,th,fid,saved.get(t,"")))
order = [s for s,_ in SECTIONS]
# primi brani di Contemporary pop, in quest'ordine
FIRST = ["M' Shalem (Fulfilled in You)", "Alleluia (Praise the Lord)", "God is at Work"]
def posizione(x):
    if x["s"] in TRACKS: return TRACKS[x["s"]].index(x["t"])
    return FIRST.index(x["t"]) if x["t"] in FIRST else len(FIRST)
items.sort(key=lambda x: (order.index(x["s"]), posizione(x)))
seen = {}
for x in items:
    b = key(x["t"]) or "track"; seen[b] = seen.get(b,0)+(0 if "fid" in x else 1)
    x["id"] = x.pop("fid", None) or (b if seen[b]==1 else f"{b}-{seen[b]}")
    x["au"] = 1 if os.path.exists(f"licensing/audio/{x['id']}.mp3") else 0  # mp3 interno
    x["sel"] = SELECTED.index(x["t"])+1 if x["t"] in SELECTED else 0
os.makedirs("licensing", exist_ok=True)
json.dump({x["t"]:x["ly"] for x in items if x["ly"]}, open(store,"w",encoding="utf-8"), ensure_ascii=False, indent=0)

# durata (dagli mp3) e schede musicali (licensing/meta.json: id -> g, mood, tempo, bpm, voice)
import subprocess
META = json.load(open("licensing/meta.json", encoding="utf-8")) if os.path.exists("licensing/meta.json") else {}
for x in items:
    p = "licensing/audio/%s.mp3" % x["id"]
    if os.path.exists(p):
        d = int(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p])))
        x["dur"] = "%d:%02d" % divmod(d, 60)
    x.update(META.get(x["id"], {}))
# le versioni diverse si scrivono come sono uscite, con la dicitura tra parentesi
VERSIONI = {"tuseipreziosoaimieiocchi": "Worship Version", "vienievedi": "Extended Version", "avemaria": "Bach-Gounod", "lafededimaria": "Musical Version", "mshalem": "Musical Version"}
for x in items:
    if x["id"] in VERSIONI: x["t"] += " (%s)" % VERSIONI[x["id"]]
data = json.dumps({"items":items,"sections":SECTIONS,"intro":INTRO,"lang":LANG}, ensure_ascii=False).replace("</","<\\/")
page = open("licensing_template.html", encoding="utf-8").read().replace("__DATA__", data)
open("licensing/index.html","w",encoding="utf-8").write(page)
print("brani", len(items), "| con testo", sum(1 for x in items if x["ly"]), "| senza player", [x["t"] for x in items if not x["yt"] and not x["sp"] and not x["u"]])
print("senza testo:", [x["t"] for x in items if not x["ly"]])
