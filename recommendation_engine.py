"""
Personalized Recommendation Engine
AI Skill Gap Analyzer - AI-SS-014

Creates learning recommendations based on identified skill gaps.
"""

from skill_database import get_skill_category


class RecommendationEngine:

    def generate_recommendations(self, analysis_result):

        recommendations = []

        missing_required = analysis_result["missing_required"]
        missing_preferred = analysis_result["missing_preferred"]

        # Essential skills receive the highest priority.
        for skill in missing_required:
            category = get_skill_category(skill)

            recommendations.append({
                "skill": skill,
                "category": category,
                "priority": "High",
                "reason": (
                    f"{skill} is an essential requirement "
                    f"for {analysis_result['job_role']}."
                ),
                "action": (
                    f"Study {skill} fundamentals and complete "
                    f"a practical beginner-level exercise."
                )
            })

        # Preferred skills are recommended after essential skills.
        for skill in missing_preferred:
            category = get_skill_category(skill)

            recommendations.append({
                "skill": skill,
                "category": category,
                "priority": "Medium",
                "reason": (
                    f"{skill} is an additional skill that can "
                    f"strengthen your {analysis_result['job_role']} profile."
                ),
                "action": (
                    f"Explore {skill} and build a small project "
                    f"to practise it."
                )
            })

        return recommendations

    def create_learning_plan(self, recommendations):

        """
        Divides recommendations into a simple learning sequence.
        """

        learning_plan = {
            "Week 1": [],
            "Week 2": [],
            "Week 3": []
        }

        # Prioritize high-priority gaps first.
        high_priority = [
            item for item in recommendations
            if item["priority"] == "High"
        ]

        medium_priority = [
            item for item in recommendations
            if item["priority"] == "Medium"
        ]

        # Distribute essential skills across the first two weeks.
        for index, item in enumerate(high_priority):
            week = "Week 1" if index % 2 == 0 else "Week 2"
            learning_plan[week].append(item["skill"])

        # Preferred skills are placed in the third week.
        learning_plan["Week 3"] = [
            item["skill"] for item in medium_priority
        ]

        return learning_plan