import io
import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
from gtts.lang import tts_langs

st.title("Language Translation Tool")
langs = GoogleTranslator().get_supported_languages(as_dict=True)  # name -> code
names = list(langs)

c1, c2 = st.columns(2)
src = c1.selectbox("Source", ["auto"] + names)
tgt = c2.selectbox("Target", names, index=names.index("urdu"))
text = st.text_area("Text", max_chars=5000)

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        try:
            source = "auto" if src == "auto" else langs[src]
            st.session_state.out = GoogleTranslator(source=source, target=langs[tgt]).translate(text)
            st.session_state.code = langs[tgt]
        except Exception as e:
            st.error(f"Translation failed: {e}")

if st.session_state.get("out"):
    st.subheader("Translation")
    st.code(st.session_state.out, language=None, wrap_lines=True)  # has a copy button
    if st.session_state.code in tts_langs():
        try:
            audio = io.BytesIO()
            gTTS(st.session_state.out, lang=st.session_state.code).write_to_fp(audio)
            st.audio(audio.getvalue(), format="audio/mp3")
        except Exception as e:
            st.info(f"Audio not available: {e}")
