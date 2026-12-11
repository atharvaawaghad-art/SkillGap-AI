from collections import Counter
from database.db import get_results, get_code_results


def analyze_gaps():
    assessment_results = get_results()
    code_results = get_code_results()
    concept_errors = []
    for row in assessment_results:
        if row[5]:
            concept_errors.extend(x.strip() for x in row[5].split(",") if x.strip())
    for row in code_results:
        # Failed problem concepts are heuristic signals, not proof of the root cause.
        if row[2] != "Passed" and len(row) > 7 and row[7]:
            concept_errors.extend(x.strip() for x in row[7].split(",") if x.strip())
    counts = Counter(concept_errors)
    possible_gaps = {k: v for k, v in counts.items() if v >= 2}
    observed_errors = {k: v for k, v in counts.items() if v == 1}
    coding_stats = {"total_submissions": len(code_results), "passed": 0, "failed": 0, "compilation_errors": 0}
    for row in code_results:
        if row[2] == "Passed":
            coding_stats["passed"] += 1
        else:
            coding_stats["failed"] += 1
        if row[5] and "compil" in row[5].lower():
            coding_stats["compilation_errors"] += 1
    return possible_gaps, observed_errors, coding_stats
