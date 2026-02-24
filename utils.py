import os

def explain_file(file_path, prediction, confidence):
    ext = os.path.splitext(file_path)[1].lower()
    reasons = []

    if ext in ['.exe', '.bat', '.js']:
        reasons.append("Executable or script file detected")

    size_mb = os.path.getsize(file_path) / (1024 * 1024)
    if size_mb > 5:
        reasons.append("Large file size")

    if prediction == 1:
        reasons.append("ML model flagged this pattern as dangerous")

    risk = "Low"
    if prediction == 1 and size_mb > 5:
        risk = "High"
    elif prediction == 1:
        risk = "Medium"

    return reasons, risk
