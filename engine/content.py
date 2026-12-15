from layouts import *

def T(bg1, bg2, blobs, accent, accent2, on_accent="#FFFFFF", card="#FFFFFF", ct="#1F1A24", ct2="#4A4352",
      particles="snow", mood="festive", key=0, bpm=96, label=None, seed=1):
    return dict(bg1=bg1, bg2=bg2, blobs=blobs, accent=accent, accent2=accent2, on_accent=on_accent, card=card,
                card_text=ct, card_text2=ct2, particles=particles, mood=mood, key=key, bpm=bpm, label=label, seed=seed)

VIDEOS = []
def V(vid, title, th, slides, caption, tags, trend):
    VIDEOS.append(dict(id=vid, title=title, theme=th, slides=slides, caption=caption, tags=tags, trend=trend))

# 01 ---------------------------------------------------------------
th = T("#1DB954", "#0B3D2E", ["#1ED760", "#B9F", "#0FA"], "#111111", "#C6FF6B", label="Mein 2026 Wrapped", particles="sparkle", mood="funny", key=2, bpm=104, seed=11)
V("01_wrapped_ehrlich", "Mein 2026 Wrapped – aber ehrlich", th, [
    hook(th, "Mein *2026 Wrapped*", "🎁", sub="aber ehrlich"),
    stat(th, "4.812\u00a0h", "Bildschirmzeit. Davon 4.700\u00a0h: *„nur kurz“* aufs Handy geschaut."),
    stat(th, "37×", "„Ab Montag mach ich Sport“ gesagt."),
    stat(th, "0×", "tatsächlich mit Sport angefangen."),
    stat(th, "Top 0,1 %", "der Leute, die *„bin gleich da“* schreiben und noch zu Hause sind."),
    stat(th, "Top-Genre", "*Montagsmüdigkeit* (Extended Version)"),
    cta(th, "Was steht in *deinem* ehrlichen Wrapped?", "👇", sub="Ab in die Kommentare"),
], "Hand aufs Herz: Wie sieht DEIN ehrliches 2026 Wrapped aus? 😅",
   ["#wrapped", "#spotifywrapped2026", "#2026recap", "#jahresrückblick", "#relatable", "#fyp"], "Spotify Wrapped / Jahresrückblick")

# 02 ---------------------------------------------------------------
th = T("#2B1055", "#7597DE", ["#FF7EB3", "#7AF", "#FFD36E"], "#FF4F8B", "#FFD36E", label="Mein 2026 in 12 Monaten", particles="sparkle", mood="chill", key=-2, bpm=88, seed=12)
months = [("Januar", "Neues Jahr, neues Ich. *(3 Tage lang)*"), ("Februar", "Fitnessstudio-Vertrag läuft. *Ich nicht.*"),
          ("März", "Frühjahrsputz = *eine* Schublade."), ("April", "Wetter: *ja.*"),
          ("Mai", "Jeder Feiertag ein *Brückentag-Masterplan.*"), ("Juni", "Draußen 34 Grad. Ich: *drinnen.*"),
          ("Juli", "Urlaub! Und 1 Woche *Koffer-Panik.*"), ("August", "Sonnenbrand an Stellen, *die ich nicht kannte.*"),
          ("September", "„Ab jetzt wird's *produktiv.*“"), ("Oktober", "Kürbis. *Alles* Kürbis."),
          ("November", "Lebkuchen im Supermarkt *seit August.*"), ("Dezember", "Ich schau dieses Video. *Hi!*")]
V("02_2026_in_12_monaten", "Mein 2026 in 12 Monaten (ehrlich)", th,
  [hook(th, "Ein *zufälliger Tag* aus jedem Monat 2026", "📅", sub="ehrliche Version")] +
  [card(th, m, b, dur=2.0) for m, b in months] +
  [cta(th, "Welcher Monat war *dein* Highlight?", "👇")],
  "Ein random Tag aus jedem Monat – wer erkennt sich wieder? 😂 Welcher Monat war deiner?",
  ["#2026recap", "#randomdayin", "#jahresrückblick", "#relatable", "#comedy", "#fyp"], "„A random day in“ Monats-Recap")

