# CLAUDE.md - Projekt Konfiguration für SmartTranscriber

## Setup Commands

### Virtuelle Umgebung erstellen und aktivieren (Windows):
```bash
py -m venv .venv
.venv\Scripts\activate
```

### Dependencies installieren:
```bash
py -m pip install -r requirements.txt
```

### Anwendung starten:
```bash
streamlit run main.py
```

## Windows Batch Starter

**WICHTIG**: Das Projekt hat eine `start.bat` für einfachen Doppelklick-Start!
- ✅ Automatische Virtual Environment Aktivierung
- ✅ Startet `streamlit run main.py`
- ✅ Konsole bleibt offen für Fehlerausgaben

## Test Commands
```bash
py -m pytest tests/ -v
```

## Linting Commands
```bash
py -m flake8 main.py
py -m black main.py
```

## Projekt Struktur
- `main.py` - Hauptanwendung mit Streamlit UI
- `requirements.txt` - Python Dependencies
- `.venv/` - Virtuelle Python-Umgebung (nicht im Git)

## Notizen
- Python wird unter Windows mit `py` aufgerufen
- Whisper Modell wird beim ersten Start automatisch heruntergeladen
- OpenAI API Key wird zur Laufzeit über die UI eingegeben

## KI-Modell Konfiguration
- **Stufe 2 (Korrektur):** GPT-4o-mini (main.py:70)
- **Stufe 3 (Verbesserung):** GPT-4o (main.py:94)  
- **Stufe 4 (Stil):** GPT-4o (main.py:121)

## Verhalten
- Jede Korrekturanfrage ist stateless (kein Chatverlauf gespeichert)
- Für mehrfache Korrekturen: Text erneut durch gewünschte Stufe leiten