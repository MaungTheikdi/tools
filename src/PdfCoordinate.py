import fitz

def get_checkbox_coordinates(pdf_path, output_file="checkbox_coordinates_tl.txt"):
    doc = fitz.open(pdf_path)
    checkbox_coords = []
    
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        # for "□" characters
        instances = page.search_for("□")
        
        for inst in instances:
            # Convert to millimeters (1 point = 0.3528 mm)
            x_mm = inst.x0 * 0.3528
            y_mm = inst.y0 * 0.3528 #(page.rect.height - inst.y0) * 0.3528  # PDFs have origin at bottom-left is y1
            checkbox_coords.append({
                "page": page_num + 1,
                "x_mm": round(x_mm, 1),
                "y_mm": round(y_mm, 1),
                "text": "□"
            })
    
    # to text file
    with open(output_file, "w", encoding="utf-8") as f:
        for coord in checkbox_coords:
            f.write(f"//Page {coord['page']}: □ at\n$pdf->putText({coord['x_mm']-1}, {coord['y_mm']}, '✓', 8);\n") #+0.4 -1.6
    
    return checkbox_coords

coordinates = get_checkbox_coordinates("assets/pdfs/employment_conditions_tl.pdf")
print(f"Checkbox coordinates saved to {coordinates}.")
