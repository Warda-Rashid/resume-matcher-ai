
from matcher.data_gen import generate_dataset


def test_same_seed_produces_identical_data():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)

    assert run1 == run2


def test_dataset_record_counts():
    dataset = generate_dataset(seed=42)

    assert len(dataset["candidates"]) == 300
    assert len(dataset["jobs"]) == 60
    assert len(dataset["outcomes"]) == 1200


def test_candidate_schema():
    dataset = generate_dataset(seed=42)

    candidate = dataset["candidates"][0]

    assert "candidate_id" in candidate
    assert "city" in candidate
    assert "years_exp" in candidate
    assert "raw_skills" in candidate
    assert "resume_text" in candidate


def test_job_schema():
    dataset = generate_dataset(seed=42)

    job = dataset["jobs"][0]

    assert "job_id" in job
    assert "title" in job
    assert "required_skills" in job
    assert "preferred_skills" in job
    assert "created_at" in job


def test_outcome_schema():
    dataset = generate_dataset(seed=42)

    outcome = dataset["outcomes"][0]

    assert "candidate_id" in outcome
    assert "job_id" in outcome
    assert "applied_at" in outcome
    assert outcome["shortlisted"] in (0, 1)
