
# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "revealed" not in st.session_state:
    st.session_state.revealed = False


# --------------------------------------------------
# OPEN MESSAGE BUTTON
# --------------------------------------------------

if not st.session_state.revealed:

    left_col, center_col, right_col = st.columns([1, 2, 1])

    with center_col:
        clicked = st.button(
            "✨ Open your message ✨",
            use_container_width=True
        )

    if clicked:
        st.session_state.revealed = True
        st.rerun()


# --------------------------------------------------
# REVEAL MESSAGE
# --------------------------------------------------

else:

    st.balloons()

    # Hidden looping fireworks audio
    components.html("""
    <audio autoplay loop>
        <source
            src="https://cdn.pixabay.com/download/audio/2025/10/12/audio_52e2448659.mp3?filename=dragon-studio-fireworks-08-419026.mp3"
            type="audio/mpeg">
    </audio>

    <style>
        audio {
            display: none !important;
        }
    </style>
    """, height=0)

    # New Year message
    st.markdown("""
    <div class="surprise">

        <h2>Happy New Year!</h2>

        <h3 style="
            color:#fff;
            font-family:'Playfair Display',serif;
        ">
            A year of magic 🎆
        </h3>

        <p>
            May your days be brighter, your worries lighter,
            and your heart fuller. Here's to new memories
            and happy surprises!
        </p>

        <div style="font-size:2rem;margin-top:1rem">
            💫 ⭐ 💫
        </div>

        <p style="
            font-size:1.2rem;
            font-weight:700;
            color:#ffe6aa;
        ">
            Wishing you a beautiful year ahead.
        </p>

    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
    '<div class="footer">@ Qian Hui 2027 ✨</div>',
    unsafe_allow_html=True
)

