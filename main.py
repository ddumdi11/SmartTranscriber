import streamlit as st
import streamlit.components.v1 as components
import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import whisper
import openai
from pathlib import Path
import tempfile
import os
import sys
from typing import Optional

class SmartTranscriber:
    def __init__(self):
        self.whisper_model = None
        self.openai_client = None
        self.temp_dir = Path(tempfile.gettempdir())
        
    @st.cache_resource
    def load_whisper_model(_self):
        """Lade Whisper Modell"""
        if _self.whisper_model is None:
            _self.whisper_model = whisper.load_model("base")
        return _self.whisper_model
    
    def setup_openai(self, api_key: str):
        """Setup OpenAI Client"""
        self.openai_client = openai.OpenAI(api_key=api_key)
    
    def record_audio(self, duration: int = 10, sample_rate: int = 16000) -> str:
        """Aufnahme Audio und speichere als WAV"""
        st.info(f"Aufnahme läuft für {duration} Sekunden...")
        
        # Audio aufnehmen
        audio_data = sd.rec(int(duration * sample_rate), 
                           samplerate=sample_rate, 
                           channels=1, 
                           dtype=np.int16)
        sd.wait()
        
        # Als temporäre WAV-Datei speichern
        temp_path = self.temp_dir / "recording.wav"
        write(str(temp_path), sample_rate, audio_data)
        
        return str(temp_path)
    
    def transcribe_audio(self, audio_path: str) -> str:
        """Transkribiere Audio mit Whisper"""
        model = self.load_whisper_model()
        result = model.transcribe(audio_path, language="de")
        return result["text"].strip()
    
    def correct_transcription(self, text: str, user_feedback: str = "") -> str:
        """Stufe 2: Korrigiere Transkription mit GPT"""
        if not self.openai_client:
            return "OpenAI API Key benötigt für Korrektur"
            
        prompt = f"""Bitte korrigiere die folgende deutsche Transkription. Achte auf:
- Rechtschreibfehler
- Grammatikfehler  
- Zeichensetzung
- Satzstruktur

Originaltext: "{text}"

{f"Zusätzliches Feedback: {user_feedback}" if user_feedback else ""}

Gib nur den korrigierten Text zurück, keine Erklärungen."""

        response = self.openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return response.choices[0].message.content.strip()
    
    def improve_content(self, text: str, user_instructions: str = "") -> str:
        """Stufe 3: Inhaltliche Verbesserung"""
        if not self.openai_client:
            return "OpenAI API Key benötigt für Verbesserung"
            
        prompt = f"""Verbessere den folgenden deutschen Text inhaltlich:
- Strukturiere ihn logischer
- Mache ihn klarer und verständlicher
- Erweitere sinnvoll mit relevantem Wissen
- Behalte die Kernaussage bei

Originaltext: "{text}"

{f"Spezielle Anweisungen: {user_instructions}" if user_instructions else ""}

Gib nur den verbesserten Text zurück."""

        response = self.openai_client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return response.choices[0].message.content.strip()
    
    def adapt_style(self, text: str, style_profile: str = "") -> str:
        """Stufe 4: Stil-Anpassung"""
        if not self.openai_client:
            return "OpenAI API Key benötigt für Stil-Anpassung"
            
        default_style = """Schreibstil-Profil:
- Natürlich und authentisch
- Präzise aber zugänglich
- Strukturiert aber nicht steif
- Persönlich aber professionell"""
        
        prompt = f"""Passe den folgenden Text an diesen Schreibstil an:

{style_profile if style_profile else default_style}

Originaltext: "{text}"

Behalte Inhalt und Qualität bei, aber mache den Ton persönlicher und authentischer.
Gib nur den angepassten Text zurück."""

        response = self.openai_client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return response.choices[0].message.content.strip()

def copy_to_clipboard(text: str, button_text: str = "📋 Kopieren"):
    """Funktion zum Kopieren in die Zwischenablage"""
    # JavaScript Code für Clipboard
    js_code = f"""
    <script>
    function copyToClipboard(text) {{
        navigator.clipboard.writeText(text).then(function() {{
            // Erfolgreich kopiert
        }}).catch(function(err) {{
            // Fallback für ältere Browser
            var textArea = document.createElement("textarea");
            textArea.value = text;
            document.body.appendChild(textArea);
            textArea.select();
            document.execCommand('copy');
            document.body.removeChild(textArea);
        }});
    }}
    
    function handleCopy() {{
        copyToClipboard(`{text.replace('`', '\\`').replace('\\', '\\\\')}`);
        alert('Text wurde in die Zwischenablage kopiert!');
    }}
    </script>
    <button onclick="handleCopy()" style="
        background-color: #ff4b4b;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 0.25rem;
        cursor: pointer;
        font-size: 14px;
    ">{button_text}</button>
    """
    
    components.html(js_code, height=50)

def quit_app():
    """Beendet die Streamlit App"""
    js_code = """
    <script>
    function quitApp() {
        if (confirm('Möchten Sie die App wirklich beenden?')) {
            // Versuche das Browserfenster zu schließen
            window.close();
            // Falls das nicht funktioniert, zeige Hinweis
            setTimeout(function() {
                alert('Bitte schließen Sie das Browserfenster manuell oder beenden Sie Streamlit in der Konsole mit Ctrl+C');
            }, 1000);
        }
    }
    </script>
    <button onclick="quitApp()" style="
        background-color: #dc3545;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 0.25rem;
        cursor: pointer;
        font-size: 14px;
        margin-top: 10px;
    ">🚪 App beenden</button>
    """
    
    components.html(js_code, height=80)