# 03 ---------------------------------------------------------------
th = T("#1A1A2E", "#3B2A4D", ["#F9A826", "#8E5BFF", "#FF6B6B"], "#F9A826", "#FFC861", on_accent="#1A1A2E", label="Dezember-Abend", mood="chill", key=3, bpm=84, seed=13)
V("03_alle_feiern_ausser_mir", "In dieser Stadt gehen alle feiern – außer mir", th, [
    hook(th, "In dieser Stadt gehen alle auf die *Weihnachtsfeier …*", "🎉", dur=2.6),
    hook(th, "… außer mir.", "🛋️", dur=2.2, sfx="boom"),
    card(th, "Mein Abend", "Decke. Tee. Kerze. *Erledigt.*", emoji="🕯️"),
    card(th, "Glühwein?", "Heute aus der Tasse – *auf meiner Couch.*", emoji="☕"),
    card(th, "Dresscode", "Jogginghose. *Festlich kariert.*", emoji="👖"),
    card(th, "Small Talk", "Nur mit meiner Katze. *Sie hört wenigstens zu.*", emoji="🐈"),
    card(th, "Ehrlich?", "Bestes Event des Jahres. *Keine Warteschlange.*", emoji="✨"),
    cta(th, "*Team Couch* oder *Team Party?*", "👇"),
], "Während alle feiern gehen… ich so: 🛋️🕯️ Team Couch oder Team Party?",
   ["#everybodygoesoutpartyingexceptme", "#weihnachtsfeier", "#cozy", "#introvert", "#dezember", "#fyp"], "„In this town everybody goes out partying except me“")

# 04 ---------------------------------------------------------------
th = T("#0F2027", "#2C5364", ["#FFD700", "#00E5A0", "#FF5E62"], "#FFD700", "#FFE066", on_accent="#0F2027", label="Dezember-Shopping", particles="sparkle", mood="funny", key=0, bpm=108, seed=14)
V("04_cha_ching_dezember", "Wie mein Leben im Dezember klingt", th, [
    hook(th, "Wie mein Leben klingt, wenn ich im Dezember *das Haus verlasse*", "🔊", sub="Ton an!"),
    stat(th, "4,50 €", "Glühwein. *Der dritte.*", sfx="kaching", emoji="🍷"),
    stat(th, "39,99 €", "Geschenk für Mama.", sfx="kaching", emoji="🎁"),
    stat(th, "59,99 €", "Geschenk für mich. *Hab ich mir verdient.*", sfx="kaching", emoji="🛍️"),
    stat(th, "7,99 €", "Geschenkpapier, weil ich's *schon wieder* vergessen hab.", sfx="kaching", emoji="🎀"),
    stat(th, "28,90 €", "Raclette-Käse für 2 Personen. *Gegessen von 1.*", sfx="kaching", emoji="🧀"),
    stat(th, "Kontostand", "*Besinnlich leer.*", sfx="boom", emoji="💸"),
    cta(th, "Was ist *dein* Cha-Ching-Moment im Dezember?", "👇"),
], "Cha-ching 💸 So klingt mein Dezember. Was ist euer teuerster „nur kurz“-Kauf?",
   ["#howmylifesounds", "#chaching", "#weihnachtsshopping", "#dezember", "#comedy", "#fyp"], "„How my life sounds when I leave the house“")

# 05 ---------------------------------------------------------------
th = T("#7B0F1A", "#2E0A10", ["#FF3B3B", "#1FA35C", "#FFD36E"], "#1FA35C", "#FFD36E", label="Wichtel-Notfall", mood="festive", key=5, bpm=100, seed=15)
ideas = [("Schnee-Engel im Mehl", "Wichtel aufs Backblech legen, Mehl drumherum streuen. *Fertig.*", "❄️"),
         ("Marshmallow-Bad", "Tasse + Mini-Marshmallows = *Wellness-Tag* für den Wichtel.", "☕"),
         ("Abseilen", "Mit Klopapier vom Regal *abseilen* lassen.", "🧻"),
         ("Spiegel-Botschaft", "„Guten Morgen!“ mit Zahnpasta auf den Spiegel. *Abwaschbar!*", "🪥"),
         ("Erwischt!", "Unter ein Glas setzen. Zettel dazu: *„Hab nur genascht …“*", "🍪")]
