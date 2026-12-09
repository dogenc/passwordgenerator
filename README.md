<p align="center">
  <img src="assets/pwgen.png" width="112" alt="PWGen · DGKN@Labs Logo">
</p>

<h1 align="center">PWGen 2.1 · DGKN@Labs</h1>

<p align="center">
  <strong>Offline-Passwortgenerator mit 256-Bit-Grover-Reserve.</strong><br>
  Exakte Entropie · transparenter Prüfstand · keine Netzwerkverbindung.
</p>

<p align="center">
  <a href="Release/PWGen-DGKN-Labs.exe"><img src="https://img.shields.io/badge/version-2.1.0-7DE8D0?style=flat-square&labelColor=0A1216" alt="Version 2.1.0"></a>
  <a href="tests/"><img src="https://img.shields.io/badge/tests-43%20passed-7DE3B2?style=flat-square&labelColor=0A1216" alt="43 Tests bestanden"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-8EC9FF?style=flat-square&labelColor=0A1216" alt="Python 3.10+">
  <a href="https://github.com/dogenc/passwordgenerator/actions/workflows/codeql.yml"><img src="https://img.shields.io/github/actions/workflow/status/dogenc/passwordgenerator/codeql.yml?branch=main&label=CodeQL&style=flat-square&labelColor=0A1216" alt="CodeQL Status"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-C9A96E?style=flat-square&labelColor=0A1216" alt="MIT-Lizenz"></a>
  <img src="https://img.shields.io/badge/network-offline-3C5861?style=flat-square&labelColor=0A1216" alt="Offline">
</p>

Offline-Passwortgenerator mit exakter Entropieanzeige, transparentem
Angreifermodell und integriertem Prüfstand. Das Standardprofil erzeugt
42 Zeichen mit allen vier Zeichenklassen und mindestens 256 Bit klassischer
Entropie. Python 3.10+, Tkinter, **keine Laufzeitabhängigkeiten**, kein
Netzwerkzugriff.

![Generator](screenshots/ui_generator.png)

![Prüfstand](screenshots/ui_audit.png)

## Auf einen Blick

- **Standard:** 42 Zeichen, vier Klassen, 260,8 Bit exakte Entropie
- **Quantenprofil:** ein Klick setzt alle Klassen und die kleinste Länge mit
  256-Bit-Reserve
- **Exakter Sampler:** jede Position wird mit der Zahl der gültigen
  Fortsetzungen gewichtet; kein Verwerfen und kein Bias-Fallback
- **Lokal:** keine Passwortdateien, keine Protokolle, keine Netzwerkmodule
- **Prüfstand:** Heuristik für bestehende Passwörter, klar als Obergrenze
  gekennzeichnet

## Projektgeschichte

Dieses Projekt ist historisch gewachsen. Der ursprüngliche Passwortgenerator
entstand vor einiger Zeit mit sehr wenig Einsatz von KI-Unterstützung; der
Code war entsprechend pragmatisch und als einzelne GUI-Datei aufgebaut. Für
Version 2.0 wurde die Codebasis grundlegend überarbeitet: klarer Krypto-Kern,
testbare Oberfläche, reproduzierbarer Windows-Build und eine Dokumentation,
die auch die Grenzen offen benennt. Version 2.1 härtet die Erzeugung und das
Standardprofil nach, ersetzt den alten Rejection-Fallback durch einen exakten
Sampler und erneuert die Oberfläche.

## Sicherheitsmodell

- **Zufall:** `secrets.SystemRandom` — der Kryptografie-Zufallsgenerator des
  Betriebssystems, nicht `random`.
- **Klassenpflicht:** Jede aktive Zeichenklasse kommt garantiert mindestens
  einmal vor. Der Sampler berechnet an jeder Position die Zahl der gültigen
  Fortsetzungen und zieht gewichtet daraus. Das Ergebnis ist gleichmäßig über
  genau die Menge der zulässigen Passwörter. Es gibt keinen
  Verwerfen-und-neu-ziehen-Pfad und keinen stillen Fallback.
- **Exakte Entropie:** Angezeigt wird `log2` des tatsächlich erzeugbaren
  Schlüsselraums (Inklusion-Exklusion über die Zeichenklassen), nicht die
  optimistische Näherung `Länge × log2(Alphabet)`.
- **Quantenreserve:** 256 Bit klassische Entropie ergeben unter Grover etwa
  128 Bit Suchaufwand. Das Standardprofil liegt mit 42 Zeichen bei 260,8 Bit.
  Shor betrifft Public-Key-Verfahren; auf ein zufällig erzeugtes Passwort ist
  er nicht anwendbar.
- **Transparentes Angreifermodell:** Mittlere Trefferzeit `2^(H−1) / Rate`.
  Die Raten (10/s bis 10¹⁵/s) stehen in der Oberfläche und in der Methodik.
- **Keine Spuren:** Der Laufzeitcode schreibt keine Dateien, protokolliert
  keine Passwörter und importiert keine Netzwerkmodule. Er liest nur das
  mitgelieferte Fenster-Icon. Das prüft `tests/test_static.py` per
  AST-Analyse.
- **Zwischenablage:** Löscht den kopierten Wert nach 15/30/60 Sekunden — aber
  nur, wenn noch genau dieser Wert enthalten ist. Beim Schließen wird
  ebenfalls aufgeräumt; die Referenz auf den kopierten Wert wird freigegeben.
- **Sichtschutz:** Passwörter lassen sich auf Anfang und Ende maskieren.

