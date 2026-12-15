from layouts import *
from content import T

VIDEOS3 = []
def V(vid, date, title, th, slides, vo, caption, tags):
    VIDEOS3.append(dict(id=vid, date=date, title=title, theme=th, slides=slides, vo=vo, caption=caption, tags=tags))

P = [  # palettes: bg1, bg2, blobs, accent, accent2, on_accent, particles, mood, key, bpm
    ("#0F2027", "#2C5364", ["#00E5A0", "#FFD700", "#7AF"], "#00E5A0", "#FFE066", "#0F2027", "sparkle", "funny", 2, 112),
    ("#3A1C71", "#D76D77", ["#FFAF7B", "#FF6FD8", "#7AF"], "#3A1C71", "#FFE29A", "#FFFFFF", "sparkle", "chill", 5, 96),
    ("#141E30", "#243B55", ["#FF6B6B", "#8CA6DB", "#FFD6A5"], "#FF6B6B", "#FFD6A5", "#FFFFFF", None, "funny", -1, 116),
    ("#11998E", "#0B3D3A", ["#38EF7D", "#FFD36E", "#FF6B6B"], "#E63946", "#FFE066", "#FFFFFF", "sparkle", "funny", 4, 108),
    ("#000000", "#1C1C1C", ["#FF2E63", "#08D9D6", "#333"], "#FF2E63", "#08D9D6", "#FFFFFF", None, "funny", -3, 120),
    ("#FC466B", "#3F5EFB", ["#FFE259", "#00F5D4", "#FF9CEE"], "#3F5EFB", "#FFE259", "#FFFFFF", "sparkle", "funny", 6, 104),
    ("#1D976C", "#093028", ["#93F9B9", "#FFD36E", "#7AF"], "#FFD36E", "#93F9B9", "#093028", "sparkle", "chill", 0, 92),
]
def th(i, label):
    b1, b2, bl, a, a2, oa, pa, mo, k, bpm = P[i % len(P)]
    return T(b1, b2, bl, a, a2, on_accent=oa, label=label, particles=pa, mood=mo, key=k, bpm=bpm, seed=40 + i)

TAG = ["#pov", "#relatable", "#comedy", "#lustig", "#alltag", "#fyp"]

def add(i, vid, date, title, label, slides_spec, vo, caption, extra_tags):
    t = th(i, label)
    slides = []
    for kind, a, b, emo, fx in slides_spec:
        if kind == "h":
            slides.append(hook(t, a, emo, sub=b, sfx=fx))
        else:
            slides.append(stat(t, a, b, sfx=fx, emoji=emo))
    V(vid, date, title, t, slides, vo, caption, extra_tags + TAG)

add(0, "p01_noch_eine_folge", "16.12", "POV: „Nur noch eine Folge“ 📺", "POV",
    [("h", "POV: Du sagst *„nur noch eine Folge“*", None, "📺", "whoosh"),
     ("s", "4:37 Uhr", "Und du weißt *nicht mehr*, wie du hier gelandet bist.", "💀", "boom")],
    ["POV: Du sagst: nur noch eine Folge.", "Vier Uhr siebenunddreißig. Und du weißt nicht mehr, wie du hier gelandet bist."],
    "Nur noch eine Folge… 📺💀 Wer kennt's?", ["#serien", "#netflix"])

add(1, "p02_essen_zuhause", "17.12", "Mama: „Wir haben Essen zu Hause“ 🍝", "Mama-Klassiker",
    [("h", "Ich: „Können wir was *bestellen?*“", None, "🍕", "whoosh"),
     ("h", "Mama: „Wir haben *Essen zu Hause*.“", None, "🙂", "pop"),
     ("h", "Das Essen zu Hause: *Nudeln mit Ketchup.*", None, "🍝", "boom")],
    ["Ich: Können wir was bestellen?", "Mama: Wir haben Essen zu Hause.", "Das Essen zu Hause: Nudeln mit Ketchup. Bruh."],
    "Jede Mama, jedes Mal 😂🍝 Was gibt's bei euch „zu Hause“?", ["#mama", "#essen"])

add(2, "p03_wir_muessen_reden", "18.12", "Wenn jemand sagt: „Wir müssen reden“ 😰", "POV",
    [("h", "Wenn jemand schreibt: *„Wir müssen reden.“*", None, "📱", "whoosh"),
     ("h", "Mein Gehirn: geht *alle Fehler seit 2009* durch", None, "🧠", "boom")],
    ["Wenn jemand schreibt: Wir müssen reden.", "Mein Gehirn: geht alle Fehler seit zweitausendneun durch."],
    "Diese drei Wörter 😰 Wer kennt das Gefühl?", ["#overthinking", "#chat"])

