# from flask import Flask, request, render_template
# from werkzeug.utils import secure_filename
# import joblib
# import os

# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # Max 5 MB

# # Load ML model
# model = joblib.load("model.pkl")

# # Allowed file types
# ALLOWED_EXTENSIONS = {'txt', 'pdf', 'jpg', 'png', 'docx', 'csv'}



# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# @app.route('/', methods=['GET', 'POST'])
# def index():
#     result = None
#     if request.method == 'POST':
#         if 'file' not in request.files:
#             result = "❌ No file part!"
#         else:
#             file = request.files['file']
#             if file.filename == '':
#                 result = "❌ No selected file!"
#             elif allowed_file(file.filename):
#                 filename = secure_filename(file.filename)
#                 filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#                 file.save(filepath)

#                 # Dummy feature extraction for ML model
#                 size = os.path.getsize(filepath)
#                 has_exe = 1 if filename.endswith('.exe') else 0
#                 has_script = 1 if filename.endswith('.js') else 0
#                 features = [[size, has_exe, has_script]]

#                 # ML prediction
#                 pred = model.predict(features)[0]
#                 result = "Unsafe File ⚠️" if pred == 1 else "Safe File ✅"
#             else:
#                 result = "❌ Unsupported file type!"
#     return render_template('index.html', result=result)

# if __name__ == '__main__':
#     os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
#     app.run(debug=True)



# from flask import Flask, render_template, request, jsonify, send_from_directory
# import os
# import joblib
# from werkzeug.utils import secure_filename

# app = Flask(__name__)

# UPLOAD_FOLDER = "uploads"
# ALLOWED_EXT = {"txt", "log"}
# MAX_SIZE = 2 * 1024 * 1024   # 2MB

# app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# model = joblib.load("model.pkl")

# history = []

# danger_keywords = [
#     "virus","malware","trojan","attack","payload",
#     "exploit","hacked","backdoor","ransomware"
# ]

# def find_danger_lines(text):
#     lines = text.splitlines()
#     result = []

#     for i, line in enumerate(lines):
#         for k in danger_keywords:
#             if k.lower() in line.lower():
#                 result.append({
#                     "line": i + 1,
#                     "text": line.strip(),
#                     "keyword": k
#                 })
#                 break
#     return result


# @app.route("/")
# def home():
#     return render_template("index.html")


# @app.route("/upload", methods=["POST"])
# def upload():

#     if "file" not in request.files:
#         return jsonify({"error": "No file uploaded"})

#     file = request.files["file"]

#     if file.filename == "":
#         return jsonify({"error": "No file selected"})

#     filename = secure_filename(file.filename)
#     ext = filename.rsplit(".",1)[-1].lower()

#     # file type check
#     if ext not in ALLOWED_EXT:
#         return jsonify({"error":"Only .txt and .log files allowed"})

#     # file size check
#     file.seek(0, os.SEEK_END)
#     size = file.tell()
#     file.seek(0)

#     if size > MAX_SIZE:
#         return jsonify({"error":"File too large (max 2MB)"})

#     path = os.path.join(UPLOAD_FOLDER, filename)
#     file.save(path)

#     try:
#         with open(path,"r",errors="ignore") as f:
#             content = f.read()
#     except:
#         return jsonify({"error":"Cannot read file"})

#     danger_lines = find_danger_lines(content)

#     feature = [len(danger_lines)]
#     prob = model.predict_proba([feature])[0][1]

#     score = round(prob * 100, 2)

#     is_danger = score >= 50

#     reasons = []
#     if danger_lines:
#         reasons.append("Suspicious keywords found in content")
#     if size > 1024*1024:
#         reasons.append("Large file size")

#     history.insert(0,{
#         "file":filename,
#         "score":score,
#         "status":"Dangerous" if is_danger else "Safe"
#     })

#     return jsonify({
#         "file": filename,
#         "danger": is_danger,
#         "score": score,
#         "reasons": reasons,
#         "danger_lines": danger_lines,
#         "download_allowed": not is_danger,
#         "history": history[:10]
#     })


# @app.route("/download/<name>")
# def download(name):
#     return send_from_directory(UPLOAD_FOLDER, name, as_attachment=True)


# if __name__ == "__main__":
#     app.run(debug=True)




# from flask import Flask, render_template, request
# import os
# import pickle
# import random

# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB limit

# ALLOWED_EXTENSIONS = {'txt', 'log', 'pdf', 'jpg', 'jpeg', 'png'}

# # Load ML model
# model = pickle.load(open('model.pkl', 'rb'))

# scan_history = []

# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# @app.route("/", methods=["GET", "POST"])
# def index():
#     global scan_history

#     if request.method == "POST":

#         if 'file' not in request.files:
#             return render_template("index.html", error="No file selected")

#         file = request.files['file']

