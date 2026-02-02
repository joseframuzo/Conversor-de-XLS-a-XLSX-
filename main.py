from excel_utils import reemplazar_excel
from config import INPUT_FILE, OUTPUT_FILE

if __name__ == "__main__":
    reemplazar_excel(INPUT_FILE, OUTPUT_FILE)
    print("Archivo procesado correctamente.")