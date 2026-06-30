def normalize(text):
    return " ".join(text.lower().split())


def validate_policy(policy_text, requirements):

    passed = []
    failed = []

    policy = normalize(policy_text)

    for item in requirements:

        requirement = normalize(item["requirement"])

        if requirement in policy:

            passed.append({
                "map_id": item["map_id"],
                "requirement": item["requirement"],
                "task": item["task"],
                "department": item["department"],
                "owner": item["owner"],
                "priority": item["priority"],
                "status": "PASS"
            })

        else:

            failed.append({
                "map_id": item["map_id"],
                "requirement": item["requirement"],
                "task": item["task"],
                "department": item["department"],
                "owner": item["owner"],
                "priority": item["priority"],
                "status": "FAIL"
            })

    return {
        "total_requirements": len(requirements),
        "passed": len(passed),
        "failed": len(failed),
        "passed_requirements": passed,
        "failed_requirements": failed
    }