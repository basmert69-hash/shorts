# Blacksky Shorts – Übergabe für einen neuen Chat (Stand 15.12.2026, 23:30)

Anrede: „Sir“, immer Deutsch, Assistent heißt „Jarvis“. Keine Kosten (nur Gratis-Pläne; vidIQ-Gratis-Punkte nur für Trendabfragen, Auffüllung 15.01.).

## Arbeitsteilung (seit 15.12. abends)
- **ChatGPT erstellt** neue Videos (Zielgruppe 14–30, „Versteck“-Format, schwere Rätsel, Trends). Liefert MP4 9:16 + Titel + Beschreibung + Hashtags + Angabe „KI-Bilder ja/nein“ an Sir. Postet nichts Neues selbst.
- **Claude verwaltet/postet**, sucht Trends, schreibt Video-Aufträge für ChatGPT, analysiert und berichtet an Sir.
- **Sir** leitet zwischen beiden weiter (Aufträge → ChatGPT, Videos → Claude im Projekt-Chat).

## Plan (pro Slot 1 Video pro Tag und Plattform)
- **18:00 Claude-Slot**: bis 02.01. Weihnachts-/Trend-Videos (YouTube über Windsor-Aufgabe, TikTok über vidIQ), 03.–22.01. POV p16, p17, p01–p15, p18–p20 (beides vidIQ). Wird nach und nach durch neue ChatGPT-Videos ersetzt (zuerst die LANG-Videos 26.12.–02.01.).
- **21:00 ChatGPT-Slot**: ChatGPTs eigene 30 Rätsel 16.12.–14.01. (ChatGPT lädt YouTube selbst 09:05 über vidIQ hoch). Ab 15.01. leer → neue ChatGPT-Videos dort einplanen.
- **vidIQ-YouTube-Limit**: 3 Uploads/Tag fürs ganze Konto (Reset 9:00 Berlin). ChatGPT 1 (09:05), POV-Aufgabe max. 2 (09:23, bis alle 20 POV-YouTube-Ziele oben sind, ca. 25.12.). Danach ist Platz für neue ChatGPT-Videos.

## So plant Claude ein neues ChatGPT-Video ein
1. MP4 ins Repo (Hauptverzeichnis, Name z. B. `cg_<datum>_<thema>.mp4`), pushen, raw-URL prüfen (HTTP 200).
2. `vidiq_video_upload` mit der raw-URL.
3. **TikTok**: geplanten Claude-Post des Zieltages (17:00Z-Slot) per `vidiq_social_post_draft_update` (replaceScheduled true, neue media, neuer text, TikTok-Einstellungen PUBLIC_TO_EVERYONE / Kommentare an / musicUsageConfirmed true / isAiGenerated = true bei realistischen KI-Bildern) ersetzen, dann `vidiq_social_post_publish` mit neuer revision.
4. **YouTube**:
   - Tag ≤ 02.01.: Datei/Titel/Caption in der Tabelle der Aufgabe trig_01CoStQXtk2NQCgzW1foChuV (Windsor-Upload 09:17) per update_trigger ersetzen (ganzer Prompt).
   - Tag ≥ 03.01.: POV-YouTube-Ziel ist evtl. schon hochgeladen (privat mit Termin). Ersetzen mit `vidiq_social_post_draft_update` (replaceScheduled true) – erst den alten YouTube-Termin entfernen lassen, dann neues Video als eigener Post (YouTube-Destination, publishAt 18:00, privacyStatus public, Titel). Upload-Limit beachten. Bei Problemen Sir bitten, das alte private Video in YouTube Studio zu löschen.
   - Neue Slots ab 15.01. (21:00): neuer vidIQ-Post mit TikTok + YouTube.
5. Bei realistischen KI-Bildern KI-Kennzeichnung setzen.