V("05_wichtel_ideen", "5 Wichtel-Ideen für heute Nacht", th,
  [hook(th, "*5 Wichtel-Ideen*, wenn du's heute Nacht vergessen hast", "🧝", sub="in 2 Minuten machbar")] +
  [card(th, t, b, num=i + 1, emoji=e) for i, (t, b, e) in enumerate(ideas)] +
  [cta(th, "*Speichern* für morgen Nacht!", "🔖", sub="und Eltern-Freunde markieren")],
  "Wichtel vergessen? 😅 5 Ideen, die in 2 Minuten fertig sind. Speichern für später! 🧝",
  ["#elfontheshelf", "#wichtel", "#wichteltür", "#weihnachten", "#mamalife", "#fyp"], "Elf on the Shelf / Wichtel")

# 06 ---------------------------------------------------------------
th = T("#8E1B1B", "#3A0B0B", ["#FF5A5A", "#FFC861", "#FF9E9E"], "#B3261E", "#FFD36E", label="Brief an den Weihnachtsmann", mood="festive", key=-3, bpm=92, seed=16)
V("06_lieber_weihnachtsmann", "Mein Brief an den Weihnachtsmann 2026", th,
  [hook(th, "Mein Brief an den *Weihnachtsmann* 2026", "✉️")] +
  buildlist(th, "Lieber Weihnachtsmann,", [
      "dieses Jahr war ich … größtenteils brav. *Okay, manchmal.*",
      "Ich wünsche mir: *8 Stunden Schlaf.*",
      "Einen Handy-Akku, der *den Tag überlebt.*",
      "Leute, die ihre *Sprachnachrichten (4:37)* zusammenfassen.",
      "Und dass Montag *optional* wird.",
      "Danke! PS: Die Kekse hat *der Hund* gegessen.",
  ], style="letter", item_sfx="pop") +
  [cta(th, "Was steht auf *deinem* Wunschzettel?", "👇")],
  "Lieber Weihnachtsmann… 🎅 Was steht auf euren Wunschzetteln? Ehrliche Antworten only.",
  ["#dearsanta", "#wunschzettel", "#weihnachtsmann", "#weihnachten", "#relatable", "#fyp"], "„Dear Santa“-Posts")

# 07 ---------------------------------------------------------------
th = T("#0B3D2E", "#062019", ["#1FA35C", "#FFD36E", "#FF3B3B"], "#C8102E", "#FFD36E", mood="festive", key=2, bpm=104, seed=17)
qs = [("Aus welchem Land stammt der geschmückte Weihnachtsbaum?", ["Schweden", "Deutschland", "USA"], 1),
      ("Wie viele Rentiere hat der Weihnachtsmann – ohne Rudolph?", ["6", "8", "12"], 1),
      ("An welchem Tag ist in Deutschland Nikolaus?", ["1. Dezember", "6. Dezember", "24. Dezember"], 1),
      ("Welches Land schenkt London jedes Jahr den Baum am Trafalgar Square?", ["Norwegen", "Dänemark", "Finnland"], 0),
      ("„Stille Nacht“ wurde 1818 zum ersten Mal gesungen – wo?", ["Deutschland", "Schweiz", "Österreich"], 2)]
sl = [hook(th, "Nur wenige schaffen *5\u00a0von\u00a05*", "🎄", sub="Weihnachts-Quiz")]
for i, (q, o, c) in enumerate(qs):
    sl += quiz(th, i + 1, 5, q, o, c)
sl += [cta(th, "Wie viele *Punkte* hattest du?", "👇", sub="Ehrlich bleiben!")]
V("07_weihnachts_quiz", "Weihnachts-Quiz: Schaffst du 5 von 5?", th, sl,
  "Weihnachts-Quiz 🎄 Wie viele hattet ihr richtig? Lügen gilt nicht 😏",
  ["#quiz", "#weihnachtsquiz", "#allgemeinwissen", "#weihnachten", "#challenge", "#fyp"], "Interaktive Quiz-Shorts (Kommentar-Boost)")

