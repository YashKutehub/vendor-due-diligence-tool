"""
Report builder — generates a 3-sheet colour-coded Excel report.
"""

import os
import csv
from datetime import datetime

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Colour map
FILLS = {
    "Verified": PatternFill("solid", fgColor="C6EFCE"),          # green
    "Review Required": PatternFill("solid", fgColor="FFEB9C"),   # amber
    "Insufficient Evidence": PatternFill("solid", fgColor="FFC7CE"),  # red
    "header": PatternFill("solid", fgColor="2E4057"),
    "subheader": PatternFill("solid", fgColor="4A6FA5"),
}

FONT_WHITE_BOLD = Font(color="FFFFFF", bold=True, name="Calibri", size=11)
FONT_BOLD = Font(bold=True, name="Calibri", size=11)
FONT_NORMAL = Font(name="Calibri", size=10)

THIN = Side(style="thin", color="CCCCCC")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def _apply_border(ws, min_row, max_row, min_col, max_col):
    for row in ws.iter_rows(min_row=min_row, max_row=max_row,
                             min_col=min_col, max_col=max_col):
        for cell in row:
            cell.border = BORDER


def _auto_width(ws):
    for col in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            try:
                cell_len = len(str(cell.value)) if cell.value else 0
                max_len = max(max_len, cell_len)
            except Exception:
                pass
        ws.column_dimensions[col_letter].width = min(max_len + 4, 60)