#         if file.filename == '':
#             return render_template("index.html", error="No file selected")

#         if not allowed_file(file.filename):
#             return render_template(
#                 "index.html",
#                 error="❌ Invalid file type!",
#                 danger_score=100,
#                 status="Dangerous",
#                 reason="Unsupported file type uploaded.",
#                 highlight_area="File Extension",
#                 scan_history=scan_history
#             )

#         filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
#         file.save(filepath)

#         file_size = os.path.getsize(filepath)

#         # Dummy feature example (replace with real feature extraction if needed)
#         features = [file_size % 100, random.randint(0, 10)]

#         prediction = model.predict([features])[0]
#         proba = model.predict_proba([features])[0]

#         danger_score = round(max(proba) * 100, 2)
#         status = "Dangerous" if prediction == 1 else "Safe"

#         reason = "Suspicious pattern detected in file content." if prediction == 1 else "No suspicious content found."
#         highlight_area = "Random Content Section" if prediction == 1 else "None"

#         scan_history.append({
#             "file": file.filename,
#             "danger_score": danger_score,
#             "status": status
#         })

#         return render_template(
#             "index.html",
#             danger_score=danger_score,
#             status=status,
#             reason=reason,
#             highlight_area=highlight_area,
#             scan_history=scan_history
#         )

#     return render_template("index.html", scan_history=scan_history)


# if __name__ == "__main__":
#     app.run(debug=True)




import os
import joblib
import pickle
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads/'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB File Limit

# Ensure the upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# --- ROBUST MODEL LOADING ---
MODEL_PATH = 'model.pkl'
model = None

if os.path.exists(MODEL_PATH):
    try:
        model = joblib.load(MODEL_PATH)
        print("✅ Model loaded successfully with joblib.")
    except Exception as e:
        print(f"⚠️ Joblib failed: {e}. Trying pickle...")
        try:
            with open(MODEL_PATH, 'rb') as f:
                model = pickle.load(f)
            print("✅ Model loaded successfully with pickle.")
        except Exception as e2:
            print(f"❌ Critical Error: All loading methods failed: {e2}")
else:
    print(f"❌ Error: {MODEL_PATH} not found!")

# --- XAI EXPLANATION LOGIC ---
def get_risk_explanation(is_dangerous, filename, file_size, risk_score):
    reasons = []
    ext = os.path.splitext(filename)[1].lower()
    
    if ext in ['.exe', '.sh', '.bat', '.php', '.msi']:
        reasons.append("Executable or script file detected (High Risk Type).")
    
    if file_size > 10 * 1024 * 1024: # 10MB
        reasons.append("File size is unusually large, which can be a sign of hidden payloads.")
    
    if risk_score > 70:
        reasons.append(f"ML model flagged the filename pattern as {risk_score}% suspicious.")
    
    if not is_dangerous:
        if not reasons:
            reasons.append("No obvious risky patterns found. The file matches safe behavior profiles.")
        else:
            reasons.append("However, overall characteristics remain within safe limits.")
    
    return " ".join(reasons)

# --- ROUTES ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/scan', methods=['POST'])
def scan_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    filename = secure_filename(file.filename)
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(file_path)
    
    file_size = os.path.getsize(file_path)
    ext = os.path.splitext(filename)[1].lower()

    # Initial Variables
    risk_score = 10 
    is_dangerous = False

    # 1. ML Prediction Layer
    if model:
        try:
            # We pass [filename] as a list of strings to fix the .lower() error
            if hasattr(model, "predict_proba"):
                probs = model.predict_proba([filename])[0]
                # Assuming index 1 is 'Dangerous'
                risk_score = int(probs[1] * 100)
            else:
                prediction = model.predict([filename])[0]
                risk_score = 85 if (prediction == 1 or str(prediction).lower() == 'bad') else 15
        except Exception as e:
            print(f"Prediction Error: {e}")
            risk_score = 50

    # 2. Logic Overrides (Innovation Layer)
    # Force common files to be safe unless the score is extremely high
    safe_extensions = ['.pdf', '.png', '.jpg', '.jpeg', '.txt', '.docx']
    if ext in safe_extensions:
        if risk_score < 80:
            is_dangerous = False
            risk_score = min(risk_score, 25) # Calm down the score for safe types
    
    # Force dangerous scripts to be risky
    if ext in ['.exe', '.sh', '.bat', '.php', '.msi']:
        is_dangerous = True
        risk_score = max(risk_score, 90)

    # Final Decision Threshold
    if risk_score >= 70:
        is_dangerous = True

    explanation = get_risk_explanation(is_dangerous, filename, file_size, risk_score)
    
    return jsonify({
        "result": "Dangerous File" if is_dangerous else "Safe File",
        "explanation": explanation,
        "is_dangerous": is_dangerous,
        "risk_score": risk_score
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)



