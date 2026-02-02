import openpyxl

def reemplazar_excel(ruta_entrada, ruta_salida):
    wb = openpyxl.load_workbook(ruta_entrada)
    for hoja in wb.sheetnames:
        ws = wb[hoja]
        for fila in ws.iter_rows():
            for celda in fila:
                if celda.value and isinstance(celda.value, str):
                    celda.value = celda.value.replace("¥", "ni")
    wb.save(ruta_salida)