def main():
    st.set_page_config(page_title="SmartTranscriber", page_icon="🎤")
    
    st.title("🎤 SmartTranscriber")
    st.markdown("*Intelligente Transkription mit mehrstufiger Verbesserung*")
    
    # Sidebar für Konfiguration
    with st.sidebar:
        st.header("Konfiguration")
        
        # OpenAI API Key
        api_key = st.text_input("OpenAI API Key", type="password")
        if api_key:
            st.success("API Key gesetzt ✓")
        
        # Aufnahme-Einstellungen
        st.header("Aufnahme")
        duration = st.slider("Aufnahmedauer (Sekunden)", 5, 60, 10)
        
        # Quit Button
        st.header("App beenden")
        quit_app()
    
    # Initialisiere Transcriber
    transcriber = SmartTranscriber()
    if api_key:
        transcriber.setup_openai(api_key)
    
    # Session State für Texte
    if 'original_text' not in st.session_state:
        st.session_state.original_text = ""
    if 'corrected_text' not in st.session_state:
        st.session_state.corrected_text = ""
    if 'improved_text' not in st.session_state:
        st.session_state.improved_text = ""
    if 'styled_text' not in st.session_state:
        st.session_state.styled_text = ""
    
    # Stufe 1: Audio-Aufnahme und Transkription
    st.header("📹 Stufe 1: Audio-Aufnahme & Transkription")
    col1, col2 = st.columns([1, 1])
    
    with col1:
        if st.button("🎤 Aufnahme starten", type="primary"):
            try:
                audio_path = transcriber.record_audio(duration)
                st.success("Aufnahme beendet!")
                
                with st.spinner("Transkribiere mit Whisper..."):
                    transcription = transcriber.transcribe_audio(audio_path)
                    st.session_state.original_text = transcription
                
                # Temporäre Datei löschen
                os.unlink(audio_path)
                
            except Exception as e:
                st.error(f"Fehler bei Aufnahme: {str(e)}")
    
    with col2:
        if st.session_state.original_text:
            copy_to_clipboard(st.session_state.original_text, "📋 Original kopieren")
    
    if st.session_state.original_text:
        st.text_area("Whisper Transkription:", 
                    value=st.session_state.original_text, 
                    height=100,
                    key="original_display")
    
    # Stufe 2: Korrektur
    if st.session_state.original_text:
        st.header("✏️ Stufe 2: Korrektur")
        
        user_feedback = st.text_input("Zusätzliches Feedback für Korrektur:")
        
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("🔧 Korrigieren", disabled=not api_key):
                if not api_key:
                    st.warning("OpenAI API Key erforderlich")
                else:
                    with st.spinner("Korrigiere Text..."):
                        corrected = transcriber.correct_transcription(
                            st.session_state.original_text, user_feedback)
                        st.session_state.corrected_text = corrected
        
        with col2:
            if st.session_state.corrected_text:
                copy_to_clipboard(st.session_state.corrected_text, "📋 Korrektur kopieren")
        
        if st.session_state.corrected_text:
            st.text_area("Korrigierter Text:", 
                        value=st.session_state.corrected_text,
                        height=100,
                        key="corrected_display")
    
    # Stufe 3: Inhaltliche Verbesserung
    if st.session_state.corrected_text:
        st.header("📈 Stufe 3: Inhaltliche Verbesserung")
        
        user_instructions = st.text_input("Spezielle Anweisungen für Verbesserung:")
        
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("🚀 Verbessern", disabled=not api_key):
                if not api_key:
                    st.warning("OpenAI API Key erforderlich")
                else:
                    with st.spinner("Verbessere Inhalt..."):
                        improved = transcriber.improve_content(
                            st.session_state.corrected_text, user_instructions)
                        st.session_state.improved_text = improved
        
        with col2:
            if st.session_state.improved_text:
                copy_to_clipboard(st.session_state.improved_text, "📋 Verbesserung kopieren")
        
        if st.session_state.improved_text:
            st.text_area("Verbesserter Text:", 
                        value=st.session_state.improved_text,
                        height=150,
                        key="improved_display")
    
    # Stufe 4: Stil-Anpassung
    if st.session_state.improved_text:
        st.header("🎨 Stufe 4: Stil-Anpassung")
        
        style_profile = st.text_area("Persönliches Stil-Profil (optional):",
                                    placeholder="Beschreibe deinen bevorzugten Schreibstil...")
        
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("✨ Stil anpassen", disabled=not api_key):
                if not api_key:
                    st.warning("OpenAI API Key erforderlich")
                else:
                    with st.spinner("Passe Stil an..."):
                        styled = transcriber.adapt_style(
                            st.session_state.improved_text, style_profile)
                        st.session_state.styled_text = styled
        
        with col2:
            if st.session_state.styled_text:
                copy_to_clipboard(st.session_state.styled_text, "📋 Finalen Text kopieren")
        
        if st.session_state.styled_text:
            st.text_area("Finaler Text:", 
                        value=st.session_state.styled_text,
                        height=200,
                        key="styled_display")
    
    # Reset Button
    if st.button("🔄 Alles zurücksetzen"):
        for key in ['original_text', 'corrected_text', 'improved_text', 'styled_text']:
            st.session_state[key] = ""
        st.rerun()

if __name__ == "__main__":
    main()