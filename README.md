# ❤️ Heart Disease Prediction System

An AI-powered **Heart Disease Prediction Web Application** built using Python, Machine Learning, and Streamlit. The application uses a **K-Nearest Neighbors (KNN)** classification model to predict the likelihood of heart disease based on user-provided medical parameters.

The application provides an interactive healthcare dashboard with an animated ECG heartbeat, patient input fields, vital statistics, and real-time prediction results.

## 🚀 Features

- **Machine Learning Prediction:** Uses a trained KNN classification model.
- **Interactive Dashboard:** Modern and responsive Streamlit frontend.
- **ECG Animation:** Animated heartbeat visualization.
- **Patient Information:** Collects age and sex.
- **Medical Parameters:** Accepts cardiovascular health-related inputs.
- **Data Preprocessing:** Uses a saved Standard Scaler for feature scaling.
- **Feature Alignment:** Automatically handles missing one-hot encoded columns and maintains the expected feature order.
- **Instant Results:** Displays the model's prediction through an intuitive interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application frontend |
| Pandas | Data manipulation |
| Scikit-learn | Machine learning and preprocessing |
| Joblib | Saving and loading trained models |
| HTML & CSS | Frontend styling and animations |

## 🧠 Machine Learning Model

The project uses a **K-Nearest Neighbors (KNN)** classifier.

### Input Features

The model takes the following parameters:

- Age
- Sex
- Chest Pain Type
- Resting Blood Pressure
- Cholesterol
- Fasting Blood Sugar
- Resting ECG
- Maximum Heart Rate
- Exercise-Induced Angina
- Oldpeak (ST Depression)
- ST Slope

### Prediction Pipeline

1. Collect user input through Streamlit.
2. Convert categorical features into the expected one-hot encoded format.
3. Create a Pandas DataFrame.
4. Align input columns with the original training feature columns.
5. Apply the saved Standard Scaler.
6. Pass the processed input to the trained KNN model.
7. Display the prediction result.

## 📂 Project Structure

```text
Heart-Disease-Prediction/
│
├── app.py              # Streamlit application
├── KNN_heart.pkl       # Trained KNN model
├── scaler.pkl          # Saved feature scaler
├── columns.pkl         # Expected training columns
│
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Heart-Disease-Prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd Heart-Disease-Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 📦 Requirements

Create a `requirements.txt` file containing:

```text
streamlit
pandas
scikit-learn
joblib
```

## 📸 Application Preview

_Add screenshots of your application here._

You can add screenshots using:

```markdown
![Dashboard](screenshots/dashboard.png)
```

## 🔮 Future Improvements

- Display prediction probability using `predict_proba()`.
- Add interactive heart-rate and health parameter visualizations.
- Improve model performance through hyperparameter tuning.
- Compare multiple classification algorithms.
- Deploy the application using Streamlit Community Cloud.
- Add downloadable prediction reports.

## ⚠️ Disclaimer

This project is developed for educational and machine learning demonstration purposes only. Its predictions are not medical diagnoses and should not be used as a substitute for professional medical advice, diagnosis, or treatment.

## 👨‍💻 Author

**Ved Pathak**

GitHub: [@vedpathak128](https://github.com/vedpathak128)

---

⭐ If you find this project interesting, consider giving it a star!
