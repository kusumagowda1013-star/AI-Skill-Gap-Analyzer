"""
Skill Database
AI Skill Gap Analyzer - AI-SS-014

Stores skill categories, skill aliases, and career requirements.
"""

# --------------------------------------------------
# 1. SKILL CATEGORIES
# --------------------------------------------------

SKILL_CATEGORIES = {
    "Programming": [
        "Python", "Java", "C", "C++", "C#", "JavaScript",
        "TypeScript", "PHP", "R", "Go", "SQL"
    ],

    "Web Development": [
        "HTML", "CSS", "React", "Angular", "Node.js",
        "Flask", "Django", "REST API", "Bootstrap"
    ],

    "Data Science and AI": [
        "Machine Learning", "Deep Learning", "Data Analysis",
        "Data Visualization", "Natural Language Processing",
        "Artificial Intelligence", "Pandas", "NumPy",
        "TensorFlow", "PyTorch", "Scikit-learn",
        "Statistics", "Matplotlib"
    ],

    "Database and Cloud": [
        "MySQL", "PostgreSQL", "MongoDB", "SQLite",
        "AWS", "Microsoft Azure", "Google Cloud",
        "Docker", "Kubernetes"
    ],

    "Tools and Development": [
        "Git", "GitHub", "Linux", "VS Code",
        "Jupyter Notebook", "Power BI", "Tableau",
        "Microsoft Excel", "Postman"
    ],

    "Professional Skills": [
        "Communication", "Problem Solving",
        "Teamwork", "Critical Thinking",
        "Time Management", "Leadership",
        "Adaptability"
    ]
}


# --------------------------------------------------
# 2. SKILL ALIASES
# --------------------------------------------------

# Different names that may represent the same skill.

SKILL_ALIASES = {
    "python": ["python programming", "py"],
    "javascript": ["js", "ecmascript"],
    "typescript": ["ts"],
    "c++": ["cpp"],
    "c#": ["c sharp", "csharp"],
    "machine learning": ["ml"],
    "deep learning": ["dl"],
    "artificial intelligence": ["ai"],
    "natural language processing": ["nlp"],
    "data analysis": ["data analytics"],
    "data visualization": ["data viz"],
    "scikit-learn": ["sklearn"],
    "node.js": ["nodejs", "node js"],
    "react": ["react.js", "reactjs"],
    "angular": ["angular.js", "angularjs"],
    "rest api": ["restful api", "rest apis"],
    "microsoft azure": ["azure"],
    "google cloud": ["gcp", "google cloud platform"],
    "aws": ["amazon web services", "amazon web services (aws)"],
    "microsoft excel": ["excel"],
    "power bi": ["powerbi"],
    "postgresql": ["postgres"],
    "jupyter notebook": ["jupyter"]
}


# --------------------------------------------------
# 3. JOB ROLE REQUIREMENTS
# --------------------------------------------------

JOB_ROLES = {

    "Python Developer": {
        "required": [
            "Python", "SQL", "Git", "Problem Solving",
            "REST API", "Flask"
        ],
        "preferred": [
            "Django", "PostgreSQL", "Docker",
            "Linux", "GitHub"
        ]
    },

    "Data Analyst": {
        "required": [
            "Python", "SQL", "Data Analysis",
            "Microsoft Excel", "Statistics",
            "Data Visualization"
        ],
        "preferred": [
            "Power BI", "Tableau", "Pandas",
            "NumPy", "Communication"
        ]
    },

    "Machine Learning Engineer": {
        "required": [
            "Python", "Machine Learning",
            "Statistics", "Scikit-learn",
            "NumPy", "Pandas"
        ],
        "preferred": [
            "Deep Learning", "TensorFlow",
            "PyTorch", "Docker", "Git",
            "Data Visualization"
        ]
    },

    "Web Developer": {
        "required": [
            "HTML", "CSS", "JavaScript",
            "React", "REST API", "Git"
        ],
        "preferred": [
            "Node.js", "Bootstrap", "SQL",
            "MongoDB", "GitHub", "Problem Solving"
        ]
    },

    "AI Engineer": {
        "required": [
            "Python", "Artificial Intelligence",
            "Machine Learning",
            "Natural Language Processing",
            "Deep Learning", "PyTorch"
        ],
        "preferred": [
            "TensorFlow", "Scikit-learn",
            "Pandas", "NumPy", "Git",
            "Docker"
        ]
    }
}


# --------------------------------------------------
# 4. HELPER FUNCTIONS
# --------------------------------------------------

def get_all_skills():
    """
    Returns a complete list of unique skills
    available in the database.
    """

    all_skills = []

    for category, skills in SKILL_CATEGORIES.items():
        all_skills.extend(skills)

    return sorted(set(all_skills))


def get_skill_category(skill):
    """
    Finds the category to which a skill belongs.
    """

    for category, skills in SKILL_CATEGORIES.items():
        if skill.casefold() == skill.strip().casefold():
            for existing_skill in skills:
                if existing_skill.casefold() == skill.strip().casefold():
                    return category

    return "Other"


def get_job_roles():
    """
    Returns all available job roles.
    """

    return list(JOB_ROLES.keys())