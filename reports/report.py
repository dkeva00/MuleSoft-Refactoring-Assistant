from openpyxl import Workbook
from classifier import classify
from pathlib import Path
def write_reports(rows):
    out=Path("output"); out.mkdir(exist_ok=True)
    wb=Workbook(); ws=wb.active
    ws.append(["XML","Flow","Inline","Resource","Lines","Category"])
    for r in rows:
        ws.append([r["xml"],r["flow"],r["inline"],r["resource"],r["lines"],classify(r)])
    wb.save(out/"assessment.xlsx")
    with open(out/"tree.txt","w") as f:
        for r in rows:
            f.write(f'{r["flow"]} -> {r["resource"] or "inline"}\n')
