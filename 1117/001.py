import openpyxl

wb = openpyxl.Workbook()
ws = wb.active

ws.append(['姓名','電話','地址'])
ws.append(['John','0987654321','taiwan'])
ws.append(['John','0987654321','taiwan'])
ws.append(['John','0987654321','taiwan'])
ws.append(['John','0987654321','taiwan'])
ws.append(['John','0987654321','taiwan'])

wb.save('output.xlsx')