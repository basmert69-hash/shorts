from layouts import *
from content import T

VIDEOS2 = []
def V(vid, title, th, slides, vo, caption, tags):
    VIDEOS2.append(dict(id=vid, title=title, theme=th, slides=slides, vo=vo, caption=caption, tags=tags))

# S1 ---------------------------------------------------------------
th = T("#7B0F1A", "#2E0A10", ["#FF3B3B", "#FFD36E", "#1FA35C"], "#1FA35C", "#FFD36E", label="POV", mood="funny", key=5, bpm=112, seed=31)
V("s1_oma_essen", "POV: Heiligabend bei Oma", th, [
    hook(th, "POV: Heiligabend *bei Oma*", "👵"),
    hook(th, "„Kind, iss doch *was!*“", "🍽️", sub="nach dem 4. Teller", sfx="pop"),
    hook(th, "„Du bist so *dünn* geworden.“", "😭", sfx="boom"),
], ["POV: Heiligabend bei Oma.", "Kind, iss doch was! Nach dem vierten Teller, Bro.", "Du bist so dünn geworden. Ich kann nicht mehr."],
  "Jede Oma an Weihnachten 😭🍽️ Markier jemanden, dessen Oma genau so ist", ["#weihnachten", "#oma", "#familie", "#pov", "#relatable", "#comedy"])

# S2 ---------------------------------------------------------------
th = T("#1A1A2E", "#3B2A4D", ["#F9A826", "#8E5BFF", "#FF6B6B"], "#F9A826", "#FFC861", on_accent="#1A1A2E", label="POV", particles="snow", mood="funny", key=3, bpm=108, seed=32)
V("s2_onkel_beruf", "Wenn der Onkel nach dem Job fragt", th, [
    hook(th, "Onkel an Weihnachten: „Und, was machst du *jetzt so?*“", "🧔"),
    hook(th, "Ich, seit 3 Jahren *„was mit Medien“*:", "😶", sfx="boom"),
], ["Onkel an Weihnachten: Und, was machst du jetzt so?", "Ich, seit drei Jahren was mit Medien. Bruh."],
  "Jedes Jahr dieselbe Frage 😶 Was antwortet ihr eurem Onkel?", ["#weihnachten", "#familie", "#onkel", "#pov", "#relatable", "#comedy"])

# S3 ---------------------------------------------------------------
th = T("#0B3D2E", "#062019", ["#1FA35C", "#FFD36E", "#FF3B3B"], "#C8102E", "#FFD36E", label="Mama an Weihnachten", mood="funny", key=0, bpm=110, seed=33)
V("s3_mama_kleines_essen", "Mama: „Nur ein kleines Essen“", th, [
    hook(th, "Mama: „Wir machen dieses Jahr nur ein *kleines Essen*.“", "🤏"),
    stat(th, "7 Gänge", "3 Soßen. 14 Leute. *Tante Gabi bringt noch Salat mit.*", sfx="boom", emoji="🍗"),
], ["Mama: Wir machen dieses Jahr nur ein kleines Essen.", "Sieben Gänge, drei Soßen, vierzehn Leute. Und Tante Gabi bringt noch Salat mit. Klar."],
  "„Nur ein kleines Essen“ 🤏😂 Wie viele Gänge gibt's bei euch?", ["#weihnachten", "#mama", "#weihnachtsessen", "#familie", "#relatable", "#comedy"])

# S4 ---------------------------------------------------------------
th = T("#FC466B", "#3F5EFB", ["#FFE259", "#00F5D4", "#FF9CEE"], "#3F5EFB", "#FFE259", label="Früher vs. heute", particles="sparkle", mood="funny", key=6, bpm=104, seed=34)
V("s4_wunschzettel_frueher", "Wunschzettel: Kinder heute vs. ich als Kind", th, [
    hook(th, "Kinder heute: Wunschzettel als *Amazon-Link*", "📱"),
    hook(th, "Ich als Kind: Spielzeug-Katalog mit *400 Kreuzchen*", "📖", sfx="pop"),
], ["Kinder heute: Wunschzettel als Amazon-Link.", "Ich als Kind: der Spielzeugkatalog mit vierhundert Kreuzchen. Pure Nostalgie."],
  "Wer hat auch den ganzen Katalog angekreuzt? 📖✍️", ["#weihnachten", "#kindheit", "#nostalgie", "#früherwaralles", "#relatable", "#comedy"])

# S5 ---------------------------------------------------------------
th = T("#11998E", "#0B3D3A", ["#38EF7D", "#FFD36E", "#FF6B6B"], "#E63946", "#FFE066", label="Spieleabend", mood="funny", key=4, bpm=116, seed=35)
V("s5_monopoly", "Familie spielt Monopoly an Weihnachten", th, [
    hook(th, "Familie spielt Monopoly an Weihnachten", "🎲"),
    stat(th, "Minute 1", "*Weihnachtsfrieden.*", sfx="pop", emoji="😇"),
    stat(th, "Minute 40", "Niemand redet mehr mit *Papa.*", sfx="boom", emoji="💀"),
], ["Familie spielt Monopoly an Weihnachten.", "Minute eins: Weihnachtsfrieden.", "Minute vierzig: Niemand redet mehr mit Papa."],
  "Monopoly an Weihnachten = Familienkrise 🎲💀 Wer ist bei euch der Papa?", ["#weihnachten", "#monopoly", "#familie", "#spieleabend", "#relatable", "#comedy"])
