import streamlit as st
import random

st.set_page_config(page_title="Valentine 💘", layout="centered")

# malo CSS + JS magije
st.markdown("""
<style>
body {
    background-color: #ffe6f0;
}
h1 {
    color: #ff4d88;
    text-align: center;
}
button {
    font-size: 18px !important;
    padding: 10px 20px !important;
}
#no-btn {
    position: absolute;
}
</style>

<script>
function moveNoButton() {
    const btn = document.getElementById("no-btn");
    const x = Math.random() * (window.innerWidth - 100);
    const y = Math.random() * (window.innerHeight - 40);
    btn.style.left = x + "px";
    btn.style.top = y + "px";
}
</script>
""", unsafe_allow_html=True)

if "yes_clicked" not in st.session_state:
    st.session_state.yes_clicked = False

if st.session_state.yes_clicked:
    st.markdown("<h1>YAAAY 💖🥰</h1>", unsafe_allow_html=True)
    st.image(
        "https://media.giphy.com/media/l0MYt5jPR6QX5pnqM/giphy.gif",
        width=300
    )
else:
    st.markdown("<h1>Would you be my Valentine? 💘</h1>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Yes 💖"):
            st.session_state.yes_clicked = True
            st.rerun()

    with col2:
        st.markdown("""
        <button id="no-btn" onmouseover="moveNoButton()">No 🙄</button>
        """, unsafe_allow_html=True)
