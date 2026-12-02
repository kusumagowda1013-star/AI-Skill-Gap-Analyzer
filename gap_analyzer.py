"""
Skill Gap Analysis Engine
AI Skill Gap Analyzer - AI-SS-014

Compares student skills with job role requirements
and calculates a transparent career readiness score.
"""

from skill_database import JOB_ROLES


class GapAnalyzer:

    def analyze(self, student_skills, job_role):
        """
        Compares student skills against a selected job role.

        Returns matched skills, missing skills,
        preferred gaps, and readiness score.
        """

        if job_role not in JOB_ROLES:
            raise ValueError(
                f"Unknown job role: {job_role}. "
                f"Available roles: {', '.join(JOB_ROLES)}"
            )

        # Normalize skill names to avoid case mismatches.
        student_skill_map = {
            skill.strip().casefold(): skill
            for skill in student_skills
            if isinstance(skill, str) and skill.strip()
        }

        student_skill_names = set(student_skill_map.keys())

        role_requirements = JOB_ROLES[job_role]

        required_skills = role_requirements["required"]
        preferred_skills = role_requirements["preferred"]

        # Identify required skills already possessed.
        matched_required = [
            skill for skill in required_skills
            if skill.casefold() in student_skill_names
        ]

        # Identify missing required skills.
        missing_required = [
            skill for skill in required_skills
            if skill.casefold() not in student_skill_names
        ]

        # Identify preferred skills already possessed.
        matched_preferred = [
            skill for skill in preferred_skills
            if skill.casefold() in student_skill_names
        ]

        # Identify missing preferred skills.
        missing_preferred = [
            skill for skill in preferred_skills
            if skill.casefold() not in student_skill_names
        ]

        # Required skills carry 80% of the readiness score.
        # Preferred skills carry the remaining 20%.
        required_score = (
            len(matched_required) / len(required_skills) * 80
            if required_skills else 0
        )

        preferred_score = (
            len(matched_preferred) / len(preferred_skills) * 20
            if preferred_skills else 0
        )

        readiness_score = round(
            required_score + preferred_score, 2
        )

        # Determine readiness category.
        if readiness_score >= 85:
            readiness_level = "Highly Ready"
        elif readiness_score >= 70:
            readiness_level = "Nearly Ready"
        elif readiness_score >= 50:
            readiness_level = "Developing"
        else:
            readiness_level = "Needs Improvement"

        return {
            "job_role": job_role,
            "student_skills": sorted(student_skill_names),
            "matched_required": matched_required,
            "missing_required": missing_required,
            "matched_preferred": matched_preferred,
            "missing_preferred": missing_preferred,
            "readiness_score": readiness_score,
            "readiness_level": readiness_level
        }