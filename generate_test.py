from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import arabic_reshaper
from bidi.algorithm import get_display
import re

OUT = "Grade10_Mathematics_Test_50_Marks.pdf"
pdfmetrics.registerFont(TTFont("DejaVu", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Urdu", "/usr/share/fonts/truetype/noto/NotoNaskhArabic-Regular.ttf"))

def urdu(s):
    # Keep Urdu lines Urdu-only. Digits are converted to Urdu numerals;
    # formulas, Latin words and operators remain in the separate English line.
    s = s.translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))
    s = re.sub(r"[A-Za-z]+|[=+\\-()/²°√½×|.,:;]", " ", s)
    return get_display(arabic_reshaper.reshape(s))

styles = getSampleStyleSheet()
title = ParagraphStyle("T", fontName="DejaVu-Bold", fontSize=14, leading=16, alignment=TA_CENTER, textColor=HexColor("#183153"), spaceAfter=2)
sub = ParagraphStyle("S", fontName="DejaVu-Bold", fontSize=12, leading=14, alignment=TA_CENTER, textColor=HexColor("#183153"), spaceAfter=4)
sec = ParagraphStyle("Sec", fontName="DejaVu-Bold", fontSize=12, leading=14, textColor=HexColor("#183153"), spaceBefore=3, spaceAfter=2)
body = ParagraphStyle("B", fontName="DejaVu", fontSize=11, leading=12.6, spaceAfter=1)
ur = ParagraphStyle("U", fontName="Urdu", fontSize=13, leading=16, alignment=2, rightIndent=3*mm, leftIndent=3*mm, spaceAfter=2)
small = ParagraphStyle("Sm", fontName="DejaVu", fontSize=11, leading=12)
story = [Paragraph("THE NATION SCHOOL", title),
         Paragraph("MATHEMATICS - CLASS 10", sub),
         Paragraph("TEST PAPER | CHAPTERS 1, 2 &amp; 7", sub)]
