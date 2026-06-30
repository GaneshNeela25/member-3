from datetime import datetime


def generate_report(result, filename="Updated_Policy.pdf"):

    status = "PASSED" if result["failed"] == 0 else "FAILED"

    report = f"""
==========================================
      COMPLIANCE VALIDATION REPORT
==========================================

Policy File : {filename}
Validated On: {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

------------------------------------------
SUMMARY
------------------------------------------

Total Requirements : {result["total_requirements"]}
Passed             : {result["passed"]}
Failed             : {result["failed"]}

------------------------------------------
PASSED REQUIREMENTS
------------------------------------------
"""

    if result["passed_requirements"]:
        for req in result["passed_requirements"]:
            report += f"✓ {req}\n"
    else:
        report += "None\n"

    report += """

------------------------------------------
FAILED REQUIREMENTS
------------------------------------------
"""

    if result["failed_requirements"]:
        for req in result["failed_requirements"]:
            report += f"✗ {req}\n"
    else:
        report += "None\n"

    report += f"""

==========================================
OVERALL STATUS : {status}
==========================================
"""

    with open("results/validation_report.txt", "w", encoding="utf-8") as f:
        f.write(report)

    return report