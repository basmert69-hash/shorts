from content3 import th, TAG, hook, stat
VIDEOS4 = []
def add(i, vid, date, title, label, spec, vo, caption, extra):
    t = th(i, label); slides = []
    for kind, a, b, emo, fx in spec:
        slides.append(hook(t, a, emo, sub=b, sfx=fx) if kind == "h" else stat(t, a, b, sfx=fx, emoji=emo))
    VIDEOS4.append(dict(id=vid, date=date, title=title, theme=t, slides=slides, vo=vo, caption=caption, tags=extra + TAG))

add(4, "t1_iphone_android", "19.12", "iPhone-Leute vs. Android-Leute 📱", "Team iPhone vs. Android",
    [("h", "iPhone-Leute: *„Schick's mal in die Gruppe“*", None, "📱", "whoosh"),
     ("h", "Android-Leute: *„Warum ist das Video so verpixelt?“*", None, "🤖", "boom")],
    ["iPhone-Leute: Schick's mal in die Gruppe.", "Android-Leute: Warum ist das Video so verpixelt?"],
    "Team iPhone oder Team Android? 📱🤖 Schreib's in die Kommentare 👇", ["#iphone", "#android"])

add(3, "t2_gluehwein", "21.12", "POV: „Nur kurz“ auf den Weihnachtsmarkt 🎄", "Weihnachtsmarkt",
    [("h", "POV: Du gehst *„nur kurz“* auf den Weihnachtsmarkt", None, "🎄", "whoosh"),
     ("s", "47 €", "*Zwei Glühwein, eine Bratwurst und kein Pfand zurück.*", "💸", "boom")],
    ["POV: Du gehst nur kurz auf den Weihnachtsmarkt.", "Siebenundvierzig Euro. Zwei Glühwein, eine Bratwurst und kein Pfand zurück."],
    "Was zahlt ihr dieses Jahr für einen Glühwein? 🍷👇", ["#weihnachtsmarkt", "#glühwein", "#weihnachten"])

add(1, "t3_bescherung_hp", "25.12", "8:59 Uhr am 25.12.: Bescherung oder Serie? ⚡", "25. Dezember",
    [("s", "8:59 Uhr", "Mama: *„Bescherung!“*", "🎁", "pop"),
     ("h", "Ich: *Die neue Harry-Potter-Serie startet um 9.*", "Die Geschenke können warten.", "⚡", "boom")],
    ["Acht Uhr neunundfünfzig. Mama: Bescherung!", "Ich: Die neue Harry Potter Serie startet um neun. Die Geschenke können warten."],
    "Bescherung oder Hogwarts? ⚡🎁 Wer schaut heute die neue Serie? 👇", ["#harrypotter", "#weihnachten", "#serie"])
