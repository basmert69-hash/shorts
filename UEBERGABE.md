# Blacksky Shorts – Übergabe für einen neuen Chat (Stand 15.12.2026)

Anrede: „Sir“, immer Deutsch, Assistent heißt „Jarvis“. Keine Kosten (nur Gratis-Pläne, vidIQ-Punkte nur für Trendabfragen).

## Start in einem neuen Chat
```
git clone https://github.com/basmert69-hash/shorts.git
pip install --break-system-packages piper-tts pillow numpy opencv-python
# Schriften: engine/fonts/* nach /usr/share/fonts/truetype/google-fonts/ (Poppins, Lora)
#            und NotoColorEmoji.ttf nach /usr/share/fonts/truetype/noto/ kopieren
# Stimmen:   engine/voices/ (de-kerstin-low, de-thorsten-low)
```
- `engine/engine.py` – Grafik, Schrift, Emoji, Musik/SFX (numpy)
- `engine/layouts.py` – Folien (hook, cta, card, stat, list, quiz)
- `engine/render.py` – Rendern 1080x1920, 30 fps, ffmpeg
- `engine/voiced*.py` – Piper-TTS-Stimme pro Folie, Musik geduckt
- `engine/content*.py` – Inhalte (lange Videos 01–15, kurze s1–s5, POV p01–p20)
- Pfade der Stimmen in voiced*.py ggf. auf `engine/voices/` anpassen.
- Neue Videos: Männerstimme Thorsten. Bessere Stimme (thorsten-high) braucht Freischaltung von huggingface.co (claude.ai im Browser → Einstellungen → Funktionen).

## Plan (1 Video pro Tag und Plattform)
- Claude 18:00 Uhr: bis 02.01. lange Videos/Weihnachts-POVs (YouTube über Windsor.ai, TikTok über vidIQ); 03.–22.01. POV p16, p17, p01–p15, p18–p20 (beides über vidIQ).
- ChatGPT 21:00 Uhr: Rätsel-Animationen (Ordner `chatgpt/`), 16.12.–14.01., mit KI-Kennzeichnung. Nie anfassen.
- vidIQ: max. 3 YouTube-Uploads/Tag fürs ganze Konto (Reset 9:00). ChatGPT 1 (09:05), Claude max. 2 (09:23).

## Konten
- YouTube „Blacksky“: UC-4z31awL3x68JyNfrblPsg (vidIQ), Windsor youtube Account 205125
- TikTok „Blacksky“: vidIQ _0004BAvOywTnCAbquMTl81M4tLNMWXf2azA; Windsor tiktok_organic _000qweJjpCB9ZwdaK_BtwEB0JIcoGsgru6x (nur Lesen)

## Geplante Aufgaben (laufen unabhängig vom Chat)
- trig_01CoStQXtk2NQCgzW1foChuV – täglicher YouTube-Upload (Windsor) + Bericht mit „Für ChatGPT“-Block, bis 02.01.
- trig_014LGDcXbF9YZ2R52UQj3k7B – tägliche Auswertung, TikTok-Check, Trends (bis 22.01.)
- trig_017fBCvRjsg8cMQx9YvnoLAm – YouTube-Uploads der POV-Videos p01–p20 (vidIQ), schaltet sich danach ab
- trig_0164nG1Cc36gawovsMRH9wFe – montags Monetarisierungs-Check
- 18.12. Erinnerung: Dezember-Video auswerten, ggf. „Der traurige Sound meines Dezember-Budgets“ bauen

## Docs
- Fehlerprotokoll & Learnings: https://claude.ai/artifact/3ehtK6ViTQG6AAewCoQQFL
- Posting-Plan: https://claude.ai/artifact/1Rt86C14FHdBVFewYMq7Ya

## Bereits verwendete Themen (nicht doppelt machen)
Wichtel, Last-Minute-Geschenke, Oma an Weihnachten, Weihnachtsfeier-Ausreden, Onkel/Job, Brief an Weihnachtsmann, „nur ein kleines Essen“, Weihnachtsquiz, Wunschzettel früher/heute, Monopoly, Wrapped, Silvester-Typen, Best Case 2027, „nichts geschafft“, 2026 in 12 Monaten, Locked in, Bring back 2016, GTA 6, Dezember-Sound, nur noch eine Folge, Essen zu Hause, Wir müssen reden, Amt, Wecker, Gameboy früher, Partnerarbeit, bin gleich da, Papa Abkürzung, nur Milch, Oma-Sprachnachricht, 1 % Akku, Gruppenarbeit, früh schlafen, voller Name, Neujahr neues Ich, Sport-Vorsatz, WLAN weg, Lied nicht kennen, Wir schauen mal.

## Learnings
- Kurze 6–15-s-Loops mit Frage am Ende laufen laut Trends am besten.
- vidIQ: Veröffentlichen braucht ggf. YouTube-Bestätigung (Link an Sir schicken, nie selbst öffnen).
- Bereits hochgeladene YouTube-Videos lassen sich nur mit Credits umplanen → erst kurz vor Bedarf hochladen.
- TikTok über Windsor lehnt GitHub-Links ab → TikTok immer über vidIQ.
