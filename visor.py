import tkinter as tk
from tkinter import filedialog
import pandas as pd
import os

def reemplazar_excel(ruta_entrada):
    carpeta = os.path.dirname(ruta_entrada)
    nombre, ext = os.path.splitext(os.path.basename(ruta_entrada))
    nombre_salida = os.path.join(carpeta, f"{nombre}_m.xlsx")  

    try:
        ext = ext.lower()
        if ext == ".xlsx":
            df_dict = pd.read_excel(ruta_entrada, sheet_name=None, engine="openpyxl")
        elif ext == ".xls":
            df_dict = pd.read_excel(ruta_entrada, sheet_name=None, engine="xlrd")
        elif ext == ".csv":
            df_dict = {"Hoja1": pd.read_csv(ruta_entrada)}
        else:
            raise ValueError("Formato de archivo no soportado")

        # Contador global de reemplazos
        total_reemplazos = 0

        for hoja, df in df_dict.items():
            # Contar ocurrencias de '¥' antes del reemplazo
            reemplazos = sum(
                df[col].apply(lambda x: x.count("¥") if isinstance(x, str) else 0).sum()
                for col in df.columns
            )
            total_reemplazos += reemplazos

            # Hacer el reemplazo
            df = df.apply(lambda col: col.map(lambda x: x.replace("¥", "ni") if isinstance(x, str) else x))

            if "RUC" in df.columns:
                df["RUC"] = df["RUC"].astype(str)
            if "TEL" in df.columns:
                df["TEL"] = df["TEL"].astype(str)

            df_dict[hoja] = df

        # Guardar siempre como .xlsx
        with pd.ExcelWriter(nombre_salida, engine="openpyxl") as writer:
            for hoja, df in df_dict.items():
                df.to_excel(writer, sheet_name=hoja, index=False)
                ws = writer.sheets[hoja]
                if "RUC" in df.columns:
                    col_idx = df.columns.get_loc("RUC") + 1
                    for cell in ws.iter_cols(min_col=col_idx, max_col=col_idx, min_row=2):
                        for c in cell:
                            c.number_format = "@"
                if "TEL" in df.columns:
                    col_idx = df.columns.get_loc("TEL") + 1
                    for cell in ws.iter_cols(min_col=col_idx, max_col=col_idx, min_row=2):
                        for c in cell:
                            c.number_format = "@"

        # Ventana personalizada con contador de reemplazos
        mostrar_resultado(nombre_salida, ruta_archivo=nombre_salida, reemplazos=total_reemplazos)

    except Exception as e:
        mostrar_resultado(f"Error: {e}")

def mostrar_resultado(mensaje, ruta_archivo=None, reemplazos=0):
    resultado = tk.Toplevel(ventana)
    resultado.title("Proceso completado")
    resultado.geometry("300x150")          
    resultado.configure(bg="#4472C4")      

    nombre_archivo = os.path.basename(mensaje)

    lbl = tk.Label(
        resultado,
        text=f"Archivo procesado.\nSe reemplazaron {reemplazos} caracteres.\nGuardado como:\n{nombre_archivo}",
        bg="#E4E8E2",
        fg="black",
        font=("Arial", 8, "bold"),
        wraplength=320,
        justify="center"
    )
    lbl.pack(expand=True, padx=10, pady=10)

    def cerrar_y_abrir():
        resultado.destroy()
        ventana.destroy()   # 🔹 cierra toda la aplicación
        if ruta_archivo:
            carpeta = os.path.dirname(ruta_archivo)
            os.startfile(carpeta)

    btn_cerrar = tk.Button(
        resultado,
        text="Salir",
        command=cerrar_y_abrir,
        bg="#D0D0DD",
        fg="black",
        font=("Arial", 8, "bold"),
        relief="raised",
        padx=10, pady=5
    )
    btn_cerrar.pack(pady=10)

def seleccionar_archivo():
    ruta = filedialog.askopenfilename(
        title="Selecciona un archivo Excel",
        filetypes=[("Archivos Excel", "*.xls")]
    )
    if ruta:
        reemplazar_excel(ruta)

# Ventana principal
ventana = tk.Tk()
ventana.title("Convertidor de Excel")
ventana.geometry("300x150")
ventana.configure(bg="#4472C4")

#ventana.iconbitmap("conver.ico")

btn = tk.Button(
    ventana,
    text="Seleccionar un archivo Excel (XLS)",
    command=seleccionar_archivo,
    bg="#D0D0DD",
    fg="black",
    font=("Arial", 8, "bold"),
    relief="raised",
    padx=10, pady=5
)
btn.pack(expand=True, pady=40)

ventana.mainloop()