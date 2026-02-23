import openpyxl
from pathlib import Path

p_wb = Path("Automate_the_Boring_Stuff_3e_onlinematerials") / "example3.xlsx"

wb = openpyxl.load_workbook(p_wb)
print(wb.sheetnames)    # The workbook's sheet's names

sheet = wb["Sheet3"]    # Get a sheet from the workbook
print(sheet) 

print(type(sheet))

print(sheet.title)      # Get the sheet's title as a string

another_sheet = wb.active
print(another_sheet)