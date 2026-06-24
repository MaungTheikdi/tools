from openpyxl import load_workbook
from fpdf import FPDF

def xlsx_to_pdf_openpyxl(input_file, output_file):
    # Load workbook
    wb = load_workbook(input_file)
    ws = wb.active
    
    # Create PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.add_font('NotoSans', '', 'assets/fonts/NotoSansCJKjp-Regular.ttf')
    pdf.set_font('NotoSans', '', 10)
    
    # Write data
    for row in ws.iter_rows(values_only=True):
        for cell in row:
            pdf.cell(40, 10, str(cell), border=0)
        pdf.ln()
    
    # Save PDF
    pdf.output(output_file)

# Usage
xlsx_to_pdf_openpyxl('assets/xlsx/test.xlsx', 'output.pdf')