from fpdf import FPDF
from datetime import datetime
from config import BRAND_CONFIG

class ReportePDF(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 14)
        self.cell(0, 8, BRAND_CONFIG["nombre_empresa"], ln=True, align="L")
        self.set_font("Helvetica", "", 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 5, f"{BRAND_CONFIG['subtitulo']} | Generado: {datetime.now().strftime('%d/%m/%Y %H:%M')}", ln=True)
        self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Contacto: {BRAND_CONFIG['contacto']} - Pág. {self.page_no()}", align="C")

def generar_pdf_comparativo(origen: str, destino: str, fecha: str, adultos: int, resultados: dict) -> bytes:
    pdf = ReportePDF(orientation="L", unit="mm", format="A4")
    pdf.add_page()
    pdf.set_text_color(0, 0, 0)

    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, f"Cotización: {origen} -> {destino} | Salida: {fecha} | Pasajeros: {adultos} adulto(s)", ln=True)
    pdf.ln(3)

    # Sección Micros
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "1. Opciones Terrestres (Micros y Conexiones)", ln=True)
    _dibujar_tabla(pdf, resultados["micros"], es_vuelo=False)
    pdf.ln(5)

    # Sección Vuelos
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "2. Opciones Aéreas", ln=True)
    _dibujar_tabla(pdf, resultados["vuelos"], es_vuelo=True)

    return bytes(pdf.output())

def _dibujar_tabla(pdf: FPDF, filas: list, es_vuelo: bool):
    if not filas:
        pdf.set_font("Helvetica", "I", 9)
        pdf.cell(0, 7, "Sin resultados disponibles para esta ruta.", ln=True)
        return

    headers = ["Aerolínea" if es_vuelo else "Empresa", "Salida / Llegada Est.", "Conexiones", "Servicio / Cabina", "Moneda", "Total"]
    widths = [45, 55, 75, 45, 20, 35]

    pdf.set_font("Helvetica", "B", 9)
    pdf.set_fill_color(230, 236, 245)
    for h, w in zip(headers, widths):
        pdf.cell(w, 7, h, border=1, fill=True)
    pdf.ln()

    pdf.set_font("Helvetica", "", 8)
    for f in filas:
        valores = [
            f["operador"],
            f"{f['salida']} -> {f['llegada_estimada']}",
            f["conexiones"],
            f["servicio"],
            f["moneda"],
            f"{f['precio_total']:,.2f}"
        ]
        for val, w in zip(valores, widths):
            pdf.cell(w, 7, str(val)[:42], border=1)
        pdf.ln()
