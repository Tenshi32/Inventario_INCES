from flask import send_file
from fpdf import FPDF
import io

class ReportePDF(FPDF):
    def __init__(self, filtros_resumen="", *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.filtros_resumen = filtros_resumen

    def header(self):
        # Encabezado personalizado en cada página
        self.set_font("Helvetica", "B", 14)
        self.cell(0, 8, "Inventario INCES - Reporte de Dispositivos", ln=True, align="L")

        self.set_font("Helvetica", "", 9)
        self.set_text_color(90, 90, 90)
        if self.filtros_resumen:
            self.cell(0, 6, f"Filtros: {self.filtros_resumen}", ln=True)
        self.ln(4)
        self.set_text_color(0, 0, 0)

    def footer(self):
        # Pie de página con número de página
        self.set_y(-12)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(110, 110, 110)
        self.cell(0, 8, f"Página {self.page_no()}/{{nb}}", align="C")

def ReportList (filas, filtros):

    pdf = ReportePDF(
        filtros_resumen=" | ".join(filtros),
        orientation="L", unit="mm", format="letter", )

    pdf.alias_nb_pages()
    pdf.add_page()

    # Encabezados de tabla
    anchos = [35, 50, 45, 50, 45, 30]
    titulos = ["Código", "Tipo", "Marca", "Modelo", "Serial", "Status"]

    pdf.set_font("Helvetica", "B", 10)
    pdf.set_fill_color(31, 78, 120)
    pdf.set_text_color(255, 255, 255)
    for ancho, titulo in zip(anchos, titulos):
        pdf.cell(ancho, 8, titulo, border=1, align="C", fill=True)
    pdf.ln()

    # Filas de datos
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(0, 0, 0)

    if not filas:
        pdf.cell(sum(anchos), 9, "No se encontraron registros con los filtros indicados.", border=1, align="C")
        pdf.ln()
    else:
        for idx, fila in enumerate(filas):
            relleno = idx % 2 == 1
            pdf.set_fill_color(244, 246, 249) if relleno else pdf.set_fill_color(255, 255, 255)

            valores = [
                str(fila["cd_dispositivo"] or "-"),
                str(fila["tipo_dispositivo"] or "-"),
                str(fila["marca"] or "S/Marca"),
                str(fila["modelo"] or "S/Modelo"),
                str(fila["serial"] or "S/N"),
                str(fila["statu"] or "-"),
            ]
            for ancho, val in zip(anchos, valores):
                pdf.cell(ancho, 8, val, border=1, align="L", fill=relleno)
            pdf.ln()

    pdf.ln(4)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 8, f"Total de registros: {len(filas)}", ln=True)

    # Salida en memoria para Flask
    salida = pdf.output()
    buffer = io.BytesIO(bytes(salida))
    buffer.seek(0) 

    return send_file(
        buffer,
        mimetype="application/pdf",
        as_attachment=True,
        download_name="reporte_dispositivos.pdf",
    )