## Quantenresistenz: Was der Badge bedeutet

Die Bezeichnung **Q-256** in der Oberfläche bedeutet: Die Policy erreicht
mindestens 256 Bit klassische Entropie. Gegen einen Brute-Force-Angriff mit
Grover bleiben davon etwa 128 Bit. Das ist eine konservative Reserve, kein
Beweis für absolute Sicherheit.

Nicht abgedeckt sind:

- Implementierungsfehler, Side-Channels und kompromittierte Endgeräte
- Phishing, Wiederverwendung und bereits geleakte Passwörter
- Angriffe auf den Passwortmanager oder den Übertragungsweg
- eine Garantie, dass die Entropieschätzung für einen selbst gewählten Wert
  exakt ist

Kürzere Ausgaben sind weiterhin möglich, aber dann zeigt die Oberfläche
**keine 256-Bit-Reserve** an. Der Prüfstand kennzeichnet solche Werte
ausdrücklich.

**Grenzen, offen benannt:** Python kann Strings nicht zuverlässig
überschreiben; Speicher-Hygiene ist damit eine Eigenschaft der Laufzeit, keine
Zusage dieses Programms. Der Prüfstand ist eine Heuristik und erkennt keine
Breach-Daten, Wiederverwendung oder Phishing. Die Windows-Binärdatei ist nicht
signiert. „Militärisch“ ist kein Sicherheitsmerkmal — die Stärke kommt aus
CSPRNG, Policy und Entropie, nicht aus einem Label. Die 2.1-Härtung ist ein
interner Code-Review mit Tests, kein externes Audit und kein Zertifikat.

## Funktionen

- Länge 8–128 in der Oberfläche (Kern: 8–256), Standard 42, Schnellwahl
  24/32/42/64
- Vier Zeichenklassen einzeln schaltbar, ambige Zeichen ausschließbar
- Quantenprofil setzt alle Klassen und die Mindestlänge für 256 Bit
- 1, 3 oder 5 Passwörter pro Durchlauf, einzeln oder gesammelt kopierbar
- Exakte Entropie, Bewertung und fünf Angreifermodelle pro Ausgabe
- Prüfstand mit Zeichenvorrat, Mustererkennung (Sequenzen, Wiederholungen,
  Tastaturreihen, Jahreszahlen, Standardpasswörter), Richtlinien-Check und
  Quantencheck
- Vollständig per Tastatur bedienbar: `Strg+G`, `Strg+C`,
  `Strg+Umschalt+C`, `Strg+H`, `F1`
- Glass-Oberfläche ohne externe UI-Abhängigkeiten; dunkle Windows-Titelleiste

## Starten

```bash
python pwgen_gui.py
```

Voraussetzungen: Python 3.10+ mit Tkinter. Unter Debian/Ubuntu:
`sudo apt install python3-tk`. Es sind keine `pip`-Pakete nötig.

### Windows-Binary

Im Ordner `Release/` liegt `PWGen-DGKN-Labs.exe` (Single-File, ohne Installer,
Version 2.1.0). Die Datei ist nicht signiert; Windows SmartScreen kann beim
ersten Start warnen. Prüfsumme: siehe `Release/SHA256SUMS.txt`. Die
GitHub-Release-Seite enthält zusätzlich einen separat in der CI gebauten
Windows-Build; für diesen gilt die dort beigefügte `SHA256SUMS.txt`.

## Tests

```bash
python -m unittest discover -s tests -v   # Kern, UI-Smoke, Static Checks
python pwgen_gui.py --self-test           # Exitcode 0 = Kern in Ordnung
python pwgen_gui.py --smoke-ui            # Oberfläche aufbauen und beenden
```

Headless unter Linux: `xvfb-run -a python -m unittest discover -s tests -v`.
Die UI-Tests überspringen sich automatisch, wenn kein Display verfügbar ist.

## Windows-Build

```powershell
powershell -ExecutionPolicy Bypass -File scripts/build_windows.ps1
```

Ergebnis: `Release/PWGen-DGKN-Labs.exe` plus `Release/SHA256SUMS.txt`.
Der Build nutzt PyInstaller (nur Build-Zeit-Abhängigkeit) und das Icon aus
`assets/`. Ein Tag `v*` löst zusätzlich `.github/workflows/release.yml` aus,
das die EXE baut und an das GitHub-Release anhängt.

## Architektur

| Datei | Zweck |
| --- | --- |
| `dgknlabs/core.py` | Policy, CSPRNG-Erzeugung, exakter Sampler, Entropie, Angreifermodelle, Audit |
| `dgknlabs/wordlist.py` | Kleine kuratierte Liste häufiger Passwörter (Mustererkennung) |
| `dgknlabs/theme.py` | Design-Tokens, Farbmischung, Schriftauswahl |
| `dgknlabs/widgets.py` | Canvas-Widget-Kit: Glass-Panels, Buttons, Slider, Toggles |
| `dgknlabs/app.py` | Fenster, Layout, Interaktion, Zwischenablage-Wächter, Methodik |
| `pwgen_gui.py` | Einstiegspunkt (Abwärtskompatibilität) |
| `pwgen.spec`, `packaging/` | PyInstaller-Recipe und Windows-Versionsressource |
| `tests/` | Kern-Tests, GUI-Smoke-Tests, statische Garantien |

Der Krypto-Kern importiert kein Tkinter und ist dadurch ohne Display prüfbar.

## Lizenz

MIT · © Dogukan S. · DGKN@Labs
