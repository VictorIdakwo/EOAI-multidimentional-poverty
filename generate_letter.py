"""Generate a polished personal letter (.docx) for the Chalmers PhD application."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pathlib import Path

OUT = Path(__file__).parent / "Idakwo_Victor_PersonalLetter_Chalmers.docx"

# === Replace these placeholders with your final URLs before sending ===
LINKEDIN_POST_URL = "<<PASTE LINKEDIN POST URL HERE>>"
GITHUB_REPO_URL   = "<<PASTE GITHUB REPO URL HERE>>"

doc = Document()

# Page margins
for s in doc.sections:
    s.top_margin = Cm(2.0); s.bottom_margin = Cm(2.0)
    s.left_margin = Cm(2.2); s.right_margin = Cm(2.2)

# Default font
normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(11)

def para(text, bold=False, italic=False, size=11, align=None, space_after=4):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text)
    r.bold = bold; r.italic = italic
    r.font.size = Pt(size)
    return p

def hr():
    p = doc.add_paragraph("_" * 70)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(6)
    p.runs[0].font.color.rgb = RGBColor(0xBB, 0xBB, 0xBB)

# === Header ===
para("IDAKWO VICTOR IKO-OJO", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("University of Maiduguri, Borno State, Nigeria", size=10, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("Phone: +234 816 322 5311  |  Email: idakwovicks@gmail.com  |  idakwovicks@unimaid.edu.ng",
     size=10, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("LinkedIn: linkedin.com/in/victor-idakwo-8a838a12a  |  GitHub: github.com/VictorIdakwo  |  github.com/IDAKWOVICTOR",
     size=10, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("Google Scholar: scholar.google.com/citations?user=LGI28NYAAAAJ",
     size=10, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
hr()

# === Date & recipient ===
para("28 May 2026", space_after=2)
para("Chalmers University of Technology", bold=True, space_after=0)
para("Gothenburg, Sweden", space_after=10)

# === Subject line ===
para("Re: PhD Position — Earth Observation, Data Science and AI for Poverty Estimation in Africa",
     bold=True, space_after=10)

# === Salutation ===
para("Dear Members of the Selection Committee,", space_after=10)

# === Body ===
para(
    "I am writing to express my strong interest in the PhD position on Earth Observation, Data Science and AI "
    "for estimating multidimensional poverty in African communities. My academic and professional path has "
    "focused on understanding human–environment systems as spatial data processes — combining geospatial "
    "analytics, environmental modelling, and machine learning to interpret and predict real-world phenomena. "
    "Extending this work to estimate living conditions across Africa's villages and cities using deep learning "
    "on satellite imagery is exactly the trajectory I want my doctoral research to take.",
    space_after=8,
)

para(
    "Of the project's three objectives, Objective 1 — developing deep-learning methods that estimate "
    "multidimensional poverty from Sentinel-2 imagery across space and time — attracts me most. I see it as the "
    "scientific core on which Objectives 2 (resolution trade-off) and 3 (explainability) naturally depend: "
    "without a robust learned mapping from pixels to wellbeing, neither the cost–quality comparison nor the "
    "policy-facing interpretation can be meaningful. Coming from Nigeria and working daily with public-health "
    "and infrastructure data across Northern Nigeria, I also know first-hand how thin and uneven survey "
    "coverage is, and how transformative a scalable, satellite-based estimator of household wealth would be for "
    "decisions about clinic siting, vaccination logistics, and climate-resilience investment.",
    space_after=8,
)

para(
    "To test how well my background aligns with this agenda, I implemented a complete end-to-end demonstration "
    "of the project across eight African countries (Nigeria, Ethiopia, Kenya, Tanzania, Ghana, Malawi, Rwanda, "
    "Uganda). Using Meta's Relative Wealth Index as ground truth (queried directly from Google Earth Engine), I:",
    space_after=4,
)
for bullet in [
    "trained a 4-band (RGB + NIR) ResNet-18 regressor on Sentinel-2 patches with 5-fold cross-validation — "
    "addressing Objective 1;",
    "benchmarked the same architecture at Pléiades (2 m), Sentinel-2 (10 m) and Landsat (30 m) resolutions, "
    "profiling R², training time, peak memory and per-patch data volume to map the precision–cost Pareto "
    "frontier — addressing Objective 2;",
    "applied Grad-CAM, Occlusion Sensitivity and Integrated Gradients (Captum) to identify the spatial regions "
    "and spectral bands driving each prediction, and clipped per-country predicted-RWI surfaces to FAO GAUL "
    "national boundaries for honest, policy-ready visualisation — addressing Objective 3.",
]:
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(bullet); r.font.size = Pt(11)

para("", space_after=2)
para(
    "The full code, notebook, figures and results from this demonstration are openly available, and I have "
    "shared the methodology and findings on LinkedIn:",
    space_after=4,
)
para(f"   • GitHub repository: {GITHUB_REPO_URL}", space_after=2)
para(f"   • LinkedIn post: {LINKEDIN_POST_URL}", space_after=10)

para(
    "Academically, I hold two master's degrees — Urban and Regional Planning (specialising in GIS) and Urban "
    "and Regional Planning (specialising in Planning Information Technology) — giving me both the spatial-"
    "science foundations and the urban-systems perspective the project requires. My peer-reviewed work spans "
    "morphometric analysis of the River Donga watershed in Taraba State and GIS-based gully-erosion "
    "susceptibility mapping, both leveraging remote sensing on landscape-scale problems directly analogous to "
    "the patch-level inference at the heart of this project.",
    space_after=8,
)

para(
    "Professionally, my current role as Associate Manager, GIS / Data Analytics at eHealth Africa has given me "
    "production-grade experience in satellite imagery analysis, statistical modelling, field-survey design, and "
    "machine-learning pipelines for disease modelling and prediction across Northern Nigeria. As a Graduate "
    "Assistant at the University of Maiduguri, I have also developed GIS curricula and supervised students — "
    "experience that should translate well into the teaching component of a Chalmers doctorate.",
    space_after=8,
)

para(
    "I am especially drawn to Chalmers because the project sits at the intersection of three strands I am "
    "already pulling on independently: rigorous Earth-observation science, modern deep learning, and "
    "interpretability for public-policy decisions. Joining the group would let me deepen all three under "
    "world-class supervision and contribute back the African field perspective the work ultimately serves.",
    space_after=8,
)

para(
    "Thank you for considering my application. I would welcome the opportunity to discuss how my background, "
    "the demonstration project linked above, and my research interests fit your group's plans. I can be reached "
    "at +234 816 322 5311 or at idakwovicks@gmail.com / idakwovicks@unimaid.edu.ng at any time.",
    space_after=14,
)

# === Sign-off ===
para("Yours sincerely,", space_after=20)
para("Idakwo, Victor Iko-ojo", bold=True, space_after=0)

doc.save(OUT)
print(f"Letter written to: {OUT}")
print(f"File size: {OUT.stat().st_size / 1024:.1f} KB")
print(f"\nBefore sending, replace these placeholders in the document:")
print(f"  • {LINKEDIN_POST_URL}")
print(f"  • {GITHUB_REPO_URL}")