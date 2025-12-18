# 🦸 Superhero Character Predictor

An interactive machine learning application that predicts which superhero character you are most similar to based on your personal traits and moral alignment.

This project was created as a **capstone project** and demonstrates the full machine learning workflow — from model training to deployment in a user-facing web application.

---

## 📌 Project Overview

The Superhero Character Predictor uses a trained **Random Forest classification model** to match users with a superhero character. Users rate themselves on several traits and choose an alignment, and the model generates a prediction in real time through a Streamlit web interface.

### Input Features
- Strength (1–10)
- Speed (1–10)
- Intelligence (1–10)
- Combat Skill (1–10)
- Alignment (Hero, Anti-Hero, Villain)

### Output
- Predicted superhero character

---

## 🧠 Machine Learning Model

- Algorithm: Random Forest Classifier  
- Type: Supervised Learning (Classification)  
- Training and evaluation performed in `Notebook.ipynb`  
- Trained model saved as `rf_model.pkl` and loaded by the Streamlit app  

---

## 🖥️ Streamlit Web Application

The Streamlit application provides an interactive interface where users can:
- Enter trait values
- Select a moral alignment
- Receive a real-time character prediction

The application loads the pre-trained model and performs predictions without retraining.

---

## 📂 Repository Files

| File | Description |
|------|------------|
| `Notebook.ipynb` | Data exploration, preprocessing, model training, and evaluation |
| `app_streamlit.py` | Streamlit web application for user interaction |
| `rf_model.pkl` | Serialized trained Random Forest model |
