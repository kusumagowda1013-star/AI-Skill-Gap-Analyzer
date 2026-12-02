"""
Main Application
AI Skill Gap Analyzer - AI-SS-014

Connects skill extraction, gap analysis, proficiency assessment,
recommendations, visualization, and PDF report generation.
"""

from skill_database import get_job_roles
from skill_extractor import SkillExtractor
from gap_analyzer import GapAnalyzer
from recommendation_engine import RecommendationEngine
from visualizer import SkillGapVisualizer
from report_generator import ReportGenerator


def display_list(title, items):
    print(f"\n{title}")

    if items:
        for item in items:
            print(f"  - {item}")
    else:
        print("  None")


def collect_proficiency(student_skills):
    """Collect self-reported proficiency ratings for each skill."""

    print("\n========== SKILL PROFICIENCY ASSESSMENT ==========")
    print("Rate your proficiency honestly for each identified skill.")
    print("1 = Beginner | 2 = Intermediate | 3 = Advanced")

    proficiency_levels = {}

    levels = {
        "1": "Beginner",
        "2": "Intermediate",
        "3": "Advanced"
    }

    for skill in student_skills:

        while True:
            rating = input(
                f"\nRate your {skill} proficiency (1-3): "
            ).strip()

            if rating in levels:
                proficiency_levels[skill] = {
                    "rating": int(rating),
                    "level": levels[rating]
                }
                break

            print("Invalid choice. Please enter 1, 2, or 3.")

    return proficiency_levels


def calculate_proficiency_score(proficiency_levels):
    """Calculate an average self-reported proficiency percentage."""

    if not proficiency_levels:
        return 0

    total = sum(
        item["rating"]
        for item in proficiency_levels.values()
    )

    average = total / len(proficiency_levels)

    return round((average / 3) * 100, 2)


def main():

    print("\n======================================")
    print("       AI SKILL GAP ANALYZER")
    print("======================================")

    # Initialize project modules.
    extractor = SkillExtractor()
    analyzer = GapAnalyzer()
    recommender = RecommendationEngine()
    visualizer = SkillGapVisualizer()
    report_generator = ReportGenerator()

    # Collect student information.
    print("\nEnter your resume or skill description.")
    print("Type END on a new line when finished:\n")

    resume_lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        resume_lines.append(line)

    student_text = "\n".join(resume_lines)

    if not student_text.strip():
        print("\nNo text provided. Please try again.")
        return

    # Extract skills.
    student_skills = extractor.extract_skills(student_text)

    print("\n========== EXTRACTED SKILLS ==========")

    display_list("Identified Skills:", student_skills)

    if not student_skills:
        print("\nNo recognized skills were found.")
        print("Try entering skills that exist in our database.")
        return

    # Display available career roles.
    job_roles = get_job_roles()

    print("\n========== AVAILABLE CAREERS ==========")

    for index, role in enumerate(job_roles, start=1):
        print(f"{index}. {role}")

    try:
        choice = int(
            input("\nSelect your target career (enter number): ")
        )

        if choice < 1 or choice > len(job_roles):
            print("Invalid career selection.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    selected_role = job_roles[choice - 1]

    # Collect self-reported proficiency levels.
    proficiency_levels = collect_proficiency(student_skills)

    proficiency_score = calculate_proficiency_score(
        proficiency_levels
    )

    print("\n========== PROFICIENCY RESULTS ==========")

    for skill, details in proficiency_levels.items():
        print(
            f"{skill}: {details['level']} "
            f"(Rating: {details['rating']}/3)"
        )

    print(
        "\nAverage Self-Reported Proficiency:",
        f"{proficiency_score}%"
    )

    # Perform skill gap analysis.
    analysis = analyzer.analyze(
        student_skills,
        selected_role
    )

    # Attach proficiency information to the analysis.
    analysis["proficiency_levels"] = proficiency_levels
    analysis["proficiency_score"] = proficiency_score

    print("\n========== SKILL GAP ANALYSIS ==========")

    print("Target Career:", selected_role)

    print(
        "Readiness Score:",
        f"{analysis['readiness_score']}%"
    )

    print("Readiness Level:", analysis["readiness_level"])

    display_list(
        "Matched Required Skills:",
        analysis["matched_required"]
    )

    display_list(
        "Missing Required Skills:",
        analysis["missing_required"]
    )

    display_list(
        "Matched Preferred Skills:",
        analysis["matched_preferred"]
    )

    display_list(
        "Missing Preferred Skills:",
        analysis["missing_preferred"]
    )

    # Generate recommendations.
    recommendations = recommender.generate_recommendations(
        analysis
    )

    print("\n========== PERSONALIZED RECOMMENDATIONS ==========")

    for item in recommendations:
        print(f"\nSkill: {item['skill']}")
        print(f"Priority: {item['priority']}")
        print(f"Reason: {item['reason']}")
        print(f"Suggested Action: {item['action']}")

    if not recommendations:
        print("No skill gaps identified.")

    # Generate learning plan.
    learning_plan = recommender.create_learning_plan(
        recommendations
    )

    print("\n========== LEARNING PLAN ==========")

    for week, skills in learning_plan.items():
        print(
            f"{week}: "
            f"{', '.join(skills) if skills else 'No new skills assigned'}"
        )

    # Generate visualizations.
    print("\nGenerating skill gap charts...")

    chart_paths = visualizer.generate_all_charts(
        analysis
    )

    for chart_name, chart_path in chart_paths.items():
        if chart_path:
            print(f"{chart_name}: {chart_path}")

    # Generate PDF report.
    print("\nGenerating PDF assessment report...")

    report_path = report_generator.generate_report(
        analysis,
        recommendations,
        learning_plan,
        chart_paths
    )

    print("\n======================================")
    print("       ANALYSIS COMPLETED!")
    print("======================================")

    print("Target Career:", selected_role)
    print("Readiness:", f"{analysis['readiness_score']}%")
    print("Proficiency:", f"{proficiency_score}%")
    print("PDF Report:", report_path)
    print("Charts saved in: reports folder")

    print("\nThank you for using AI Skill Gap Analyzer!")


if __name__ == "__main__":
    main()