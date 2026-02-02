pip install pandas
pip install openpyxl
pip install xlrd
pip install pyxlsb
pip install xlrd==1.2.0
pip install --upgrade xlrd
pip install pyinstaller  (ejecutable en Windows)


///////////////////
PASOS PARA CREAR UN EJECUTABLE (.EXE) EN WINDOWS

1. Instalar PyInstaller
   - Abre la terminal (CMD o PowerShell).
   - Escribe:
     pip install pyinstaller

2. Ir a la carpeta del script
   - Supongamos que tu archivo se llama convertidor_excel.py
   - En la terminal, navega hasta la carpeta:
     cd C:\ruta\de\tu\proyecto

3. Crear el ejecutable
   - Ejecuta el siguiente comando:
     pyinstaller --onefile --windowed convertidor_excel.py

   Explicación:
   --onefile   → genera un único archivo .exe
   --windowed  → evita que se abra la consola negra de Python

4. Ubicación del ejecutable
   - Después de ejecutar PyInstaller, se crean varias carpetas.
   - El archivo final estará en:
     dist\convertidor_excel.exe

5. Opcional: agregar un icono
   - Si quieres que tu programa tenga un icono personalizado:
     pyinstaller --onefile --windowed --icon=icono.ico convertidor_excel.py

   Nota: el archivo icono.ico debe estar en la misma carpeta que tu script.

6. Ejecutar el programa
   - Haz doble clic en el archivo:
     dist\convertidor_excel.exe
   - Tu aplicación Tkinter se abrirá como cualquier programa de Windows.