add(3, "p04_amt_warteschleife", "19.12", "POV: Du rufst beim Amt an ☎️", "POV",
    [("h", "POV: Du rufst *beim Amt* an", None, "☎️", "whoosh"),
     ("s", "Platz 47", "in der Warteschleife. *Die Musik kennst du jetzt auswendig.*", "🎶", "boom")],
    ["POV: Du rufst beim Amt an.", "Platz siebenundvierzig in der Warteschleife. Die Musik kennst du jetzt auswendig."],
    "Bitte bleiben Sie in der Leitung… ☎️🙃", ["#amt", "#deutschland"])

add(4, "p05_wecker", "20.12", "Wecker um 6:00 vs. ich 💀", "Jeden Morgen",
    [("s", "6:00", "Wecker klingelt.", "⏰", "pop"),
     ("s", "6:01", "„Nur noch *5 Minuten.*“", "😴", "pop"),
     ("s", "7:43", "*Panik.*", "💀", "boom")],
    ["Sechs Uhr: Wecker klingelt.", "Sechs Uhr eins: Nur noch fünf Minuten.", "Sieben Uhr dreiundvierzig: Panik."],
    "Jeden. Einzelnen. Morgen. ⏰💀", ["#morgenroutine", "#schule"])

add(5, "p06_gameboy_frueher", "21.12", "Kinder heute vs. ich als Kind 🎮", "Früher vs. heute",
    [("h", "Kinder heute: *iPad* mit 3 Jahren", None, "📱", "whoosh"),
     ("h", "Ich als Kind: Gameboy, *leere Batterien*, Licht vom Flur", None, "🎮", "pop")],
    ["Kinder heute: iPad mit drei Jahren.", "Ich als Kind: Gameboy, leere Batterien, und das Licht vom Flur. Pure Nostalgie."],
    "Wer hat auch im Flurlicht gezockt? 🎮🔦", ["#kindheit", "#nostalgie", "#früher"])

add(6, "p07_partnerarbeit", "22.12", "„Sucht euch einen Partner“ 👀", "Schule",
    [("h", "Lehrer: „Sucht euch einen *Partner*.“", None, "📚", "whoosh"),
     ("h", "Ich und mein bester Freund: *Augenkontakt in 0,1 Sekunden*", None, "👀", "boom")],
    ["Lehrer: Sucht euch einen Partner.", "Ich und mein bester Freund: Augenkontakt in null Komma eins Sekunden."],
    "Markier deinen Partner-Augenkontakt 👀😂", ["#schule", "#bestfriend"])

add(0, "p08_bin_gleich_da", "23.12", "POV: Du schreibst „bin gleich da“ 🚿", "POV",
    [("h", "POV: Du schreibst *„bin gleich da“*", None, "📱", "whoosh"),
     ("h", "Du stehst noch *unter der Dusche.*", None, "🚿", "boom")],
    ["POV: Du schreibst: bin gleich da.", "Du stehst noch unter der Dusche. Klassiker."],
    "Seid ehrlich: Wer macht das auch? 🚿😅", ["#freunde", "#zuspät"])

add(1, "p09_papa_abkuerzung", "24.12", "Papa: „Ich kenn eine Abkürzung“ 🚗", "Papa am Steuer",
    [("h", "Papa: „Ich kenn eine *Abkürzung*.“", None, "🚗", "whoosh"),
     ("s", "40 Min. später", "*Feldweg.* Kein Netz. Papa: „Gleich da.“", "🌾", "boom")],
    ["Papa: Ich kenn eine Abkürzung.", "Vierzig Minuten später: Feldweg. Kein Netz. Papa: Gleich da."],
    "Papas Abkürzungen sind ein Abenteuer 🚗🌾 Wer kennt's?", ["#papa", "#familie", "#autofahrt"])

add(2, "p10_nur_milch", "25.12", "„Ich hol nur Milch“ 🥛", "Einkaufen",
    [("h", "Ich: „Ich hol nur *schnell Milch*.“", None, "🥛", "whoosh"),
     ("s", "63,80 €", "An der Kasse. *Milch vergessen.*", "🧾", "boom")],
    ["Ich: Ich hol nur schnell Milch.", "Dreiundsechzig Euro achtzig an der Kasse. Und die Milch vergessen."],
    "Wer kennt's? 🥛🧾 Was war euer teuerster „nur kurz“-Einkauf?", ["#einkaufen", "#supermarkt"])

add(3, "p11_oma_sprachnachricht", "26.12", "Wenn Oma eine Sprachnachricht schickt 👵", "Oma",
    [("h", "Oma schickt eine *Sprachnachricht*", None, "👵", "whoosh"),
     ("h", "3:12 Min.: „Hallo? *HALLO?* Ist das an?“", None, "🎙️", "boom")],
    ["Oma schickt eine Sprachnachricht.", "Drei Minuten zwölf: Hallo? Hallo? Ist das an?"],
    "Jede Oma-Sprachnachricht 😂👵", ["#oma", "#whatsapp", "#familie"])