def build_report(results: list[dict], output_dir: str, filename: str) -> str:
    """
    Build the 3-sheet Excel report.

    Parameters
    ----------
    results : list of dicts, each containing:
        company_name, mca_result, web_result, classification_result
    output_dir : folder to save into
    filename   : file name (e.g. 'vendor_due_diligence_report.xlsx')

    Returns
    -------
    Absolute path to the saved file.
    """
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)

    # ------------------------------------------------------------------ #
    # Sheet 1 — Executive Summary
    # ------------------------------------------------------------------ #
    summary_rows = []
    counts = {"Verified": 0, "Review Required": 0, "Insufficient Evidence": 0}

    for r in results:
        cls = r["classification_result"]
        counts[cls["classification"]] += 1
        mca = r["mca_result"].get("data") or {}
        web = r["web_result"]
        summary_rows.append({
            "Company Name": r["company_name"],
            "CIN": mca.get("cin", "N/A"),
            "Status": mca.get("status", "Unknown"),
            "Score": cls["score"],
            "Classification": cls["classification"],
            "Website": web.get("website") or "—",
            "Negative Signals": "; ".join(web.get("news_negative", [])) or "None",
        })

    df_summary = pd.DataFrame(summary_rows)

    # ------------------------------------------------------------------ #
    # Sheet 2 — Detailed Findings
    # ------------------------------------------------------------------ #
    detail_rows = []
    for r in results:
        cls = r["classification_result"]
        mca = r["mca_result"].get("data") or {}
        web = r["web_result"]
        detail_rows.append({
            "Company Name": r["company_name"],
            "Match Type": r["mca_result"].get("match_type", "none"),
            "CIN": mca.get("cin", "N/A"),
            "MCA Status": mca.get("status", "Unknown"),
            "Incorporation Date": mca.get("incorporation_date", "N/A"),
            "Registered Office": mca.get("registered_office", "N/A"),
            "Directors": ", ".join(mca.get("directors", [])) or "N/A",
            "Authorized Capital (INR Cr)": mca.get("authorized_capital", "N/A"),
            "Paid-up Capital (INR Cr)": mca.get("paid_up_capital", "N/A"),
            "Activity": mca.get("activity", "N/A"),
            "Website": web.get("website") or "N/A",
            "LinkedIn": web.get("linkedin") or "N/A",
            "Affiliations": ", ".join(web.get("affiliations", [])) or "N/A",
            "Negative Signals": "; ".join(web.get("news_negative", [])) or "None",
            "Score": cls["score"],
            "Classification": cls["classification"],
            "Reasoning": cls["reasoning"],
        })

    df_detail = pd.DataFrame(detail_rows)

    # ------------------------------------------------------------------ #
    # Sheet 3 — Audit Log
    # ------------------------------------------------------------------ #
    audit_rows = []
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    for r in results:
        cls = r["classification_result"]
        breakdown = cls["score_breakdown"]
        audit_rows.append({
            "Timestamp": now,
            "Company Name": r["company_name"],
            "MCA Match Type": r["mca_result"].get("match_type", "none"),
            "CIN Verified Score": breakdown.get("cin_verified", 0),
            "Active Status Score": breakdown.get("active_status", 0),
            "Directors Score": breakdown.get("directors_found", 0),
            "Incorp. Date Score": breakdown.get("incorporation_date", 0),
            "Reg. Office Score": breakdown.get("registered_office", 0),
            "Web Presence Score": breakdown.get("web_presence", 0),
            "No Negatives Score": breakdown.get("no_negative_signals", 0),
            "Total Score": cls["score"],
            "Classification": cls["classification"],
        })

    df_audit = pd.DataFrame(audit_rows)

    # Write all three sheets via pandas (creates the workbook)
    with pd.ExcelWriter(filepath, engine="openpyxl") as writer:
        df_summary.to_excel(writer, sheet_name="Executive Summary", index=False, startrow=5)
        df_detail.to_excel(writer, sheet_name="Detailed Findings", index=False)
        df_audit.to_excel(writer, sheet_name="Audit Log", index=False)

    # ------------------------------------------------------------------ #
    # Post-process with openpyxl for colours & formatting
    # ------------------------------------------------------------------ #
    wb = load_workbook(filepath)

    # --- Sheet 1 formatting ---
    ws1 = wb["Executive Summary"]

    # Title banner
    ws1.insert_rows(1, 5)
    ws1.merge_cells("A1:G1")
    title_cell = ws1["A1"]
    title_cell.value = "VENDOR DUE DILIGENCE REPORT"
    title_cell.fill = FILLS["header"]
    title_cell.font = Font(color="FFFFFF", bold=True, name="Calibri", size=16)
    title_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[1].height = 30

    ws1.merge_cells("A2:G2")
    sub = ws1["A2"]
    sub.value = f"Generated: {now}  |  Total Vendors: {len(results)}  |  " \
                f"Verified: {counts['Verified']}  |  Review Required: {counts['Review Required']}  |  " \
                f"Insufficient Evidence: {counts['Insufficient Evidence']}"
    sub.fill = FILLS["subheader"]
    sub.font = Font(color="FFFFFF", name="Calibri", size=10)
    sub.alignment = Alignment(horizontal="center", vertical="center")

    # Blank separator rows
    for row_idx in range(3, 6):
        for col_idx in range(1, 8):
            ws1.cell(row=row_idx, column=col_idx).fill = PatternFill("solid", fgColor="F8F9FA")

    # Header row (row 6 after insert)
    header_row = 6
    for cell in ws1[header_row]:
        cell.fill = FILLS["header"]
        cell.font = FONT_WHITE_BOLD
        cell.alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[header_row].height = 20

    # Data rows colour coding
    for row in ws1.iter_rows(min_row=header_row + 1, max_row=ws1.max_row):
        cls_cell = None
        for cell in row:
            if cell.column == 5:  # Classification column
                cls_cell = cell
                break
        if cls_cell and cls_cell.value in FILLS:
            fill = FILLS[cls_cell.value]
            for cell in row:
                cell.fill = fill
                cell.font = FONT_NORMAL
                cell.alignment = Alignment(vertical="center", wrap_text=True)
        ws1.row_dimensions[row[0].row].height = 18

    _apply_border(ws1, header_row, ws1.max_row, 1, 7)
    _auto_width(ws1)
    ws1.freeze_panes = ws1.cell(row=header_row + 1, column=1)

    # --- Sheet 2 formatting ---
    ws2 = wb["Detailed Findings"]
    for cell in ws2[1]:
        cell.fill = FILLS["header"]
        cell.font = FONT_WHITE_BOLD
        cell.alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[1].height = 22

    cls_col_idx = df_detail.columns.tolist().index("Classification") + 1
    for row in ws2.iter_rows(min_row=2, max_row=ws2.max_row):
        cls_val = row[cls_col_idx - 1].value
        if cls_val in FILLS:
            for cell in row:
                cell.fill = FILLS[cls_val]
                cell.font = FONT_NORMAL
                cell.alignment = Alignment(vertical="top", wrap_text=True)
        ws2.row_dimensions[row[0].row].height = 60

    _apply_border(ws2, 1, ws2.max_row, 1, len(df_detail.columns))
    _auto_width(ws2)
    ws2.freeze_panes = ws2["A2"]

    # --- Sheet 3 formatting ---
    ws3 = wb["Audit Log"]
    for cell in ws3[1]:
        cell.fill = FILLS["subheader"]
        cell.font = FONT_WHITE_BOLD
        cell.alignment = Alignment(horizontal="center")
    ws3.row_dimensions[1].height = 18

    for row in ws3.iter_rows(min_row=2, max_row=ws3.max_row):
        for cell in row:
            cell.font = FONT_NORMAL
            cell.alignment = Alignment(vertical="center")
        ws3.row_dimensions[row[0].row].height = 16

    _apply_border(ws3, 1, ws3.max_row, 1, len(df_audit.columns))
    _auto_width(ws3)
    ws3.freeze_panes = ws3["A2"]

    wb.save(filepath)
    return os.path.abspath(filepath)


def save_csv_log(results: list[dict], output_dir: str, filename: str) -> str:
    """Save a flat CSV audit log alongside the Excel report."""
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "timestamp", "company_name", "cin", "status",
            "score", "classification", "match_type",
        ])
        writer.writeheader()
        for r in results:
            mca = r["mca_result"].get("data") or {}
            cls = r["classification_result"]
            writer.writerow({
                "timestamp": now,
                "company_name": r["company_name"],
                "cin": mca.get("cin", "N/A"),
                "status": mca.get("status", "Unknown"),
                "score": cls["score"],
                "classification": cls["classification"],
                "match_type": r["mca_result"].get("match_type", "none"),
            })

    return os.path.abspath(filepath)
