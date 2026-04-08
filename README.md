❤️ Heart Disease Prediction System

🚀 Overview

This project builds a machine learning model to predict the presence of heart disease based on patient medical data.
It demonstrates a complete end-to-end ML pipeline, including preprocessing, model training, evaluation, and prediction.

---

🎯 Objective

- Predict whether a patient has heart disease (0 = No, 1 = Yes)
- Analyze medical features affecting heart disease
- Evaluate model using multiple performance metrics

---

<pre>
📂 Project Structure

heart-disease-prediction/
├── data/
│   └── heart.csv
├── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── evaluate.py
│   ├── predict.py
├── models/
│   └── model.pkl
├── main.py
├── requirements.txt
└── README.md
</pre>

---

🧠 Tech Stack

- Language: Python
- Libraries: Pandas, NumPy, Scikit-learn
- Model: Random Forest Classifier
- Tools: VS Code, Git, GitHub

---

⚙️ Workflow

1. Data Loading
2. Data Cleaning & Preprocessing
3. Feature Scaling
4. Model Training (Random Forest)
5. Model Evaluation
6. Prediction on new data

---

📊 Evaluation Metrics

- Accuracy → Overall correctness
- Precision → Correct positive predictions
- Recall → Important in healthcare (detects disease cases)
- F1 Score → Balance of precision & recall
- ROC-AUC → Model performance

---

🔥 Key Insight

In healthcare problems:

👉 Recall is more important than accuracy
Because missing a disease case can be dangerous.

---

▶️ How to Run

git clone https://github.com/your-username/heart-disease-prediction.git
cd heart-disease-prediction
pip install -r requirements.txt
python main.py

---

🔮 Example Output

Accuracy: 0.xx
Precision: 0.xx
Recall: 0.xx
F1 Score: 0.xx
ROC-AUC: 0.xx

Prediction: [0 or 1]

---

📈 Features

- Clean modular code structure
- Multiple evaluation metrics
- Model saving using joblib
- Scalable ML pipeline

---

🔧 Future Improvements

- Add XGBoost for better performance
- Hyperparameter tuning (GridSearchCV)
- Build Streamlit web app
- Deploy using Flask / FastAPI

---

💼 Interview Highlights

- End-to-end ML pipeline implementation
- Strong understanding of evaluation metrics
- Real-world healthcare use case
- Feature scaling and model optimization

---

👨‍💻 Author

Darshan Kurali
AI & Data Science Enthusiast