# 08 ---------------------------------------------------------------
th = T("#3A1C71", "#D76D77", ["#FFAF7B", "#FF6FD8", "#7AF"], "#3A1C71", "#FFE29A", label="Geschenk-Notfall", particles="sparkle", mood="festive", key=7, bpm=100, seed=18)
gifts = [("Erlebnis-Gutschein", "Selbst gemacht: *„1× Kochabend mit mir“.* Persönlicher als jeder Laden-Gutschein.", "🎟️"),
         ("Foto-Collage", "10 gemeinsame Fotos am *Drogerie-Automaten* drucken. 15 Minuten.", "📸"),
         ("Glas mit 52 Zetteln", "Ein Grund pro Woche, *warum du die Person magst.*", "🫙"),
         ("Lieblingssnack-Box", "Die 5 Lieblingssnacks + Schleife = *Volltreffer.*", "🍫"),
         ("Pflanze mit Namen", "Grüne Pflanze + Schild: *„Das ist Günther.“*", "🪴")]
V("08_last_minute_geschenke", "5 Last-Minute-Geschenke, die nicht so aussehen", th,
  [hook(th, "Geschenk vergessen? *5 Ideen*, die nicht nach Last-Minute aussehen", "🎁")] +
  [card(th, t, b, num=i + 1, emoji=e) for i, (t, b, e) in enumerate(gifts)] +
  [cta(th, "*Speichern* & die Person markieren, die das braucht", "🔖")],
  "Noch kein Geschenk? 😬 Diese 5 Ideen retten dich – und keiner merkt's. Speichern!",
  ["#lastminutegeschenk", "#geschenkideen", "#weihnachtsgeschenke", "#lifehack", "#weihnachten", "#fyp"], "Geschenk-Lifehacks (Weihnachts-Countdown)")

# 09 ---------------------------------------------------------------
th = T("#0A0F2C", "#1B1464", ["#FF2E63", "#08D9D6", "#FFD36E"], "#FF2E63", "#08D9D6", label="Silvester 2026", particles="sparkle", mood="funny", key=-1, bpm=110, seed=19)
types = [("Der Raclette-Profi", "Seit 18 Uhr am Pfännchen. *Gibt nicht auf.*", "🧀"),
         ("„Ich bleib wach bis 12“", "Schläft um *23:41 Uhr* auf der Couch.", "😴"),
         ("Der Vorsatz-Planer", "14 Vorsätze. *Notizen-App voll.*", "📝"),
         ("Der Dinner-for-One-Fan", "Kann *jede Zeile* mitsprechen.", "🍷"),
         ("Der Hunde-Beruhiger", "Verbringt die Nacht *im Bad* mit Bello.", "🐕")]
V("09_silvester_typen", "Welcher Silvester-Typ bist du?", th,
  [hook(th, "Welcher *Silvester-Typ* bist du?", "🎆")] +
  [card(th, t, b, num=i + 1, emoji=e) for i, (t, b, e) in enumerate(types)] +
  [cta(th, "Welche *Nummer* bist du?", "👇", sub="Kommentier sie!")],
  "Welcher Silvester-Typ bist du? 🎆 Ich bin eindeutig Nummer 2 😴",
  ["#silvester", "#silvester2026", "#neujahr", "#welchertypbistdu", "#relatable", "#fyp"], "„Which one are you“-Formate / Silvester")

