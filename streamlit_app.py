
import random
import streamlit as st
import streamlit.components.v1 as components


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="New Year Surprise",
    page_icon="✨",
    layout="centered",
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "revealed" not in st.session_state:
    st.session_state.revealed = False

if "message" not in st.session_state:
    st.session_state.message = None


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Playfair+Display:wght@600;700&display=swap');

.stApp {
    background-image:
        linear-gradient(
            rgba(9, 15, 37, 0.35),
            rgba(9, 15, 37, 0.55)
        ),
        url("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExbmpiaDVvZ244czk2dmlrcmI3bDZ6OXJuOGx2eDNhamppMmU1MHV4ciZlcD12MV9zdGlja2Vyc19zZWFyY2gmY3Q9cw/RkMZLcoCOhCgmrIDHR/giphy.gif");

    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
    background-color: #090f25;
    color: white;
}

.block-container {
    max-width: 760px;
    padding-top: 5vh;
}

.hero {
    text-align: center;
    padding: 2.4rem 1.3rem 1.6rem;
}

.eyebrow {
    color: #f4d58b;
    font-family: 'DM Sans', sans-serif;
    letter-spacing: .22em;
    text-transform: uppercase;
    font-size: .75rem;
}

.hero h1 {
    color: #fff8e8;
    font-family: 'Playfair Display', serif;
    font-size: clamp(2.8rem, 8vw, 5rem);
    line-height: 1.08;
    margin: .8rem 0;
}

.hero p {
    color: #d9e0f4;
    font-family: 'DM Sans', sans-serif;
    font-size: 1.05rem;
}

/* Center button */

div[data-testid="stButton"] {
    width: 100% !important;
    display: flex !important;
    justify-content: center !important;
    align-items: center !important;
}

div[data-testid="stButton"] button {
    width: 320px !important;
    max-width: 90% !important;
    margin: 1rem auto !important;
    display: block !important;
    min-height: 3.5rem;
    border: 1px solid #ffe2a0;
    border-radius: 999px;
    background: linear-gradient(100deg, #f3d18a, #fff0c7);
    color: #18213e;
    font-size: 1.05rem;
    font-weight: 700;
}

div[data-testid="stButton"] button:hover {
    border-color: white;
    background: #fff8e8;
    color: #18213e;
    transform: translateY(-2px);
}

/* Surprise message */

.surprise {
    margin: 1.5rem auto 0;
    padding: 2rem 1.6rem;
    border: 1px solid rgba(255,225,165,.65);
    border-radius: 24px;
    background: linear-gradient(
        145deg,
        rgba(255,255,255,.13),
        rgba(255,255,255,.06)
    );
    text-align: center;
    box-shadow: 0 16px 50px rgba(0,0,0,.25);
    animation: appear .8s ease-out;
}

.surprise h2 {
    color: #ffe6aa;
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
}

.surprise p {
    color: #fff9ed;
    font-family: 'DM Sans', sans-serif;
    font-size: 1.12rem;
    line-height: 1.8;
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(18px) scale(.97);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

.footer {
    text-align: center;
    color: #aebbd9;
    font-size: .8rem;
    margin-top: 2rem;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="eyebrow">Happy New Year</div>
    <h1>As 2027 begins...</h1>
    <p>You have received a message.</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# RANDOM MESSAGES
# --------------------------------------------------

messages = [
    (
        "A fresh start 🌅",
        "May this new year give you the courage to begin again, "
        "the strength to keep going, and beautiful reasons to smile along the way."
    ),

    (
        "A little reminder 💛",
        "You made it through every day that brought you here. "
        "Be proud of how far you've come. Your next chapter can be wonderful."
    ),

    (
        "Your wish for the year 🌟",
        "May good things find you, kind people stay beside you, "
        "and unexpected opportunities lead you somewhere amazing."
    ),

    (
        "A year of magic 🎆",
        "May your days be brighter, your worries lighter, and your heart fuller. "
        "Here's to new memories and happy surprises!"
    )
]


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
        st.session_state.message = random.choice(messages)
        st.session_state.revealed = True
        st.rerun()


# --------------------------------------------------
# REVEAL MESSAGE + FIREWORKS AUDIO
# --------------------------------------------------

else:

    if st.session_state.message is not None:

        # Hidden fireworks music - autoplay and loop
        components.html("""
        <!DOCTYPE html>
        <html>
        <body>
            <audio autoplay loop>
                <source
                    src="https://cdn.pixabay.com/download/audio/2025/10/12/audio_52e2448659.mp3?filename=dragon-studio-fireworks-08-419026.mp3"
                    type="audio/mpeg">
            </audio>

            <style>
                audio {
                    display: none !important;
                }
                body {
                    margin: 0;
                    padding: 0;
                    overflow: hidden;
                }
            </style>
        </body>
        </html>
        """, height=0)

        # Celebration
        st.balloons()

        heading, message = st.session_state.message

        st.markdown(f"""
        <div class="surprise">

            <h2>Happy New Year!</h2>

            <h3 style="
                color:#fff;
                font-family:'Playfair Display',serif;
            ">
                {heading}
            </h3>

            <p>{message}</p>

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
