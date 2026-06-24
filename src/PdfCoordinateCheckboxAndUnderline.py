import fitz

def get_form_coordinates(pdf_path, output_file="form_coordinates.txt"):
    doc = fitz.open(pdf_path)
    form_coords = {
        "checkboxes": [],
        "text_fields": []
    }
    
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        
        # Get checkboxes (looking for "□" characters)
        checkbox_instances = page.search_for("□")
        for inst in checkbox_instances:
            x_mm = inst.x0 * 0.3528
            y_mm = inst.y0 * 0.3528
            form_coords["checkboxes"].append({
                "page": page_num + 1,
                "x_mm": round(x_mm, 1),
                "y_mm": round(y_mm, 1),
                "text": "□"
            })
        
        # Get text fields (looking for "______" underlines)
        text_field_instances = page.search_for("______")
        for inst in text_field_instances:
            x_mm = inst.x0 * 0.3528
            y_mm = inst.y0 * 0.3528
            form_coords["text_fields"].append({
                "page": page_num + 1,
                "x_mm": round(x_mm, 1),
                "y_mm": round(y_mm, 1),
                "text": "______"
            })
    
    # Write to text file
    with open(output_file, "w", encoding="utf-8") as f:
        # Write checkbox coordinates
        f.write("=== CHECKBOXES ===\n")
        for coord in form_coords["checkboxes"]:
            f.write(f"Page {coord['page']}: □ at \n $pdf->putText({coord['x_mm']-1}, {coord['y_mm']}, '00', 8);\n")
        
        # Write text field coordinates
        f.write("\n=== TEXT FIELDS ===\n")
        for coord in form_coords["text_fields"]:
            f.write(f"Page {coord['page']}: ______ at ({coord['x_mm']}, {coord['y_mm']});\n")
    
    return form_coords

pdf_path = "assets/pdfs/employment_conditions_en.pdf"
coordinates = get_form_coordinates(pdf_path)  # Or your PDF file path
print(f"Form coordinates saved to form_coordinates.txt")