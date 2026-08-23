from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

HEADERS = [
    "款号", "样衣名称", "设计师", "样衣尺码",
    "面料名称", "面料用量(米)", "面料单价(元/米)", "面料金额(元)",
    "辅料名称", "辅料用量", "辅料单价(元)", "辅料金额(元)",
    "供应商", "备注"
]

def create_template(filename="服装样衣信息表_模板.xlsx"):
    wb = Workbook()
    ws = wb.active
    ws.title = "样衣信息"

    for col, header in enumerate(HEADERS, start=1):
        cell = ws.cell(1, col, header)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="6C63FF")
        cell.alignment = Alignment(horizontal="center")

    # 预留 100 行，设计师只填写黄色输入区域
    for row in range(2, 102):
        ws.cell(row, 8, f'=IF(OR(F{row}="",G{row}=""),"",F{row}*G{row})')
        ws.cell(row, 12, f'=IF(OR(J{row}="",K{row}=""),"",J{row}*K{row})')

    widths = [14, 22, 12, 12, 18, 14, 16, 15,
              18, 12, 14, 15, 22, 18]
    for i, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = width

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = "A1:N101"
    ws.row_dimensions[1].height = 28

    wb.save(filename)
    print(f"模板已生成：{filename}")

if __name__ == "__main__":
    create_template()
