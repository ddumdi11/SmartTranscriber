# 🎤 SmartTranscriber

Ein intelligentes Transkriptionssystem mit mehrstufiger KI-gestützter Textverbesserung.

## Features

### 📹 Stufe 1: Audio-Aufnahme & Transkription
- Direktaufnahme über Mikrofon
- Transkription mit OpenAI Whisper (offline)
- Deutsche Spracherkennung optimiert

### ✏️ Stufe 2: Korrektur
- Automatische Rechtschreib- und Grammatikkorrektur
- Interaktive Korrekturen mit Benutzerfeedback
- GPT-4 basierte Verbesserungen

### 📈 Stufe 3: Inhaltliche Verbesserung
- Logische Strukturierung des Texts
- Inhaltliche Klarstellung und Erweiterung
- Beibehaltung der Kernaussage

### 🎨 Stufe 4: Stil-Anpassung
- Anpassung an persönlichen Schreibstil
- Beibehaltung von Qualität und Inhalt
- Authentischer, natürlicher Ton

## 🆕 Neue Features

### 📋 Verbesserte Zwischenablage
- **Echtes Kopieren in die Zwischenablage** für alle Textstufen
- JavaScript-basierte Clipboard-API für zuverlässige Funktionalität
- Bestätigungsmeldung nach erfolgreichem Kopieren

### 🚪 Eleganter App-Beenden Button
- **Quit-Button** in der Sidebar zum sauberen Beenden
- Schließt das Browser-Fenster automatisch
- Benutzerfreundliche Alternative zu Ctrl+C in der Konsole

## Installation

1. **Virtuelle Umgebung erstellen und aktivieren:**
   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Dependencies installieren:**
   ```bash
   py -m pip install -r requirements.txt
   ```

3. **Anwendung starten:**
   ```bash
   streamlit run main.py
   ```

   Die Anwendung öffnet sich automatisch im Browser unter `http://localhost:8501`

## Verwendung

1. **OpenAI API Key** in der Sidebar eingeben
2. **Aufnahmedauer** wählen (5-60 Sekunden)
3. **Aufnahme starten** und sprechen
4. Schrittweise durch die Verbesserungsstufen navigieren
5. **Texte kopieren** mit verbesserter Zwischenablage-Funktionalität
6. **App elegant beenden** mit dem Quit-Button in der Sidebar

## Technische Details

- **Frontend:** Streamlit
- **Speech-to-Text:** OpenAI Whisper
- **Text-Verbesserung:** GPT-4/GPT-4-mini
- **Audio:** sounddevice + scipy
- **Python:** 3.8+

### KI-Modell Verteilung
- **Stufe 2 (Korrektur):** GPT-4o-mini - kostengünstig für Rechtschreibung/Grammatik
- **Stufe 3 (Inhaltliche Verbesserung):** GPT-4o - Top-Modell für komplexe Textverbesserung  
- **Stufe 4 (Stil-Anpassung):** GPT-4o - Top-Modell für kreative Stilanpassung

### Wichtige Hinweise
- **Kein Chatverlauf:** Jede Korrekturanfrage ist unabhängig - das Modell "vergisst" vorherige Korrekturen
- **Mehrere Korrekturen:** Für aufeinanderfolgende Verbesserungen alle Anweisungen in einem Feld eingeben
- **Wiederholung möglich:** Bereits korrigierte Texte können erneut durch jede Stufe geleitet werden

## Systemanforderungen

- Windows 11
- Python 3.8+
- Mikrofon
- OpenAI API Key
- Internetverbindung (für GPT-Verbesserungen)