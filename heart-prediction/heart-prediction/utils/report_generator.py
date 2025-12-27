from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import re

def clean_text(text):
    # Remove emojis and unsupported Unicode characters
    return re.sub(r'[^\x00-\x7F]+', '', text)

def generate_pdf_report(prediction, tips):
    filename = "heart_report.pdf"
    c = canvas.Canvas(filename, pagesize=letter)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(100, 750, "Heart Disease Prediction Report")

    c.setFont("Helvetica", 12)
    c.drawString(100, 720, f"Prediction: {clean_text(prediction)}")

    c.drawString(100, 690, "Health Recommendations:")
    y = 670
    for tip in tips:
        c.drawString(120, y, f"- {clean_text(tip)}")
        y -= 20

    c.save()
    return filename
