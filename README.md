# AI Skill Gap Analyzer

**Project ID:** AI-SS-014  
**Student Code:** DAS013627  
**Organization:** Data Alcott Systems  
**Domain:** Student Support & Internship Management NLP

---

## 1. Project Overview

The AI Skill Gap Analyzer is a Python-based application that helps students identify their existing skills and compare them with the skills required for different career roles.

It uses Natural Language Processing (NLP) to extract skills from resume text, identify missing skills, calculate career readiness scores, and generate personalized learning recommendations.

The application also provides a web-based dashboard, visual charts, and downloadable PDF reports to help students understand their skill gaps and plan their career development.

## 2. Key Features

- **Skill Extraction:** Identifies technical and professional skills from resume text.
- **Skill Database:** Contains 58 skills organized into six categories.
- **Career Mapping:** Supports five different career roles.
- **Skill Gap Analysis:** Compares student skills with career requirements.
- **Readiness Scoring:** Calculates a career readiness percentage.
- **Proficiency Assessment:** Allows students to rate their proficiency in identified skills.
- **Personalized Recommendations:** Suggests missing skills to improve.
- **Learning Plan:** Organizes recommended skills into a weekly learning plan.
- **Data Visualization:** Generates charts for skill comparisons and readiness.
- **PDF Report Generation:** Creates downloadable skill gap analysis reports.
- **Web Dashboard:** Provides a browser-based interface using Flask.

## 3. Supported Career Roles

1. Python Developer
2. Data Analyst
3. Machine Learning Engineer
4. Web Developer
5. AI Engineer

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application |
| NLTK | NLP and text tokenization |
| Pandas | Data handling |
| Matplotlib | Data visualization |
| ReportLab | PDF report generation |
| Regular Expressions | Skill identification |
| HTML and CSS | Web interface |
| VS Code | Development environment |

## 5. Project Structure

```text
AI_SKILL_GAP_ANALYZER/
│
├── data/
├── reports/
├── screenshots/
│
├── templates/
│   ├── index.html
│   ├── analyze.html
│   ├── assessment.html
│   └── results.html
│
├── skill_database.py
├── skill_extractor.py
├── gap_analyzer.py
├── recommendation_engine.py
├── visualizer.py
├── report_generator.py
├── main.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md