# Heart Disease Predictor

A machine learning web application that predicts the likelihood of heart disease based on clinical features.

## Demo

![Demo Video](assets/demo_video.webp)

## Screenshots

### User Interface
![User Interface](assets/ui_screenshot.png)

### Model Accuracy
![Model Accuracy](assets/accuracy_ss.png)

## Overview

This project uses a Logistic Regression model trained on clinical data to predict heart disease. The model achieves an accuracy of **85.73%**. The web interface is built using Flask, HTML, CSS, and JavaScript, providing a simple and clean form for users to input their data and get instant predictions.

## Features Used for Prediction
* **Age**: Age of the patient (years)
* **Resting BP**: Resting blood pressure (mm Hg)
* **Cholesterol**: Serum cholesterol (mm/dl)
* **Fasting BS**: Fasting blood sugar
* **Max HR**: Maximum heart rate achieved
* **Oldpeak**: ST depression induced by exercise relative to rest
* **Sex**: Male (M) or Female (F)
* **Chest Pain Type**: ATA, NAP, ASY, or TA
* **Resting ECG**: Normal, ST, or LVH
* **Exercise Angina**: Yes (Y) or No (N)
* **ST Slope**: Up, Flat, or Down

## Setup and Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd heart_disease_predictor
   ```

2. **Install requirements:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Access the application:**
   Open your browser and navigate to `http://localhost:5000`
