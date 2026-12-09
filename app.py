import streamlit as st
import librosa
import noisereduce as nr
import soundfile as sf
import io

st.title("AI-Based Audio Noise Cancellation")

st.write("Upload your audio to reduce background noise.")

audio_file = st.file_uploader(
    "Upload Audio File",
    type=["wav", "mp3"]
)

if audio_file is not None:

    st.write("Original Audio")
    st.audio(audio_file)

    if st.button("Remove Noise"):

        audio, sr = librosa.load(
            audio_file,
            sr=None,
            mono=True
        )

        clean_audio = nr.reduce_noise(
            y=audio,
            sr=sr
        )

        output = io.BytesIO()

        sf.write(
            output,
            clean_audio,
            sr,
            format="WAV"
        )

        st.success("Noise Reduction Completed!")

        st.write("Clean Audio")
        st.audio(output.getvalue(), format="audio/wav")

        st.download_button(
            "Download Clean Audio",
            output.getvalue(),
            file_name="clean_audio.wav",
            mime="audio/wav"
        )