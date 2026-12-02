"""
PDF Report Generator
AI Skill Gap Analyzer - AI-SS-014

Creates a detailed career skill gap assessment report
with proficiency results, recommendations, and charts.
"""

import os
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)


class ReportGenerator:

    def __init__(self, output_folder="reports"):
        self.output_folder = output_folder
        os.makedirs(self.output_folder, exist_ok=True)

    def generate_report(
        self,
        analysis_result,
        recommendations,
        learning_plan,
        chart_paths=None
    ):
        """Creates and saves the complete PDF assessment report."""

        role = analysis_result["job_role"]

        safe_role = "".join(
            character if character.isalnum() else "_"
            for character in role
        )

        file_path = os.path.join(
            self.output_folder,
            f"{safe_role}_skill_gap_report.pdf"
        )

        document = SimpleDocTemplate(
            file_path,
            pagesize=A4,
            rightMargin=0.65 * inch,
            leftMargin=0.65 * inch,
            topMargin=0.65 * inch,
            bottomMargin=0.65 * inch
        )

        styles = getSampleStyleSheet()

        title_style = ParagraphStyle(
            "ReportTitle",
            parent=styles["Title"],
            fontSize=20,
            textColor=colors.HexColor("#17365D"),
            spaceAfter=12
        )

        heading_style = ParagraphStyle(
            "SectionHeading",
            parent=styles["Heading2"],
            textColor=colors.HexColor("#24527A"),
            spaceBefore=12,
            spaceAfter=7
        )

        body_style = styles["BodyText"]

        story = []

        # Report title
        story.append(
            Paragraph("AI SKILL GAP ANALYZER", title_style)
        )

        story.append(
            Paragraph(
                "Career Skill Gap Assessment Report",
                styles["Heading2"]
            )
        )

        story.append(Spacer(1, 10))

        story.append(
            Paragraph(
                f"<b>Target Career:</b> {role}",
                body_style
            )
        )

        story.append(
            Paragraph(
                f"<b>Report Generated:</b> "
                f"{datetime.now().strftime('%d %B %Y, %I:%M %p')}",
                body_style
            )
        )

        story.append(Spacer(1, 15))

        # 1. Career readiness summary
        story.append(
            Paragraph("1. Career Readiness Summary", heading_style)
        )

        summary_data = [
            ["Assessment", "Result"],
            [
                "Readiness Score",
                f"{analysis_result['readiness_score']}%"
            ],
            [
                "Readiness Level",
                analysis_result["readiness_level"]
            ],
            [
                "Matched Required Skills",
                str(len(analysis_result["matched_required"]))
            ],
            [
                "Missing Required Skills",
                str(len(analysis_result["missing_required"]))
            ],
            [
                "Average Self-Reported Proficiency",
                f"{analysis_result.get('proficiency_score', 0)}%"
            ]
        ]

        summary_table = Table(
            summary_data,
            colWidths=[3 * inch, 3 * inch]
        )

        summary_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0),
                 colors.HexColor("#17365D")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("PADDING", (0, 0), (-1, -1), 8),
                ("BACKGROUND", (0, 1), (-1, -1),
                 colors.HexColor("#EDF3F8"))
            ])
        )

        story.append(summary_table)
        story.append(Spacer(1, 12))

        # 2. Identified student skills
        story.append(
            Paragraph("2. Identified Student Skills", heading_style)
        )

        student_skills = analysis_result["student_skills"]

        story.append(
            Paragraph(
                ", ".join(student_skills) if student_skills
                else "No skills identified.",
                body_style
            )
        )

        # 3. Proficiency assessment
        story.append(
            Paragraph("3. Skill Proficiency Assessment", heading_style)
        )

        proficiency_levels = analysis_result.get(
            "proficiency_levels", {}
        )

        if proficiency_levels:

            proficiency_data = [
                ["Skill", "Self-Reported Level", "Rating"]
            ]

            for skill, details in proficiency_levels.items():

                proficiency_data.append([
                    skill,
                    details["level"],
                    f"{details['rating']}/3"
                ])

            proficiency_table = Table(
                proficiency_data,
                colWidths=[2.5 * inch, 2 * inch, 1 * inch],
                repeatRows=1
            )

            proficiency_table.setStyle(
                TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0),
                     colors.HexColor("#17365D")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("PADDING", (0, 0), (-1, -1), 7),
                    ("BACKGROUND", (0, 1), (-1, -1),
                     colors.HexColor("#EDF3F8"))
                ])
            )

            story.append(proficiency_table)

            story.append(Spacer(1, 8))

            story.append(
                Paragraph(
                    "<b>Average Self-Reported Proficiency:</b> "
                    f"{analysis_result.get('proficiency_score', 0)}%",
                    body_style
                )
            )

        else:
            story.append(
                Paragraph(
                    "Proficiency information is not available.",
                    body_style
                )
            )

        story.append(Spacer(1, 6))

        story.append(
            Paragraph(
                "Note: Proficiency levels are based on student "
                "self-assessment and are not independently verified.",
                body_style
            )
        )

        # 4. Matched skills
        story.append(
            Paragraph("4. Matched Skills", heading_style)
        )

        matched = (
            analysis_result["matched_required"]
            + analysis_result["matched_preferred"]
        )

        story.append(
            Paragraph(
                ", ".join(matched) if matched else "None",
                body_style
            )
        )

        # 5. Missing skills
        story.append(
            Paragraph("5. Skill Gaps", heading_style)
        )

        missing_required = analysis_result["missing_required"]
        missing_preferred = analysis_result["missing_preferred"]

        story.append(
            Paragraph("<b>Missing Required Skills:</b>", body_style)
        )

        story.append(
            Paragraph(
                ", ".join(missing_required)
                if missing_required else "None",
                body_style
            )
        )

        story.append(Spacer(1, 6))

        story.append(
            Paragraph("<b>Missing Preferred Skills:</b>", body_style)
        )

        story.append(
            Paragraph(
                ", ".join(missing_preferred)
                if missing_preferred else "None",
                body_style
            )
        )

        # 6. Recommendations
        story.append(
            Paragraph("6. Personalized Recommendations", heading_style)
        )

        if recommendations:

            for item in recommendations:

                recommendation_text = (
                    f"<b>{item['skill']}</b> "
                    f"({item['priority']} Priority)<br/>"
                    f"{item['reason']}<br/>"
                    f"Suggested Action: {item['action']}"
                )

                story.append(
                    Paragraph(recommendation_text, body_style)
                )

                story.append(Spacer(1, 8))

        else:
            story.append(
                Paragraph(
                    "No skill gaps identified. Continue practising "
                    "and improving existing skills.",
                    body_style
                )
            )

        # 7. Learning plan
        story.append(
            Paragraph("7. Suggested Learning Plan", heading_style)
        )

        for week, skills in learning_plan.items():

            week_text = (
                ", ".join(skills) if skills
                else "No new skills assigned."
            )

            story.append(
                Paragraph(
                    f"<b>{week}:</b> {week_text}",
                    body_style
                )
            )

            story.append(Spacer(1, 5))

        # 8. Charts
        if chart_paths:

            story.append(PageBreak())

            story.append(
                Paragraph("8. Visual Skill Gap Analysis", heading_style)
            )

            for chart_name, chart_path in chart_paths.items():

                if chart_path and os.path.exists(chart_path):

                    story.append(
                        Paragraph(
                            chart_name.replace("_", " ").title(),
                            styles["Heading3"]
                        )
                    )

                    story.append(
                        Image(
                            chart_path,
                            width=5.8 * inch,
                            height=3.5 * inch
                        )
                    )

                    story.append(Spacer(1, 10))

        # Assessment disclaimer
        story.append(
            Paragraph("Assessment Note", heading_style)
        )

        story.append(
            Paragraph(
                "This report uses a rule-based skill matching and "
                "weighted scoring approach. The readiness score "
                "indicates skill coverage against the selected role's "
                "listed requirements. Proficiency levels are "
                "self-reported by the student. Neither score is a "
                "guarantee of employment or independently verified "
                "professional competence.",
                body_style
            )
        )

        document.build(story)

        return file_path