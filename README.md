# AI Skill Gap Analyzer

An NLP-based web application that analyzes student resumes, identifies existing skills, detects skill gaps for selected career roles, and generates personalized learning recommendations.

## Project Overview

The AI Skill Gap Analyzer helps students understand how well their current technical skills match the requirements of their desired job role.

Users can enter their resume text, select a career role, assess their proficiency levels, and receive a detailed skill gap analysis with personalized recommendations.

The application also generates visual charts and a downloadable PDF report.

## Features

- Resume text input and skill extraction using NLP.
- Supports more than 50 technical and professional skills.
- Supports five different career roles.
- Identifies matched and missing required skills.
- Identifies matched and missing preferred skills.
- Self-reported skill proficiency assessment.
- Career readiness score calculation.
- Personalized learning recommendations.
- Three-week learning plan.
- Skill gap visualization using charts.
- Downloadable PDF report.
- Interactive Flask web interface.

## Supported Career Roles

1. Python Developer
2. Data Analyst
3. Machine Learning Engineer
4. Web Developer
5. AI Engineer

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NLTK | Natural Language Processing |
| Pandas | Data handling |
| Matplotlib | Data visualization |
| Flask | Web application |
| ReportLab | PDF report generation |
| HTML | Web page structure |
| CSS | Web page styling |

## Project Structure

```text
AI_SKILL_GAP_ANALYZER/
│
├── app.py
├── main.py
├── skill_database.py
├── skill_extractor.py
├── gap_analyzer.py
├── recommendation_engine.py
├── visualizer.py
├── report_generator.py
│
├── templates/
│   ├── index.html
│   ├── analyze.html
│   ├── assessment.html
│   └── results.html
│
├── reports/
│   ├── readiness_chart.png
│   ├── skill_comparison_chart.png
│   └── missing_skills_chart.png
│
├── screenshots/
│   ├── 01_homepage.png
│   ├── 02_resume_input.png
│   ├── 03_skill_assessment.png
│   ├── 04_skill_gap_results.png
│   ├── 05_learning_recommendations.png
│   ├── 06_skill_visualizations.png
│   └── 07_pdf_report.png
│
├── requirements.txt
├── README.md
└── .gitignoregit 