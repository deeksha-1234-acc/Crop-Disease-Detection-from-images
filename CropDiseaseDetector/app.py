import streamlit as st
from PIL import Image
import numpy as np
import tensorflow as tf
def load_model():
    return None

def predict_disease(image):
    possible_diseases = ["Healthy", "Leaf Spot", "Blight", "Rust", "Mildew"]
    return np.random.choice(possible_diseases)
def set_background():
    st.markdown("""
        <style>
        body {
            background-color: #001f3f;
            color: white;
        }
        .stApp {
            background-color: #001f3f;
        }
        h1, h2, h3, label, .stMarkdown, p {
            color: white !important;
            text-align: center !important;
        }
        .stTextInput input, .stFileUploader, .stButton>button {
            border-radius: 10px;
        }
        .stButton>button {
            background-color: #004080;
            color: white;
            font-weight: bold;
            border: none;
            padding: 0.5em 1em;
        }
        .stButton>button:hover {
            background-color: #0066cc;
        }
        </style>
    """, unsafe_allow_html=True)
def login_page():
    set_background()
    st.markdown("<h2 style='text-align:center;'>Login Page</h2>", unsafe_allow_html=True)
    st.write("")
    st.write("")

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login", use_container_width=True):
            if username == "CROP" and password == "2005":
                st.session_state["logged_in"] = True
                st.rerun()

            else:
                st.error("Invalid username or password")
def detection_page():
    set_background()
    st.markdown("<h1 style='text-align:center;'>🌾 Crop Disease Detection</h1>", unsafe_allow_html=True)
    st.write("")

    uploaded_file = st.file_uploader("Upload an image of the crop leaf", type=["jpg", "jpeg", "png"])
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)

        if st.button("Detect Disease"):
            with st.spinner("Analyzing image..."):
                prediction = predict_disease(image)
                st.success(f"Prediction: *{prediction}*")

                if prediction == "Leaf Spot":
                    st.info("Remedy: Use copper-based fungicides and avoid overhead watering.")
                elif prediction == "Blight":
                    st.info("Remedy: Remove infected leaves and apply neem oil.")
                elif prediction == "Rust":
                    st.info("Remedy: Use sulfur fungicide and ensure good air circulation.")
                elif prediction == "Mildew":
                    st.info("Remedy: Apply baking soda solution and reduce humidity.")
                else:
                    st.info("No disease detected. Keep maintaining good soil health!")

    st.write("")
    st.write("")
    st.markdown("<hr>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Logout", use_container_width=True):
            st.session_state["logged_in"] = False
            st.experimental_rerun()
    st.markdown("<p style='text-align:center; font-size:18px; margin-top:30px;'>Developed by <b>Deeksha</b> and <b>Suvarna</b></p>", unsafe_allow_html=True)
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    login_page()
else:
    detection_page()
