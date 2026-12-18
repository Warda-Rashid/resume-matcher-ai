
import json
import random
from datetime import date, timedelta
from pathlib import Path


SKILLS = [
    "Python", "python ", "Java", "SQL", "Machine Learning",
    "machine learning ", "Data Analysis", "Pandas", "NumPy",
    "JavaScript", "Node.js", "NodeJS", "React", "HTML",
    "CSS", "FastAPI", "Flask", "Excel", "Power BI",
    "TensorFlow", "Scikit-learn", "Git", "AWS", "Docker"
]

CITIES = [
    "Karachi", "Lahore", "Islamabad", "Peshawar",
    "Quetta", "Multan", "Faisalabad"
]

JOB_TITLES = [
    "Python Developer", "Data Analyst", "Data Scientist",
    "Machine Learning Engineer", "Frontend Developer",
    "Backend Developer", "AI Engineer", "Business Analyst",
    "Full Stack Developer", "Software Engineer"
]


def random_date(rng, start_date, days):
    """Generate a deterministic date within a fixed date range."""
    return start_date + timedelta(days=rng.randrange(days))


def generate_dataset(seed=42):
    """
    Generate reproducible synthetic candidates, jobs,
    and application outcomes.
    """

    rng = random.Random(seed)

    # 1. Generate 300 candidates
    candidates = []

    for i in range(1, 301):
        years_exp = rng.choices(
            population=list(range(0, 16)),
            weights=[15, 12, 10, 9, 8, 7, 6, 5, 4, 3, 2, 2, 1, 1, 1, 1],
            k=1
        )[0]

        skill_count = rng.randint(1, 8)

        raw_skills = rng.sample(
            SKILLS,
            k=min(skill_count, len(SKILLS))
        )

        candidates.append({
            "candidate_id": f"CAND-{i:04d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": (
                f"Candidate with {years_exp} years of experience. "
                f"Skills include {', '.join(raw_skills)}. "
                f"Interested in technology and professional growth."
            )
        })

    # 2. Generate 60 job postings
    jobs = []

    start_date = date(2026, 1, 1)
    total_days = (date(2026, 6, 30) - start_date).days + 1

    for i in range(1, 61):
        required_count = rng.randint(2, 4)
        preferred_count = rng.randint(1, 3)

        required_skills = rng.sample(SKILLS, required_count)
        remaining_skills = [
            skill for skill in SKILLS
            if skill not in required_skills
        ]

        preferred_skills = rng.sample(
            remaining_skills,
            preferred_count
        )

        jobs.append({
            "job_id": f"JOB-{i:04d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": random_date(
                rng, start_date, total_days
            ).isoformat()
        })

    # 3. Generate 1,200 application outcomes
    outcomes = []

    all_pairs = [
        (candidate, job)
        for candidate in candidates
        for job in jobs
    ]

    selected_pairs = rng.sample(all_pairs, 1200)

    for candidate, job in selected_pairs:

        candidate_skills = {
            skill.strip().lower()
            for skill in candidate["raw_skills"]
        }

        required_skills = {
            skill.strip().lower()
            for skill in job["required_skills"]
        }

        preferred_skills = {
            skill.strip().lower()
            for skill in job["preferred_skills"]
        }

        required_matches = len(
            candidate_skills & required_skills
        )

        preferred_matches = len(
            candidate_skills & preferred_skills
        )

        # Synthetic outcome, not a real hiring prediction
        score = (
            required_matches * 2
            + preferred_matches
            + min(candidate["years_exp"], 5) * 0.2
        )

        probability = min(0.9, 0.15 + score * 0.12)

        shortlisted = int(rng.random() < probability)

        applied_at = random_date(
            rng, start_date, total_days
        )

        outcomes.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": applied_at.isoformat(),
            "shortlisted": shortlisted
        })

    # Stable ordering makes the output predictable
    outcomes.sort(
        key=lambda x: (x["applied_at"], x["candidate_id"], x["job_id"])
    )

    return {
        "candidates": candidates,
        "jobs": jobs,
        "outcomes": outcomes
    }


def save_jsonl(records, filepath):
    """Save records in a stable JSON Lines format."""

    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    with filepath.open("w", encoding="utf-8", newline="\n") as file:
        for record in records:
            file.write(
                json.dumps(
                    record,
                    sort_keys=True,
                    ensure_ascii=False,
                    separators=(",", ":")
                ) + "\n"
            )


def save_dataset(dataset, output_dir="data/synthetic"):
    """Save all three datasets as JSONL files."""

    output_dir = Path(output_dir)

    save_jsonl(
        dataset["candidates"],
        output_dir / "candidates.jsonl"
    )

    save_jsonl(
        dataset["jobs"],
        output_dir / "jobs.jsonl"
    )

    save_jsonl(
        dataset["outcomes"],
        output_dir / "outcomes.jsonl"
    )


if __name__ == "__main__":
    dataset = generate_dataset(seed=42)

    save_dataset(dataset)

    print("Synthetic dataset generated successfully!")
    print("Candidates:", len(dataset["candidates"]))
    print("Jobs:", len(dataset["jobs"]))
    print("Outcomes:", len(dataset["outcomes"]))