# 10 ---------------------------------------------------------------
th = T("#FF5F6D", "#5B247A", ["#FFC371", "#FF9CEE", "#7AF"], "#5B247A", "#FFE29A", label="Wichtiger als GTA 6", particles="sparkle", mood="chill", key=1, bpm=90, seed=20)
V("10_wichtiger_als_gta6", "Worauf ich mich mehr freue als auf GTA 6", th,
  [hook(th, "Dinge, auf die ich mich *mehr freue* als auf GTA 6", "🎮")] +
  buildlist(th, "Meine Liste:", [
      "24. bis 26. Dezember: *3 Tage essen,* null Termine",
      "„Zwischen den Jahren“ – *kein Wochentag existiert*",
      "*Reste-Raclette* am 27.",
      "Der erste *Spaziergang im Schnee* (falls er kommt)",
      "Am 2. Januar so tun, als wär ich *ein neuer Mensch*",
  ], style="rank", item_sfx="pop") +
  [cta(th, "Was steht auf *deiner* Liste?", "👇")],
  "Sorry GTA 6, aber DAS hier ist der wahre Hype 🎄 Was steht bei euch auf der Liste?",
  ["#gta6", "#girlversionofgta6", "#zwischendenjahren", "#weihnachten", "#cozy", "#fyp"], "„Girl version of GTA 6“")

# 11 ---------------------------------------------------------------
th = T("#141E30", "#243B55", ["#B993D6", "#8CA6DB", "#FFD6A5"], "#B993D6", "#FFD6A5", on_accent="#141E30", label="2027", particles="sparkle", mood="emo", key=0, bpm=72, seed=21)
V("11_best_case_2027", "2027 – das Szenario des besten Falls", th, [
    hook(th, "2027 – das *Szenario des besten Falls*", "✨"),
    stat(th, "01", "Du schläfst *endlich genug.*", sfx="ding"),
    stat(th, "02", "Das Geld reicht – *und es bleibt sogar was übrig.*", sfx="ding"),
    stat(th, "03", "Die richtigen Leute bleiben. *Die falschen gehen von selbst.*", sfx="ding"),
    stat(th, "04", "Du bist stolz auf dich. *Nicht irgendwann – nächstes Jahr.*", sfx="ding"),
    hook(th, "Wenn du das liest: *Das ist dein Zeichen.*", "🌟", dur=3.0, sfx="ding"),
    cta(th, "Schreib *„Meins“*, um es zu claimen", "🤍"),
], "Das ist dein Zeichen für 2027 ✨ Schreib „Meins“, wenn du's annimmst.",
   ["#scenarioofthebestcase", "#2027", "#manifestation", "#neujahr", "#motivation", "#fyp"], "„Scenario of the best case“ (SNL)")

# 12 ---------------------------------------------------------------
th = T("#000000", "#1C1C1C", ["#00FF87", "#60EFFF", "#333"], "#00FF87", "#00FF87", on_accent="#000000", label="Locked in", particles=None, mood="funny", key=-4, bpm=112, seed=22)
V("12_locked_in_reset", "Alle in Weihnachtsstimmung – ich: locked in", th,
  [hook(th, "Alle: schon in *Weihnachtsstimmung.*", "🎄", dur=2.4),
   hook(th, "Ich: der Einzige, der *locked in* ist.", "🔒", dur=2.4, sfx="boom")] +
  buildlist(th, "*2-Wochen-Reset* vor 2027:", [
      "Jeden Tag *10 Minuten* aufräumen",
      "*1 Buch* statt 1 Serienstaffel",
      "Handy weg um *22 Uhr*",
      "*6.000 Schritte* am Tag – auch auf dem Weihnachtsmarkt",
      "*3 Ziele* für 2027 aufschreiben. Nur 3.",
  ], style="check") +
  [cta(th, "Wer zieht mit? Schreib *„locked in“*", "👇")],
  "Während alle schon im Feiertagsmodus sind… 🔒 Wer macht den 2-Wochen-Reset mit?",
  ["#lockedin", "#imtheonlyonelockedin", "#reset", "#motivation", "#2027", "#fyp"], "„I'm the only one locked in“")

# 13 ---------------------------------------------------------------
th = T("#11998E", "#0B3D3A", ["#38EF7D", "#FFD36E", "#FF6B6B"], "#E63946", "#FFE066", label="Weihnachtsfeier-Exit", mood="funny", key=4, bpm=106, seed=23)
ex = ["„Mein Raclette-Käse muss noch *atmen.*“",
      "„Ich hab dem Wichtel versprochen, *um 21 Uhr* zu Hause zu sein.“",
      "„Mein Hund hat heute Geburtstag. *Glaube ich.*“",
      "„Ich muss noch Geschenke verpacken. *Seit 2019.*“",
      "„Mein Akku ist bei 12 %. *Ich auch.*“"]
