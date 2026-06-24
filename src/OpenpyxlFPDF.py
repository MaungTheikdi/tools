from openpyxl import load_workbook
from fpdf import FPDF
from openpyxl.utils import get_column_letter

class PDF(FPDF):
    def __init__(self, orientation='P', unit='mm', format='A4'):
        super().__init__(orientation=orientation, unit=unit, format=format)
        self.add_page()
        # Use a font that supports your target languages (excluding Arabic)
        self.add_font('NotoSans', '', 'assets/fonts/Pyidaungsu-1.8.3_Regular.ttf', uni=True)
        self.set_font('NotoSans', '', 10)

def xlsx_to_pdf(xlsx_path, pdf_path):
    # Load workbook and active worksheet
    wb = load_workbook(xlsx_path)
    ws = wb.active
    
    # Initialize PDF
    pdf = PDF()
    
    # Calculate column widths based on Excel column dimensions
    col_widths = []
    for col in ws.iter_cols():
        # Get Excel column width (converting from Excel units to mm)
        excel_width = ws.column_dimensions[get_column_letter(col[0].column)].width or 8.43
        pdf_width = excel_width * 3.5  # Approximate conversion
        col_widths.append(pdf_width)
    
    # Set default line height based on Excel row height
    default_line_height = ws.row_dimensions[1].height or 15
    line_height = default_line_height * 0.35  # Approximate conversion to mm
    
    # Process each row
    for row in ws.iter_rows(values_only=True):
        # Check if we need a new page (leave 20mm margin at bottom)
        if pdf.get_y() + line_height > pdf.h - 20:
            pdf.add_page()
        
        # Process each cell in the row
        for i, cell in enumerate(row):
            # Handle None values and ensure string conversion
            text = str(cell) if cell is not None else ""
            
            # Adjust cell width if we have calculated widths
            cell_width = col_widths[i] if i < len(col_widths) else 30
            
            # MultiCell for text wrapping (adjust height automatically)
            pdf.multi_cell(
                w=cell_width,
                h=line_height,
                txt=text,
                border=0,
                align='L',
                fill=False
            )
            pdf.set_xy(pdf.get_x() + cell_width, pdf.get_y() - line_height)
        
        # Move to next line after each row
        pdf.ln(line_height)
    
    # Output the PDF
    pdf.output(pdf_path)

# Usage
xlsx_to_pdf('assets/xlsx/test.xlsx', 'output.pdf')