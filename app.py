"""
AI Skill Gap Analyzer - Flask Web Application
Task ID: AI-SS-014
Student Code: DAS013627
"""

import os
from flask import (
    Flask,
    render_template,
    request,
    send_from_directory,
    session,
    redirect,
    url_for
)

from skill_database import get_job_roles
from skill_extractor import SkillExtractor
from gap_analyzer import GapAnalyzer
from recommendation_engine import RecommendationEngine
from visualizer import SkillGapVisualizer
from report_generator import ReportGenerator


app = Flask(__name__)

# Used for local development sessions.
app.secret_key = "skill-gap-analyzer-development-key"

# Initialize project modules.
extractor = SkillExtractor()
analyzer = GapAnalyzer()
recommendation_engine = RecommendationEngine()
visualizer = SkillGapVisualizer()
report_generator = ReportGenerator()


def calculate_proficiency_score(proficiency_levels):
    """Calculate average self-reported proficiency as a percentage."""

    if not proficiency_levels:
        return 0

    total_rating = sum(
        details["rating"]
        for details in proficiency_levels.values()
    )

    average_rating = total_rating / len(proficiency_levels)

    return round((average_rating / 3) * 100, 2)


@app.route("/")
def home():
    """Display the homepage."""

    job_roles = get_job_roles()

    return render_template(
        "index.html",
        job_roles=job_roles
    )


@app.route("/analyze", methods=["GET", "POST"])
def analyze():
    """Accept resume text and extract skills."""

    job_roles = get_job_roles()

    if request.method == "POST":

        resume_text = request.form.get(
            "resume_text", ""
        ).strip()

        selected_role = request.form.get(
            "job_role", ""
        )

        if not resume_text:
            return render_template(
                "analyze.html",
                job_roles=job_roles,
                error="Please enter your resume or skills."
            )

        if selected_role not in job_roles:
            return render_template(
                "analyze.html",
                job_roles=job_roles,
                error="Please select a valid career role."
            )

        student_skills = extractor.extract_skills(
            resume_text
        )

        if not student_skills:
            return render_template(
                "analyze.html",
                job_roles=job_roles,
                error="No recognized skills found. Please try different text."
            )

        return render_template(
            "assessment.html",
            student_skills=student_skills,
            selected_role=selected_role,
            resume_text=resume_text
        )

    return render_template(
        "analyze.html",
        job_roles=job_roles
    )


@app.route("/results", methods=["POST"])
def results():
    """Assess proficiency and generate skill-gap results."""

    resume_text = request.form.get(
        "resume_text", ""
    ).strip()

    selected_role = request.form.get(
        "job_role", ""
    )

    job_roles = get_job_roles()

    if not resume_text or selected_role not in job_roles:
        return redirect(url_for("analyze"))

    # Extract skills again on the server.
    student_skills = extractor.extract_skills(
        resume_text
    )

    if not student_skills:
        return render_template(
            "analyze.html",
            job_roles=job_roles,
            error="No recognized skills found."
        )

    # Collect proficiency ratings.
    proficiency_levels = {}

    rating_names = {
        1: "Beginner",
        2: "Intermediate",
        3: "Advanced"
    }

    for skill in student_skills:

        rating_value = request.form.get(
            f"proficiency_{skill}", ""
        )

        try:
            rating = int(rating_value)
        except (ValueError, TypeError):
            rating = 0

        if rating not in (1, 2, 3):
            return render_template(
                "assessment.html",
                student_skills=student_skills,
                selected_role=selected_role,
                resume_text=resume_text,
                error=f"Please select a valid proficiency level for {skill}."
            )

        proficiency_levels[skill] = {
            "rating": rating,
            "level": rating_names[rating]
        }

    # Calculate average self-reported proficiency.
    proficiency_score = calculate_proficiency_score(
        proficiency_levels
    )

    # Perform skill-gap analysis.
    analysis_result = analyzer.analyze(
        student_skills,
        selected_role
    )

    analysis_result["proficiency_levels"] = (
        proficiency_levels
    )

    analysis_result["proficiency_score"] = (
        proficiency_score
    )

    # Generate recommendations and learning plan.
    recommendations = (
        recommendation_engine.generate_recommendations(
            analysis_result
        )
    )

    learning_plan = (
        recommendation_engine.create_learning_plan(
            recommendations
        )
    )

    # Generate charts.
    chart_paths = visualizer.generate_all_charts(
        analysis_result
    )

    # Generate PDF report.
    report_path = report_generator.generate_report(
        analysis_result,
        recommendations,
        learning_plan,
        chart_paths
    )

    # Store only the generated report filename in the session.
    session["report_filename"] = os.path.basename(
        report_path
    )

    # Prepare chart URLs for the results page.
    chart_urls = {}

    for chart_name, chart_path in chart_paths.items():

        if chart_path and os.path.exists(chart_path):

            chart_urls[chart_name] = url_for(
                "report_file",
                filename=os.path.basename(chart_path)
            )

    return render_template(
        "results.html",
        analysis=analysis_result,
        recommendations=recommendations,
        learning_plan=learning_plan,
        chart_urls=chart_urls
    )


@app.route("/reports/<path:filename>")
def report_file(filename):
    """Display generated chart images."""

    reports_directory = os.path.join(
        app.root_path,
        "reports"
    )

    return send_from_directory(
        reports_directory,
        filename
    )


@app.route("/download-report")
def download_report():
    """Download the generated PDF report."""

    filename = session.get("report_filename")

    if not filename:
        return redirect(url_for("home"))

    reports_directory = os.path.join(
        app.root_path,
        "reports"
    )

    report_path = os.path.join(
        reports_directory,
        filename
    )

    if not os.path.isfile(report_path):
        return redirect(url_for("home"))

    return send_from_directory(
        reports_directory,
        filename,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)