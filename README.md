
# 🛡️ PhishGuard AI

### AI-Powered Phishing URL Detection System

PhishGuard AI is a Python-based cybersecurity project that uses Machine Learning to classify URLs as potentially legitimate or phishing.

## ✨ Features

- User-friendly graphical interface
- URL scanning and analysis
- Machine Learning-based classification
- Random Forest algorithm
- URL feature extraction
- Phishing risk identification

## 🛠️ Technologies Used

- Python 3.13
- Tkinter
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Machine Learning

## 📂 Project Structure

```text
PhishGuard_AI/
│
├── phishguard_ai_gui.py
├── train_model.py
├── phishing_dataset.csv
└── phishing_model.pkl
```

## ⚙️ Installation

Install the required libraries:

```bash
py -m pip install pandas numpy scikit-learn joblib
```

## 🚀 How to Run

**Step 1:** Train the model.

```bash
py train_model.py
```

**Step 2:** Launch the application.

```bash
py phishguard_ai_gui.py
```

**Step 3:** Enter a URL and click SCAN WITH AI.

## 🧠 Machine Learning

PhishGuard uses the Random Forest classification algorithm to analyze URL features and predict whether a URL may be suspicious.

## ⚠️ Disclaimer

This is an educational cybersecurity prototype. Its dataset is small and illustrative. Predictions are experimental and do not guarantee website safety.

## 🔮 Future Enhancements

- Larger phishing datasets
- Improved model accuracy and evaluation
- Real-time threat intelligence
- Scan history
- Advanced URL analysis

## 👩‍💻 Developer

Created as a Python and Cybersecurity project.
## 🖥️ Application Preview

![PhishGuard AI Demo](phishguard-demo.png.png)
