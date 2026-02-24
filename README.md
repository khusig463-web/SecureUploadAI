# SecureUploadAI

**Secure File Upload Portal** with **ML-powered file safety detection**.  
Built using **Flask (Python)** + **RandomForest ML model** + **HTML/CSS/JS frontend**.

---

## 🌟 Features

- Upload files safely with type and size validation  
- ML-based prediction: **Safe ✅ / Unsafe ⚠️**  
- Animated background and responsive UI  
- Dynamic error messages for unsupported or large files  
- Displays prediction results on the webpage  

---

## 🧠 How ML Works

1. **Input Features:**
   - `size` → file size in bytes  
   - `has_exe` → 1 if file is `.exe`, else 0  
   - `has_script` → 1 if file is `.js`, else 0  

2. **ML Model:**
   - RandomForestClassifier trained on synthetic dataset  
   - Predicts **safe vs unsafe**  
   - Helps prevent malicious file uploads beyond static validation  

---

## 📂 Folder Structure


SecureUploadAI/
│
├── app.py # Flask backend
├── model.pkl # Trained ML model
├── utils.py
├── uploads/ # Uploaded files (ignored in GitHub)
├── templates/
│ └── index.html # HTML frontend
├── static/
│ ├── style.css # CSS (animated background + UI)
│ └── script.js # JS for frontend
└── README.md
