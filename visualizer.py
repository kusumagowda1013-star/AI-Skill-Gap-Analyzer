"""
Skill Gap Visualization Module
AI Skill Gap Analyzer - AI-SS-014

Creates charts to explain student career readiness
and identify missing skills.
"""

import os
import matplotlib.pyplot as plt


class SkillGapVisualizer:

    def __init__(self, output_folder="reports"):
        self.output_folder = output_folder
        os.makedirs(self.output_folder, exist_ok=True)

    def create_readiness_chart(self, analysis_result):
        """Creates a chart showing the career readiness score."""

        score = analysis_result["readiness_score"]
        role = analysis_result["job_role"]

        plt.figure(figsize=(7, 5))

        plt.bar(
            ["Career Readiness"],
            [score],
            label="Current Readiness"
        )

        plt.ylim(0, 100)
        plt.ylabel("Readiness (%)")
        plt.title(f"Career Readiness - {role}")

        plt.text(
            0,
            score + 2,
            f"{score}%",
            ha="center",
            fontsize=12
        )

        plt.legend()
        plt.tight_layout()

        file_path = os.path.join(
            self.output_folder,
            "readiness_chart.png"
        )

        plt.savefig(file_path, dpi=150)
        plt.close()

        return file_path

    def create_skill_comparison_chart(self, analysis_result):
        """Compares matched and missing skills."""

        matched = (
            analysis_result["matched_required"]
            + analysis_result["matched_preferred"]
        )

        missing = (
            analysis_result["missing_required"]
            + analysis_result["missing_preferred"]
        )

        categories = ["Matched Skills", "Missing Skills"]
        values = [len(matched), len(missing)]

        plt.figure(figsize=(7, 5))

        plt.bar(categories, values)

        plt.ylabel("Number of Skills")
        plt.title(
            f"Skill Comparison - {analysis_result['job_role']}"
        )

        for index, value in enumerate(values):
            plt.text(index, value + 0.1, str(value), ha="center")

        plt.tight_layout()

        file_path = os.path.join(
            self.output_folder,
            "skill_comparison_chart.png"
        )

        plt.savefig(file_path, dpi=150)
        plt.close()

        return file_path

    def create_missing_skills_chart(self, analysis_result):
        """Displays the skills the student still needs to learn."""

        missing = (
            analysis_result["missing_required"]
            + analysis_result["missing_preferred"]
        )

        if not missing:
            return None

        plt.figure(figsize=(9, 5))

        plt.barh(missing, [1] * len(missing))

        plt.xlabel("Skill Gap")
        plt.ylabel("Skills")
        plt.title(
            f"Skills to Develop - {analysis_result['job_role']}"
        )

        plt.tight_layout()

        file_path = os.path.join(
            self.output_folder,
            "missing_skills_chart.png"
        )

        plt.savefig(file_path, dpi=150)
        plt.close()

        return file_path

    def generate_all_charts(self, analysis_result):
        """Generates all available charts."""

        return {
            "readiness_chart": self.create_readiness_chart(
                analysis_result
            ),
            "comparison_chart": self.create_skill_comparison_chart(
                analysis_result
            ),
            "missing_skills_chart": self.create_missing_skills_chart(
                analysis_result
            )
        }