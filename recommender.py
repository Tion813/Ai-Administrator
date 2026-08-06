def get_recommendations(issues):

    recommendations = []

    for issue in issues:

        if issue["type"] == "disk":

            recommendations.append({
                "title": "Clean temporary files",
                "description": "Delete Windows temporary files.",
                "risk": "Low"
            })

            recommendations.append({
                "title": "Find large files",
                "description": "Locate large files taking up space.",
                "risk": "Low"
            })

            recommendations.append({
                "title": "Review installed applications",
                "description": "Look for programs you no longer use.",
                "risk": "Low"
            })

        elif issue["type"] == "ram":

            recommendations.append({
                "title": "Close high memory applications",
                "description": "Close applications using large amounts of RAM.",
                "risk": "Low"
            })

        elif issue["type"] == "cpu":

            recommendations.append({
                "title": "Inspect CPU intensive processes",
                "description": "Identify applications using the processor.",
                "risk": "Low"
            })

        elif issue["type"] == "battery":

            recommendations.append({
                "title": "Enable battery saver",
                "description": "Reduce background activity to save power.",
                "risk": "None"
            })

    return recommendations