import random
import re

# Common fraud indicators
SUSPICIOUS_KEYWORDS = [
    "free", "win", "bonus", "lottery", "urgent", "click",
    "verify", "password", "otp", "bank", "account",
    "limited", "offer", "claim", "reward"
]

SUSPICIOUS_FILE_WORDS = [
    "invoice", "payment", "kyc", "refund",
    "receipt", "alert", "screenshot"
]

ALLOWED_FILE_TYPES = [
    "jpg", "jpeg", "png", "pdf", "doc", "docx"
]


def analyze_url(url: str):
    risk = 0
    reasons = []

    # URL structure check
    if not url.startswith("http"):
        risk += 30
        reasons.append("Invalid or unsafe URL structure")

    # Suspicious keywords in URL
    for word in SUSPICIOUS_KEYWORDS:
        if word in url.lower():
            risk += 10
            reasons.append(f"Suspicious keyword in URL: '{word}'")

    # Shortened URLs (very common in scams)
    if re.search(r"(bit\.ly|tinyurl|t\.co)", url):
        risk += 20
        reasons.append("URL shortening service detected")

    return risk, reasons


def analyze_text(text: str):
    """
    Text can come from:
    - URL preview text
    - Extracted text from screenshots (OCR in future)
    - PDF text (future upgrade)
    """
    risk = 0
    reasons = []

    for word in SUSPICIOUS_KEYWORDS:
        if word in text.lower():
            risk += 8
            reasons.append(f"Suspicious phrase detected: '{word}'")

    # Urgency patterns
    if "within 24 hours" in text.lower() or "immediately" in text.lower():
        risk += 15
        reasons.append("Urgency-based manipulation detected")

    return risk, reasons


def analyze_file(filename: str):
    risk = 0
    reasons = []

    if "." in filename:
        ext = filename.split(".")[-1].lower()
        if ext not in ALLOWED_FILE_TYPES:
            risk += 25
            reasons.append("Unsupported or risky file type")

    for word in SUSPICIOUS_FILE_WORDS:
        if word in filename.lower():
            risk += 10
            reasons.append(f"Sensitive keyword in file name: '{word}'")

    return risk, reasons


def calculate_result(total_risk):
    """
    Convert risk score into user-friendly output
    """
    noise = random.randint(-5, 10)
    confidence = min(95, max(10, total_risk + noise))

    status = "FRAUDULENT" if confidence >= 60 else "LEGITIMATE"

    return status, confidence


def analyze_input(url=None, text=None, filename=None):
    total_risk = 0
    all_reasons = []

    if url:
        r, rs = analyze_url(url)
        total_risk += r
        all_reasons.extend(rs)

    if text:
        r, rs = analyze_text(text)
        total_risk += r
        all_reasons.extend(rs)

    if filename:
        r, rs = analyze_file(filename)
        total_risk += r
        all_reasons.extend(rs)

    if not all_reasons:
        all_reasons.append("No major fraud indicators detected")

    status, confidence = calculate_result(total_risk)

    return {
        "status": status,
        "confidence": confidence,
        "risk_score": total_risk,
        "reasons": all_reasons
    }
