
if not st.session_state.revealed:

    # Create a centered button
    left_col, center_col, right_col = st.columns([1, 2, 1])

    with center_col:
        clicked = st.button(
            "✨ Open your surprise ✨",
            use_container_width=True
        )

    if clicked:
        messages = [
            ("A fresh start 🌅", "May this new year give you the courage to begin again, the strength to keep going, and beautiful reasons to smile along the way."),

            ("A little reminder 💛", "You made it through every day that brought you here. Be proud of how far you've come. Your next chapter can be wonderful."),

            ("Your wish for the year 🌟", "May good things find you, kind people stay beside you, and unexpected opportunities lead you somewhere amazing."),

            ("A year of magic 🎆", "May your days be brighter, your worries lighter, and your heart fuller. Here's to new memories and happy surprises!"),
        ]

        st.session_state.message = random.choice(messages)
        st.session_state.revealed = True
        st.rerun()

else:
    st.balloons()

    heading, message = st.session_state.message

    st.markdown(f"""
    <div class="surprise">
      <div style="font-size:3rem">🎆 ✨ 🥂 ✨ 🎆</div>
      <h2>Happy New Year!</h2>
      <h3 style="color:#fff;font-family:'Playfair Display',serif">{heading}</h3>
      <p>{message}</p>
      <div style="font-size:2rem;margin-top:1rem">💫 ⭐ 💫</div>
      <p style="font-size:1.2rem;font-weight:700;color:#ffe6aa">
        Wishing you a beautiful year ahead.
      </p>
    </div>
    """, unsafe_allow_html=True)