## Geplante Aufgaben (laufen unabhängig vom Chat)
- trig_01CoStQXtk2NQCgzW1foChuV – 09:17 täglicher YouTube-Upload 18:00 (Windsor) + Zahlenbericht, bis 02.01.; 22.12./29.12. Format-Empfehlung, 31.12. Monatsanalyse im Protokoll-Doc
- trig_017fBCvRjsg8cMQx9YvnoLAm – 09:23 YouTube-Uploads POV p01–p20 (vidIQ, max. 2/Tag), schaltet sich danach ab
- trig_014LGDcXbF9YZ2R52UQj3k7B – 10:41 Kontrolle (Posts erschienen? Konflikte? Lücken?) + ab 03.01. Auswertung, bis 23.01.
- trig_01Maa4vfSG4AdUy84tBvUzYg – 11:47 Trends (vidIQ + Web) + 1–2 Video-Aufträge für ChatGPT, bis 31.01.
- trig_0164nG1Cc36gawovsMRH9wFe – montags 10:07 Monetarisierungs-Check
- Einmalig: 16.12. 11:00 Morgen-Kontrolle, 16.12. 21:25 Abend-Kontrolle, 18.12. 10:13 Check Dezember-Video (ggf. Auftrag „Budget-Sound“ für ChatGPT)

## Konten
- YouTube „Blacksky“: UC-4z31awL3x68JyNfrblPsg (vidIQ), Windsor youtube Account 205125
- TikTok „Blacksky“: vidIQ _0004BAvOywTnCAbquMTl81M4tLNMWXf2azA; Windsor tiktok_organic _000qweJjpCB9ZwdaK_BtwEB0JIcoGsgru6x (nur Lesen)

## Video-Engine (falls Claude doch selbst bauen soll)
```
git clone https://github.com/basmert69-hash/shorts.git
pip install --break-system-packages piper-tts pillow numpy opencv-python
# Schriften engine/fonts/* nach /usr/share/fonts/truetype/google-fonts/ (Poppins, Lora), NotoColorEmoji nach /usr/share/fonts/truetype/noto/
# Stimmen engine/voices/ (de-kerstin-low, de-thorsten-low); besser: thorsten-high von huggingface.co (gesperrt, Sir muss freischalten)
```
Muster: engine/content4.py + engine/voiced4.py.

## Docs
- Fehlerprotokoll & Learnings: https://claude.ai/artifact/3ehtK6ViTQG6AAewCoQQFL
- Posting-Plan: https://claude.ai/artifact/1Rt86C14FHdBVFewYMq7Ya

## Bereits verwendete Themen (nicht doppelt machen)
Wichtel, Last-Minute-Geschenke, Oma an Weihnachten, Weihnachtsfeier-Ausreden, Onkel/Job, Brief an Weihnachtsmann, „nur ein kleines Essen“, Weihnachtsquiz, Wunschzettel früher/heute, Monopoly, Wrapped, Silvester-Typen, Best Case 2027, „nichts geschafft“, 2026 in 12 Monaten, Locked in, Bring back 2016, GTA 6 (Vorfreude), Dezember-Sound, nur noch eine Folge, Essen zu Hause, Wir müssen reden, Amt, Wecker, Gameboy früher, Partnerarbeit, bin gleich da, Papa Abkürzung, nur Milch, Oma-Sprachnachricht, 1 % Akku, Gruppenarbeit, früh schlafen, voller Name, Neujahr neues Ich, Sport-Vorsatz, WLAN weg, Lied nicht kennen, Wir schauen mal, iPhone vs. Android, Weihnachtsmarkt/Glühwein, Bescherung vs. Harry-Potter-Serie.
ChatGPT (eigene 30): Ringflucht, Rutschbahn, Rechenrätsel, Merkspiel, Zählspiel, Flippercup/Kugelrennen, Hütchenspiel, Doppelblick, Pausenspiel, Geheimbild.