V("13_ausreden_weihnachtsfeier", "Ausreden, um früher von der Weihnachtsfeier zu gehen", th,
  [hook(th, "Ausreden, um *früher* von der Weihnachtsfeier zu gehen", "🏃")] +
  [card(th, e, num=i + 1) for i, e in enumerate(ex)] +
  [cta(th, "Welche Ausrede *nutzt du?*", "👇", sub="Kollegen markieren")],
  "Für alle, die um 21 Uhr schon im Schlafanzug sein wollen 🏃‍♂️ Welche Ausrede nehmt ihr?",
  ["#weihnachtsfeier", "#ausreden", "#büro", "#arbeit", "#comedy", "#fyp"], "Humorvolle Feiertags-Formate / Ausreden")

# 14 ---------------------------------------------------------------
th = T("#FC466B", "#3F5EFB", ["#FFE259", "#00F5D4", "#FF9CEE"], "#3F5EFB", "#FFE259", label="Bring back 2016", particles="sparkle", mood="funny", key=6, bpm=104, seed=24)
items = [("Mannequin Challenge", "Ganze Schulklassen, *eingefroren.*", "🧍"),
         ("Pokémon Go", "Parks voller Leute, *um Mitternacht.*", "📱"),
         ("Hunde-Filter", "Auf *jedem einzelnen* Foto.", "🐶"),
         ("Bottle Flip", "In *jeder* Pause. Jeder Flasche.", "🍼"),
         ("Musical.ly", "Bevor es *TikTok* hieß.", "🎵")]
V("14_bring_back_2016", "Dinge aus 2016, die zurückkommen müssen", th,
  [hook(th, "Dinge aus *2016*, die zurückkommen müssen", "📼", sub="#2026isthenew2016")] +
  [card(th, t, b, num=i + 1, emoji=e) for i, (t, b, e) in enumerate(items)] +
  [cta(th, "Was *fehlt* auf der Liste?", "👇")],
  "2026 war das neue 2016 – was soll 2027 unbedingt zurückkommen? 📼",
  ["#2016", "#bringback2016", "#nostalgie", "#throwback", "#2026recap", "#fyp"], "„2026 is the new 2016“ / Nostalgie")

# 15 ---------------------------------------------------------------
th = T("#0F0C29", "#302B63", ["#FFAFBD", "#C9FFBF", "#8CA6DB"], "#FFAFBD", "#FFD6E0", on_accent="#0F0C29", particles="snow", mood="emo", key=-2, bpm=70, seed=25)
V("15_nichts_geschafft", "„Ich hab 2026 nichts geschafft“ – doch.", th, [
    hook(th, "„Ich hab dieses Jahr *nichts geschafft.*“", "🌙", dur=3.0),
    hook(th, "Doch. *Hast du.*", None, dur=1.8, sfx="ding"),
    stat(th, "Du hast", "… jeden einzelnen *schweren Tag* überstanden.", sfx="ding"),
    stat(th, "Du hast", "… Dinge gelernt, die du *im Januar noch nicht wusstest.*", sfx="ding"),
    stat(th, "Du hast", "… Menschen losgelassen, *die dir nicht gutgetan haben.*", sfx="ding"),
    stat(th, "Du hast", "… weitergemacht, *obwohl es keiner gesehen hat.*", sfx="ding"),
    hook(th, "Das zählt. *Mehr als du denkst.*", "🤍", dur=3.0, sfx="ding"),
    cta(th, "Schick das jemandem, der es *heute hören muss.*", "💌"),
], "Für alle, die denken, sie hätten 2026 nichts geschafft 🤍 Schick's weiter.",
   ["#jahresrückblick", "#2026recap", "#motivation", "#selbstliebe", "#mentalhealth", "#fyp"], "Ehrliche Jahresreflexion („I haven't done much this year“)")
