from modules.gap_analyzer import analyze_gaps

recommendation_map = {
    "Hash Maps": {"topic": "Hash Map Fundamentals", "advice": "Learn key-value pairs, hashing, and efficient lookups.", "practice": "Solve Two Sum and frequency-counting problems."},
    "String Traversal": {"topic": "String Fundamentals", "advice": "Learn string indexing, traversal, and character manipulation.", "practice": "Practise reversing strings and checking palindromes."},
    "Binary Search": {"topic": "Binary Search", "advice": "Understand left, right, and mid pointers and how the search space is reduced.", "practice": "Solve binary search problems on sorted arrays."},
    "Array Indexing": {"topic": "Array Fundamentals", "advice": "Learn zero-based indexing and how array positions work.", "practice": "Practise accessing and updating array elements."},
    "Array Access": {"topic": "Array Traversal", "advice": "Understand how to access elements using their indices.", "practice": "Solve questions involving array traversal."},
    "Recursion Fundamentals": {"topic": "Recursion Basics", "advice": "Understand recursive function calls and the call stack.", "practice": "Practise simple recursive problems such as factorial."},
    "Base Case": {"topic": "Recursion Base Cases", "advice": "Learn how base cases stop recursive function calls.", "practice": "Practise identifying base cases in recursive problems."},
    "Basic Arithmetic": {"topic": "Arithmetic Fundamentals", "advice": "Understand arithmetic operators such as +, -, * and /.", "practice": "Solve basic arithmetic problems using C++."},
    "Input/Output": {"topic": "C++ Input and Output", "advice": "Understand how cin reads input and cout displays output.", "practice": "Practise reading multiple values and printing the expected output."}
}


def get_recommendations():
    possible_gaps, observed_errors, coding_stats = analyze_gaps()
    recommendations = []
    for concept, count in sorted(possible_gaps.items(), key=lambda item: item[1], reverse=True):
        resource = recommendation_map.get(concept)
        if resource:
            recommendations.append({
                "concept": concept, "mistakes": count,
                "priority": "High" if count >= 3 else "Medium",
                "topic": resource["topic"], "advice": resource["advice"],
                "practice": resource["practice"]
            })
    return recommendations, observed_errors, coding_stats
