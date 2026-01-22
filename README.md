# Capstone Project: Smart Career Advisor AI

## Overview
Welcome to your final challenge! The **Smart Career Advisor AI** is an end-to-end application designed to help users identify their ideal career paths using AI. You will build a system that:
1.  **Analyzes Textual Input**: Processes user resumes or skills descriptions.
2.  **Predicts Career Categories**: Uses a Machine Learning model to categorize skills.
3.  **Generates personalized Advice**: Uses a Generative AI model (LLM) to provide tailored career roadmaps.
4.  **Web Interface**: Provides a premium dashboard for user interaction.

## Features
- **Resume Parser**: Extracts key technical and soft skills.
- **Skill Classifier**: A Scikit-learn or TensorFlow model to map skills to roles.
- **AI Career Consultant**: Integrates with Gemini API to give specific advice.
- **Modern Dashboard**: Built with Streamlit for a fast, responsive UI.

## Project Structure
```text
capstone/
├── app.py             # Main Streamlit application
├── model/             # Trained ML models and saved weights
├── utils/             # Helper functions for parsing and AI calls
├── requirements.txt   # Project dependencies
└── README.md          # Project documentation
```

## How to Complete
1.  **Step 1**: Load your trained model from Week 2 (or a pre-trained one).
2.  **Step 2**: Implement the `Gemini` API call to generate career advice.
3.  **Step 3**: Design the UI in `app.py`.
4.  **Step 4**: Test with various inputs and deploy!

## Setup
```bash
pip install -r requirements.txt
streamlit run app.py
```
