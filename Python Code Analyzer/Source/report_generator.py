
from datetime import datetime


def generate_summary(reports, errors):

    functions = sum(len(r["Functions"]) for r in reports)

    warnings = sum(len(r["Warnings"]) for r in reports)

    score = (
        sum(r["Score"] for r in reports) / len(reports)
        if reports else None
    )

    return [
        "CODELENS - PYTHON CODE ANALYSIS",
        "=" * 70,
        f"Generated: {datetime.now():%Y-%m-%d %H:%M:%S}",
        "",
        "PROJECT SUMMARY",
        "-" * 70,
        f"Files analyzed: {len(reports)}",
        f"Functions: {functions}",
        f"Warnings: {warnings}",
        f"Errors: {len(errors)}",
        "Average score: " + (
            f"{score:.2f}/100" if score is not None else "N/A"
        ),
        ""
    ]


def format_function(function):

    return (
        f"{function['Function']} | "
        f"Line: {function['Line']} | "
        f"Length: {function['Length']} | "
        f"Complexity: {function['Complexity']}"
    )


def generate_file_report(report):

    output = [
        "=" * 70,
        f"FILE: {report['File']}",
        "=" * 70
    ]

    for key, value in report.items():

        if key not in ("Functions", "Warnings", "File"):

            output.append(f"{key}: {value}")

    output.append("\nFUNCTION ANALYSIS")

    for function in report["Functions"]:

        output.append(format_function(function))

    output.append("\nWARNINGS")

    output.extend(
        report["Warnings"] or ["No warnings detected."]
    )

    output.append("")

    return output


def generate_report(reports, errors):

    output = generate_summary(reports, errors)

    for report in reports:

        output.extend(generate_file_report(report))

    if errors:

        output.append("\nERROR REPORT")

        output.extend(errors)

    output.append(
        "\nNote: Quality scores and complexity are educational estimates."
    )

    return "\n".join(output)
