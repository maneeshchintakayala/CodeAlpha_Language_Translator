import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import tempfile
import os

# Page Configuration
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Title
st.title("🌍 AI Language Translation Tool")
st.write("Translate text into multiple languages instantly and listen to the translated audio.")

# Language Dictionary
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Russian": "ru"
}

# Text Input
text = st.text_area(
    "Enter Text to Translate",
    height=150,
    placeholder="Type your text here..."
)

# Language Selection
target_language = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)

# Translate Button
if st.button("Translate"):

    if text.strip() == "":
        st.warning("Please enter some text.")
    else:
        try:
            # Translation
            translated_text = GoogleTranslator(
                source="auto",
                target=languages[target_language]
            ).translate(text)

            # Display Translation
            st.subheader("Translated Text")
            st.success(translated_text)

            # Text-to-Speech
            tts = gTTS(
                text=translated_text,
                lang=languages[target_language],
                slow=False
            )

            # Save audio temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
                audio_file = fp.name

            tts.save(audio_file)

            st.subheader("🔊 Listen to Translation")
            audio_bytes = open(audio_file, "rb").read()
            st.audio(audio_bytes, format="audio/mp3")

            # Download translated text
            st.download_button(
                label="📥 Download Translation",
                data=translated_text,
                file_name="translated_text.txt",
                mime="text/plain"
            )

            # Cleanup
            os.remove(audio_file)

        except Exception as e:
            st.error(f"Error: {e}")

# Footer
st.markdown("---")
st.markdown("Made with ❤️ using Streamlit, Deep Translator, and gTTS")