meta = [
 [Paragraph("<b>Time:</b> 1 Hour 30 Minutes", small), Paragraph("<b>Maximum Marks:</b> 50", small)],
 [Paragraph("<b>Name:</b> __________________________", small), Paragraph("<b>Roll No:</b> ______________", small)]
]
t=Table(meta,colWidths=[92*mm,82*mm],rowHeights=[16,16])
t.setStyle(TableStyle([("BOX",(0,0),(-1,-1),0.6,HexColor("#7890a8")),("INNERGRID",(0,0),(-1,-1),0.3,HexColor("#c5ced8")),("VALIGN",(0,0),(-1,-1),"MIDDLE"),("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5)]))
story += [t, Spacer(1,3)]

def bilingual(en, urdu_text, gap=1):
    # English and Urdu are placed in distinct rows, never mixed in one line.
    pair = Table([[Paragraph(en, body)],
                  [Paragraph(urdu(urdu_text), ur)]],
                 colWidths=[178*mm])
    pair.setStyle(TableStyle([
        ("BACKGROUND", (0,1), (0,1), HexColor("#f1f5f9")),
        ("BOX", (0,0), (-1,-1), 0.35, HexColor("#d7e0e8")),
        ("LINEBELOW", (0,0), (-1,0), 0.25, HexColor("#d7e0e8")),
        ("LEFTPADDING", (0,0), (-1,-1), 4),
        ("RIGHTPADDING", (0,0), (-1,-1), 4),
        ("TOPPADDING", (0,0), (-1,-1), 2),
        ("BOTTOMPADDING", (0,0), (-1,-1), 2),
    ]))
    story.append(pair)
    if gap: story.append(Spacer(1,gap))

story += [Paragraph("SECTION A - MCQs (6 × 1 = 6)",sec),
          Paragraph(urdu("حصہ الف - کثیر الانتخابی سوالات (6 × 1 = 6)"),ur),
          Paragraph("Choose the correct option.",small),
          Paragraph(urdu("درست جواب منتخب کریں۔"),ur)]
mcqs = [
("The value of i² is: (A) 1 &nbsp; (B) −1 &nbsp; (C) i &nbsp; (D) 0","i² کی قیمت کیا ہے؟ (A) 1 (B) −1 (C) i (D) 0"),
("The real part of 5 − 3i is: (A) −3 &nbsp; (B) 3 &nbsp; (C) 5 &nbsp; (D) −5","5 − 3i کا حقیقی حصہ کیا ہے؟ (A) −3 (B) 3 (C) 5 (D) −5"),
("The standard form of a quadratic equation is: (A) ax+b=0 &nbsp; (B) ax²+bx+c=0 &nbsp; (C) ax³+b=0 &nbsp; (D) x+y=0","مربع مساوات کی معیاری شکل کون سی ہے؟ (A) ax+b=0 (B) ax²+bx+c=0 (C) ax³+b=0 (D) x+y=0"),
("The discriminant of x² − 5x + 6 = 0 is: (A) 1 &nbsp; (B) 5 &nbsp; (C) 6 &nbsp; (D) 25","x² − 5x + 6 = 0 کا ممیز کیا ہے؟ (A) 1 (B) 5 (C) 6 (D) 25"),
("sin 30° is: (A) 0 &nbsp; (B) 1 &nbsp; (C) 1/2 &nbsp; (D) √3/2","sin 30° کی قیمت ہے: (A) 0 (B) 1 (C) 1/2 (D) √3/2"),
("The Law of Sines is: (A) a/sin A=b/sin B=c/sin C &nbsp; (B) a²=b²+c² &nbsp; (C) A+B=90° &nbsp; (D) ab/2","قانونِ جیب کون سا ہے؟ (A) a/sin A=b/sin B=c/sin C (B) a²=b²+c² (C) A+B=90° (D) ab/2")
]
for i,(e,u) in enumerate(mcqs,1): bilingual(f"<b>{i}.</b> {e}",u,0.4)

story += [Paragraph("SECTION B - SHORT QUESTIONS (Attempt any SIX) (6 × 2 = 12)",sec),
          Paragraph(urdu("حصہ ب - مختصر سوالات (کوئی سے چھ حل کریں) (6 × 2 = 12)"),ur)]
shorts = [
("Define a complex number. Identify its real and imaginary parts in 7 + 4i.","مختلط عدد کی تعریف کریں۔ 7 + 4i کے حقیقی اور خیالی حصے بتائیں۔"),
("Simplify: (3 + 2i) + (4 − 5i).","سادہ کریں: (3 + 2i) + (4 − 5i)۔"),
("Find the additive inverse of 6 − 3i.","6 − 3i کا جمعی معکوس معلوم کریں۔"),
("Write 2x(x − 3) = 4 in standard form.","2x(x − 3) = 4 کو معیاری شکل میں لکھیں۔"),
("Solve by factorization: x² − 5x + 6 = 0.","تجزیہ کے طریقے سے حل کریں: x² − 5x + 6 = 0۔"),
("Write the formulae for the sum and product of roots of ax² + bx + c = 0.","ax² + bx + c = 0 کے roots کے مجموعے اور حاصلِ ضرب کے فارمولے لکھیں۔"),
("Write sin 0°, cos 0°, sin 90° and cos 90°.","sin 0°، cos 0°، sin 90° اور cos 90° کی قیمتیں لکھیں۔"),
("State the Law of Cosines for side c of a triangle.","مثلث کے ضلع c کے لیے قانونِ کوسائن بیان کریں۔")
]
for i,(e,u) in enumerate(shorts,1): bilingual(f"<b>{i}.</b> {e}",u,0.6)

story += [PageBreak(), Paragraph("SECTION C - LONG QUESTIONS (Attempt any FOUR)",sec),
          Paragraph(urdu("حصہ ج - تفصیلی سوالات (کوئی سے چار حل کریں)"),ur),
          Paragraph("<b>Each question carries 8 marks. Each part carries 4 marks. (4 × 8 = 32)</b>",body),
          Paragraph(urdu("ہر سوال کے 8 نمبر ہیں۔ ہر حصہ 4 نمبروں کا ہے۔ (4 × 8 = 32)"),ur)]
longs = [
("Q1. Chapter 1 - Complex Numbers","سوال 1۔ باب 1 - مختلط اعداد",[
("(a) Multiply: (2 + 3i)(4 − i).","(الف) ضرب دیں: (2 + 3i)(4 − i)۔"),
("(b) Express (3 + 2i)/(1 − i) in the form a + bi.","(ب) (3 + 2i)/(1 − i) کو a + bi کی شکل میں لکھیں۔")]),
("Q2. Chapter 2 - Quadratic Equations","سوال 2۔ باب 2 - مربع مساوات",[
("(a) Solve by completing the square: x² + 6x + 5 = 0.","(الف) مربع مکمل کرنے کے طریقے سے حل کریں: x² + 6x + 5 = 0۔"),
("(b) Solve by the quadratic formula: 2x² − 3x − 2 = 0.","(ب) مربع مساوات کے فارمولے سے حل کریں: 2x² − 3x − 2 = 0۔")]),
("Q3. Chapter 2 - Roots and Coefficients","سوال 3۔ باب 2 - roots اور coefficients",[
("(a) Find the sum and product of roots of 2x² − 7x + 3 = 0 without solving it.","(الف) حل کیے بغیر 2x² − 7x + 3 = 0 کے roots کا مجموعہ اور حاصلِ ضرب معلوم کریں۔"),
("(b) Form a quadratic equation whose roots are 2 and −3.","(ب) ایسی مربع مساوات بنائیں جس کے roots 2 اور −3 ہوں۔")]),
("Q4. Chapter 7 - Law of Sines","سوال 4۔ باب 7 - قانونِ جیب",[
("In triangle ABC, A = 30°, B = 45° and side a = 8 cm. (a) Find angle C. (b) Find side b using the Law of Sines.","مثلث ABC میں A = 30°، B = 45° اور ضلع a = 8 cm ہے۔ (الف) زاویہ C معلوم کریں۔ (ب) قانونِ جیب سے ضلع b معلوم کریں۔")]),
("Q5. Chapter 7 - Law of Cosines and Area","سوال 5۔ باب 7 - قانونِ کوسائن اور رقبہ",[
("(a) In a triangle, a = 5 cm, b = 7 cm and included angle C = 60°. Find side c using the Law of Cosines.","(الف) ایک مثلث میں a = 5 cm، b = 7 cm اور درمیانی زاویہ C = 60° ہے۔ قانونِ کوسائن سے ضلع c معلوم کریں۔"),
("(b) Find the area of the same triangle using Area = ½ ab sin C.","(ب) اسی مثلث کا رقبہ Area = ½ ab sin C کے فارمولے سے معلوم کریں۔")])
]
for title_en,title_ur,parts in longs:
    story.append(Spacer(1,4))
    story.append(Paragraph(f"<b>{title_en}</b> &nbsp; <b>(8)</b>",body))
    story.append(Paragraph(urdu(title_ur),ur))
    for e,u in parts: bilingual(e,u,1)
story += [Spacer(1,3),Paragraph("<b>Note:</b> Attempt the required number of questions only. All questions are bilingual.",small),
          Paragraph(urdu("نوٹ: صرف مطلوبہ تعداد میں سوالات حل کریں۔ تمام سوالات انگریزی اور اردو دونوں زبانوں میں ہیں۔"),ur)]

def footer(c,doc):
    c.saveState(); c.setFont("DejaVu",8); c.setFillColor(HexColor("#536579"))
    c.drawCentredString(A4[0]/2,8*mm,f"Class 10 Mathematics | Page {doc.page}")
    c.restoreState()
doc=SimpleDocTemplate(OUT,pagesize=A4,rightMargin=16*mm,leftMargin=16*mm,topMargin=8*mm,bottomMargin=13*mm)
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(f"Created {OUT}")
