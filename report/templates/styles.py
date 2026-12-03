from openpyxl.styles import Alignment, Font, PatternFill

HEADER_FONT = Font(bold=True, color="FFFFFF")
HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_ALIGNMENT = Alignment(horizontal="center")
MONEY_FORMAT = '"R$" #,##0.00'
DATE_FORMAT = "dd/mm/yyyy"
MONEY_COLUMNS = ("preco_unitario", "total")
MONEY_INDICATORS = ("Faturamento", "Ticket médio")


def apply_styles(ws):
    headers = [cell.value for cell in ws[1]]
    for cell in ws[1]:
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = HEADER_ALIGNMENT

    for row in ws.iter_rows(min_row=2):
        for header, cell in zip(headers, row):
            if header in MONEY_COLUMNS:
                cell.number_format = MONEY_FORMAT
            elif header == "data":
                cell.number_format = DATE_FORMAT
            elif header == "valor" and row[0].value in MONEY_INDICATORS:
                cell.number_format = MONEY_FORMAT

    for column in ws.columns:
        ws.column_dimensions[column[0].column_letter].width = 20

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
