def generate_roadmap(recommendations, observed_errors):
    roadmap = []
    for item in sorted(recommendations, key=lambda x: x["mistakes"], reverse=True):
        roadmap.append({
            "concept": item["concept"], "topic": item["topic"],
            "priority": item.get("priority", "High" if item["mistakes"] >= 3 else "Medium"),
            "mistakes": item["mistakes"], "advice": item["advice"],
            "practice": item["practice"], "status": "Not Started"
        })
    for concept, count in sorted(observed_errors.items(), key=lambda x: x[1], reverse=True):
        roadmap.append({"concept": concept, "topic": concept, "priority": "Low", "mistakes": count,
                        "advice": "Keep practising this concept and monitor your progress.",
                        "practice": "Solve more questions related to this concept.", "status": "Needs More Practice"})
    return roadmap