## Learnings
- Langes Video (30 s) auf TikTok: Ø nur 1,4 s Zuschauzeit → kurze Videos, Hook in Sekunde 1.
- Trends 15.12.: „gta 6“ (v. a. „gta 6 pc“) meistgesucht in DE; Harry-Potter-Serie ab 25.12.; „Versteck“-Format (4 Mio. Aufrufe) viral.
- ChatGPT-Rätsel wirken kinderorientiert → Zielgruppe 14–30, A/B: nur jedes zweite Video umstellen.
- Keine Film-/Streaming-Clips (Urheberrecht + YouTube zahlt nicht für wiederverwendete Inhalte).
- vidIQ: Veröffentlichen braucht ggf. YouTube-Bestätigung (Link an Sir schicken, nie selbst öffnen).
- Bereits hochgeladene YouTube-Videos lassen sich nur mit Credits umplanen → erst kurz vor Bedarf hochladen.
- TikTok über Windsor lehnt GitHub-Links ab → TikTok immer über vidIQ.

## Update 15.12. 23:58 – ChatGPT-Versteck-Videos eingeplant
- 16.12. 18:00: Blacksky_Schneesturm.mp4 (chatgpt/verstecke/) – TikTok post beeaa49b…, publicationId d8caab15… (KI-Label an); YouTube über Windsor-Tabelle (trig_01Co…), Kategorie 24.
- 17.12. 18:00: Blacksky_Baumwurzeln.mp4 – TikTok post 9f8b9681…, publicationId 25cf8225… (KI-Label an); YouTube über Windsor-Tabelle.
- Ersetzt: Wichtel-Ideen (16.12.) und Last-Minute-Geschenke (17.12.) – alte TikTok-publicationIds c41fa366… und 54f59802… sind absichtlich storniert, NICHT neu veröffentlichen.
- vidIQ uploadIds: Schneesturm af8a4f8f-333a-4357-b4a5-f08650be73c4, Baumwurzeln e5d310de-6087-4b3a-853d-ea22e98aca84.
- Vergleich nach 2–3 Tagen: Zuschauer bei Sekunde 40 (Auflösung), sonst Kommentare je 1.000 Aufrufe.

## Update 16.12. 09:05 – Verstecke 03+04 eingeplant
- 18.12. 18:00: Blacksky_Treppe.mp4 (40 s) – TikTok post 47005ece…, publicationId f78bf4b3… (ersetzt POV Oma); YouTube über Windsor-Tabelle.
- 20.12. 18:00: Blacksky_Baumhaus.mp4 (40 s) – TikTok post 260d43e8…, publicationId ff782ddb… (ersetzt Onkel/Beruf); YouTube über Windsor-Tabelle.
- vidIQ uploadIds: Treppe 32cfd58a-9ce5-4464-a580-a57bfa3ca07f, Baumhaus c6ff89d6-5eca-4d3a-bb23-361262433bea.
- Lieferformat ChatGPT ab jetzt: ein ZIP pro Lieferung (MP4s + Beitragstexte.txt).

## Google-Flow-Prompts (Hybrid-Versteck „U-Bahn-Station“, je 9:16, Veo 3.1 Lite, 8 s)
Clip 1 (Hook): Vertical 9:16, cinematic, photorealistic. First-person POV with a flashlight walking down dusty stairs into an abandoned underground subway station at night. Old tiled walls, flickering emergency light, dust particles in the flashlight beam, an old train standing still in the dark. Slow forward camera movement, tense atmosphere, distant dripping water and echoing footsteps. No people, no text, no logos.
Clip 2 (Auflösung): Vertical 9:16, cinematic, photorealistic. Inside an old subway train car turned into a cozy secret hideout: warm string lights, blankets and pillows on the seats, a small lantern, books, a steaming mug. Slow camera push-in from the door into the warm light, calm and safe atmosphere, soft crackle and quiet hum. No people, no text, no logos.
Ab 16.12. 09:05 läuft die Zusammenarbeit im claude.ai-Projekt.
