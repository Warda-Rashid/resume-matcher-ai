import pytest

from matcher.taxonomy.normalizer import extract_skills


def test_empty_text():
    assert extract_skills("") == {
        "canonical_skills": [],
        "matched_aliases": [],
    }


def test_whitespace_text():
    assert extract_skills("   ")["canonical_skills"] == []


def test_python_detection():
    result = extract_skills("I have experience in Python")
    assert "python" in result["canonical_skills"]


def test_python3_alias():
    result = extract_skills("Python3 developer")
    assert "python" in result["canonical_skills"]


def test_nodejs_alias():
    result = extract_skills("NodeJS developer")
    assert "nodejs" in result["canonical_skills"]


def test_nodejs_punctuation():
    result = extract_skills("Experience with Node.js")
    assert "nodejs" in result["canonical_skills"]


def test_vue3_alias():
    result = extract_skills("Vue 3 developer")
    assert "vue.js" in result["canonical_skills"]
    assert "Vue 3" in result["matched_aliases"]


def test_cpp_detection():
    result = extract_skills("C++ programming")
    assert "cpp" in result["canonical_skills"]


def test_csharp_detection():
    result = extract_skills("C# developer")
    assert "csharp" in result["canonical_skills"]


def test_dotnet_detection():
    result = extract_skills(".NET developer")
    assert "dotnet" in result["canonical_skills"]


def test_sklearn_alias():
    result = extract_skills("I use sklearn")
    assert "scikit-learn" in result["canonical_skills"]


def test_scikit_learn_alias():
    result = extract_skills("scikit-learn library")
    assert "scikit-learn" in result["canonical_skills"]


def test_duplicate_canonical_skill():
    result = extract_skills("Python, Python3 and py")
    assert result["canonical_skills"].count("python") == 1


def test_canonical_skills_are_sorted():
    result = extract_skills("Python, React, Docker")
    assert result["canonical_skills"] == sorted(
        result["canonical_skills"]
    )


def test_google_is_not_go():
    result = extract_skills("Google Sheets")
    assert "go" not in result["canonical_skills"]


def test_good_is_not_go():
    result = extract_skills("good leadership")
    assert "go" not in result["canonical_skills"]


def test_react_is_not_r():
    result = extract_skills("React developer")
    assert "r" not in result["canonical_skills"]
    assert "react" in result["canonical_skills"]


def test_standalone_r_is_not_matched():
    result = extract_skills("I know R")
    assert "r" not in result["canonical_skills"]


def test_standalone_c_is_not_matched():
    result = extract_skills("I know C")
    assert "c" not in result["canonical_skills"]


def test_standalone_ai_is_not_matched():
    result = extract_skills("AI is an interesting field")
    assert "ai" not in result["canonical_skills"]


def test_contextual_short_skills():
    result = extract_skills(
        "Go programming, R programming, C language and AI engineer"
    )
    assert {"go", "r", "c", "ai"}.issubset(
        set(result["canonical_skills"])
    )


def test_google_and_good_leadership():
    result = extract_skills("Google Sheets and good leadership")
    assert result["canonical_skills"] == []
    assert result["matched_aliases"] == []


def test_multiple_skills_in_resume():
    result = extract_skills(
        "Python, Node.js, React, Docker, PostgreSQL and scikit-learn"
    )
    expected = {
        "python",
        "nodejs",
        "react",
        "docker",
        "postgresql",
        "scikit-learn",
    }
    assert expected.issubset(set(result["canonical_skills"]))


def test_raw_alias_preserves_original_case():
    result = extract_skills("PYTHON and NodeJS")
    assert "PYTHON" in result["matched_aliases"]
    assert "NodeJS" in result["matched_aliases"]


def test_partial_word_does_not_match_python():
    result = extract_skills("mypythondeveloper")
    assert "python" not in result["canonical_skills"]


def test_google_does_not_match_go_or_r():
    result = extract_skills("Google")
    assert "go" not in result["canonical_skills"]
    assert "r" not in result["canonical_skills"]
