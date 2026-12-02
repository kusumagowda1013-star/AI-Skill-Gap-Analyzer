# AI Skill Gap Analyzer

**Project ID:** AI-SS-014  
**Student Code:** DAS013627  
**Organization:** Data Alcott Systems  
**Domain:** Student Support & Internship Management NLP

## 1. Project Overview

The AI Skill Gap Analyzer is a Python-based application that helps students identify the skills they currently possess and compare them with the skills required for different career roles.

The application extracts skills from student-provided resume text using Natural Language Processing (NLP), identifies missing skills, calculates career readiness scores, and generates personalized learning recommendations.

It also creates visual charts and a PDF report to help students understand their skill gaps and plan their career development.

## 2. Key Features

- **Skill Extraction:** Identifies technical and professional skills from resume text.
- **Skill Database:** Contains 58 skills organized into six categories.
- **Career Mapping:** Supports five career roles.
- **Skill Gap Analysis:** Compares student skills with career requirements.
- **Readiness Scoring:** Calculates a career readiness percentage.
- **Proficiency Assessment:** Allows students to report their proficiency level for each identified skill.
- **Personalized Recommendations:** Suggests missing skills to improve.
- **Learning Plan:** Organizes recommended skills into a weekly learning plan.
- **Data Visualization:** Generates charts to display skill comparisons and readiness.
- **PDF Report Generation:** Creates a downloadable-style PDF report containing analysis results and recommendations.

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
| NLTK | Text tokenization and NLP support |
| Pandas | Data handling |
| Matplotlib | Data visualization |
| ReportLab | PDF report generation |
| Regular Expressions | Skill identification |
| VS Code | Development environment |

## 5. Project Structure

```text
AI_SKILL_GAP_ANALYZER/
│
├── data/
│
├── reports/
│
├── screenshots/
│
├── .venv/
│
├── skill_database.py
├── skill_extractor.py
├── gap_analyzer.py
├── recommendation_engine.py
├── visualizer.py
├── report_generator.py
├── main.py
│
└── README.md
```

## 6. Installation and Setup

### Prerequisites

- Python 3.10 or later
- Visual Studio Code
- pip package manager

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd AI_SKILL_GAP_ANALYZER
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
pip install nltk pandas matplotlib reportlab
```

### Step 6: Run the Application

```bash
python main.py
```

## 7. How the Application Works

1. The student enters resume text or their skills.
2. The NLP-based skill extractor identifies available skills.
3. The student selects a target career role.
4. The student provides self-reported proficiency levels.
5. The gap analyzer compares student skills with career requirements.
6. The application calculates the career readiness score.
7. The recommendation engine identifies missing skills and creates a learning plan.
8. Matplotlib generates visual charts.
9. ReportLab generates a PDF report containing the analysis.

## 8. Output and Reports

The application generates:

- Career readiness chart.
- Student skill comparison chart.
- Missing skills chart.
- Personalized skill recommendations.
- Weekly learning plan.
- PDF skill gap analysis report.

Generated charts and reports are stored in the `reports/` directory.

## 9. Future Enhancements

Potential improvements include:

- Resume PDF and DOCX upload support.
- Web-based dashboard.
- Integration with online learning resources.
- Career trend analysis.
- More career roles and skill categories.
- Advanced NLP-based skill extraction.

## 10. Project Information

**Project Name:** AI Skill Gap Analyzer  
**Task ID:** AI-SS-014  
**Student Code:** DAS013627  
**Organization:** Data Alcott Systems

---

*This project was developed as part of the Data Alcott Systems internship task.*