add(4, "p12_akku_1_prozent", "27.12", "Wenn das Handy auf 1 % ist 🔋", "Survival Mode",
    [("s", "1 %", "Akku.", "🔋", "pop"),
     ("h", "Ich: Helligkeit runter, Flugmodus, *beten.*", None, "🙏", "boom")],
    ["Ein Prozent Akku.", "Ich: Helligkeit runter, Flugmodus, beten."],
    "1 % Akku = Survival Mode 🔋🙏", ["#handy", "#akku"])

add(5, "p13_gruppenarbeit", "28.12", "Gruppenarbeit in einem Video 😤", "Gruppenarbeit",
    [("h", "*1 Person* macht alles.", None, "😤", "whoosh"),
     ("h", "3 Leute: „Sollen wir *noch was* machen?“", None, "🙃", "boom")],
    ["Gruppenarbeit: Eine Person macht alles.", "Drei Leute: Sollen wir noch was machen?"],
    "Welche Rolle bist du in der Gruppenarbeit? 😤🙃", ["#schule", "#uni", "#gruppenarbeit"])

add(6, "p14_frueh_schlafen", "29.12", "„Heute geh ich früh schlafen“ 🐙", "Nachts",
    [("h", "Ich: „Heute geh ich *früh schlafen*.“", None, "😴", "whoosh"),
     ("s", "2:14 Uhr", "Ich: schaue Videos über *Tiefseefische*.", "🐙", "boom")],
    ["Ich: Heute geh ich früh schlafen.", "Zwei Uhr vierzehn: Ich schaue Videos über Tiefseefische."],
    "Wie spät ist es bei euch gerade? 🐙😴", ["#nachts", "#schlaf"])

add(0, "p15_name_im_anderen_raum", "30.12", "Wenn Mama deinen vollen Namen ruft 😳", "POV",
    [("h", "POV: Mama ruft deinen *vollen Namen*", None, "📢", "whoosh"),
     ("h", "Du sofort: *Was hab ich gemacht?*", None, "😳", "boom")],
    ["POV: Mama ruft deinen vollen Namen.", "Du sofort: Was hab ich gemacht?"],
    "Der volle Name = Gefahr 😳", ["#mama", "#familie"])

add(1, "p16_neujahr_neues_ich", "01.01", "Neujahr: neues Ich (für 1 Minute) ✨", "Neujahr",
    [("s", "00:01", "*Neues Jahr, neues Ich.*", "✨", "pop"),
     ("s", "00:02", "Ich: esse *Raclette-Reste* auf der Couch.", "🧀", "boom")],
    ["Null Uhr eins: Neues Jahr, neues Ich.", "Null Uhr zwei: Ich esse Raclette-Reste auf der Couch."],
    "Frohes neues Jahr! ✨🧀 Wie lange hielt euer neues Ich?", ["#neujahr", "#2027", "#silvester"])

add(2, "p17_vorsatz_sport", "02.01", "Vorsatz: Jeden Tag Sport 🏋️", "Vorsätze 2027",
    [("h", "Vorsatz 2027: *Jeden Tag Sport.*", None, "🏋️", "whoosh"),
     ("s", "2. Januar", "Ich: *Couch.* Aber mit Sportsocken.", "🛋️", "boom")],
    ["Vorsatz zweitausendsiebenundzwanzig: Jeden Tag Sport.", "Zweiter Januar: Couch. Aber mit Sportsocken."],
    "Wie läuft's mit euren Vorsätzen? 🏋️🛋️", ["#vorsätze", "#2027", "#neujahr"])

add(3, "p18_wlan_weg", "03.01", "Wenn das WLAN ausfällt 📶", "Familie",
    [("h", "Das *WLAN* fällt aus.", None, "📶", "whoosh"),
     ("h", "Plötzlich trifft sich die *ganze Familie* im Wohnzimmer.", None, "🏠", "boom")],
    ["Das WLAN fällt aus.", "Plötzlich trifft sich die ganze Familie im Wohnzimmer. Wer seid ihr?"],
    "Das WLAN bringt Familien zusammen 📶😂", ["#familie", "#wlan"])

add(4, "p19_lied_nicht_kennen", "04.01", "Wenn alle das Lied kennen außer du 🎤", "POV",
    [("h", "POV: Alle singen das Lied *mit*", None, "🎤", "whoosh"),
     ("h", "Ich: bewege nur *den Mund.*", None, "😶", "boom")],
    ["POV: Alle singen das Lied mit.", "Ich: bewege nur den Mund."],
    "Playback-Profi seit Jahren 😶🎤", ["#party", "#musik"])

add(5, "p20_wir_schauen_mal", "05.01", "Mama: „Wir schauen mal“ 🙂", "Mama-Übersetzer",
    [("h", "Mama: „Wir *schauen mal*.“", None, "🙂", "whoosh"),
     ("h", "Übersetzung: *Nein.*", None, "🚫", "boom")],
    ["Mama: Wir schauen mal.", "Übersetzung: Nein."],
    "Mama-Übersetzer 101 🙂🚫 Welche Sätze kennt ihr noch?", ["#mama", "#familie"])
