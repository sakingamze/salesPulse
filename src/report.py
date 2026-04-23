from pathlib import Path

def create_report(decisions):
    report = "BOLGESEL KARAR RAPORU\n\n"

    if not decisions:
        report += "Belirgin bir aksiyon gerekmiyor.\n"
    else:
        for d in decisions:
            report += f"- {d}\n"

    return report


def save_report(report):
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    report_file = output_dir / "report.txt"
    report_file.write_text(report, encoding="utf-8")
    