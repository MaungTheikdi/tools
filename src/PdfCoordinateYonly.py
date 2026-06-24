import fitz

def get_unique_text_lines(pdf_path, output_file="unique_y_coordinates.txt"):
    doc = fitz.open(pdf_path)
    lines = {}
    
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        blocks = page.get_text("dict")["blocks"]
        
        for block in blocks:
            if "lines" in block:
                for line in block["lines"]:
                    if line["spans"]:  # Check if span exists
                        first_span = line["spans"][0]
                        y_pos = round(first_span["origin"][1] * 0.3528, 1)
                        text = first_span["text"].strip()
                        
                        # Only keep the first text for each unique Y position
                        if y_pos not in lines:
                            lines[y_pos] = {
                                "page": page_num + 1,
                                "text": text.split('\n')[0]  # Take first line if multi-line
                            }
    
    # Sort by Y coordinate (top to bottom)
    sorted_lines = sorted(lines.items(), key=lambda x: (x[1]["page"], x[0]))
    
    # Write to file
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"Unique text line Y-coordinates from {pdf_path}\n")
        #f.write("Format: Y(mm) | Page | Starting Text\n\n")
        f.write("Page | Format: Y  | Starting Text\n\n")
        
        for y_mm, data in sorted_lines:
            f.write(f"Page {data['page']} | {y_mm -3} | {data['text']}\n")
    
    print(f"Saved {len(lines)} unique line coordinates to {output_file}")
    return sorted_lines

# Usage
pdf_path = "assets/pdfs/employment_conditions_mm.pdf"
unique_lines = get_unique_text_lines(pdf_path)

# Sample output
print("\nFirst 10 unique lines:")
for y_mm, data in unique_lines[:10]:
    print(f"{y_mm}mm | Page {data['page']} | {data['text']}")