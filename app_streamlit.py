import pickle
import pandas as pd
import streamlit as st
from pathlib import Path
from PIL import Image

def load_model(model_path: str = "rf_model.pkl"):
    with open(model_path, "rb") as f:
        rf_model = pickle.load(f)
    return rf_model


rf_model = load_model()

st.set_page_config(
    page_title="Character Predictor",
    page_icon="🦸",
    layout="centered",
    initial_sidebar_state="collapsed"
)

#--------------------------------------------------------------
st.markdown(
    """
    <style>
    /* Comic-style title font + shadow */
    h1 {
        font-family: 'Bangers', cursive;
        font-size: 3rem !important;
        letter-spacing: 2px;
        text-transform: uppercase;
        text-align: center;
        color: #f1f5f9;
        text-shadow: 3px 3px 0 #000, 5px 5px 0 #f97316;
        margin-bottom: 0.5rem;
    }

    /* Comic-bubble style result badge */
    .comic-result {
        background-color: #1B5E20;
        color: #ffffff;
        padding: 15px;
        text-align: center;
        border-radius: 999px;
        font-size: 16px;
        border: 3px solid #bbf7d0;
        margin-top: 20px;
        box-shadow: 0 4px 0 #022c22;
    }

    /* Panel-style rounded comic image look */
    img {
        border-radius: 18px !important;
        box-shadow: 0 6px 0 #00000055;
    }
    </style>
    """,
    unsafe_allow_html=True
)
# -----------------------------------------------------

def parse_trait(name: str, value: str):
    if value is None or value == "":
        st.error(f"{name} is required.")
        return None

    try:
        val = int(value)
    except ValueError:
        st.error(f"{name} must be a whole number between 1 and 10.")
        return None

    if not 1 <= val <= 10:
        st.error(f"{name} must be between 1 and 10.")
        return None

    return val

st.markdown("<h1>Which Character Am I?</h1>", unsafe_allow_html=True)

st.write("Rate yourself from **1 to 10** for each trait, then choose your alignment.")

# Trait inputs
col1, col2 = st.columns(2)
with col1:
    strength_text = st.text_input("Strength (1–10)", value="")
    intelligence_text = st.text_input("Intelligence (1–10)", value="")
with col2:
    speed_text = st.text_input("Speed (1–10)", value="")
    combat_text = st.text_input("Combat Skill (1–10)", value="")

st.markdown("<br>", unsafe_allow_html=True)

alignment_label = st.selectbox(
    "Choose your Alignment",
    options=["Hero", "Anti-Hero", "Villain"],
    index=0,
)

alignment_map = {
    "Hero": 0,
    "Anti-Hero": 1,
    "Villain": 2,
}
alignment_num = alignment_map[alignment_label]

st.markdown("<br>", unsafe_allow_html=True)

# Centered button
col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    find_button = st.button("Find my character")

if find_button:
    strength = parse_trait("Strength", strength_text)
    speed = parse_trait("Speed", speed_text)
    intelligence = parse_trait("Intelligence", intelligence_text)
    combat = parse_trait("Combat Skill", combat_text)

    if None not in (strength, speed, intelligence, combat):
        user_df = pd.DataFrame(
            [{
                "Strength": strength,
                "Speed": speed,
                "Intelligence": intelligence,
                "Combat Skill": combat,
                "Alignment": alignment_num,
            }]
        )

        prediction = rf_model.predict(user_df)[0]

        # Comic-style result bubble
        st.markdown(
            f"""
            <div class="comic-result">
                You are most like: <span style="font-weight:600;">{prediction}</span>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # Image handling
        BASE_DIR = Path(__file__).parent
        IMAGE_DIR = BASE_DIR / "images"
        EXTS = [".jpg", ".jpeg", ".png"]

        image_path = None
        for ext in EXTS:
            candidate = IMAGE_DIR / f"{prediction}{ext}"
            if candidate.exists():
                image_path = candidate
                break

        if image_path:
            img = Image.open(image_path)
            img = img.resize((400, 600))

            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                st.image(img, caption=prediction, use_container_width=False)
        else:
            st.warning("No image available for this character.")
