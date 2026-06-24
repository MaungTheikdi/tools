import cv2
from pyzbar import pyzbar

def find_best_scan(image):
    """
    Tries to find barcodes in the original, grayscale, and 
    thresholded versions of the image.
    """
    
    # 1. Try decoding the original image
    barcodes = pyzbar.decode(image)
    if barcodes:
        return barcodes

    # 2. If that fails, try decoding the grayscale image
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    barcodes = pyzbar.decode(gray)
    if barcodes:
        print("Tip: Decoding from grayscale image was successful.")
        return barcodes

    # 3. If that fails, try a binary thresholded image
    # This turns the image into pure black and white
    # You might need to adjust the '150' (the threshold value)
    try:
        _ , thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
        barcodes = pyzbar.decode(thresh)
        if barcodes:
            print("Tip: Decoding from thresholded image was successful.")
            return barcodes
    except Exception as e:
        print(f"Could not apply threshold (image may already be grayscale): {e}")

    # If all attempts fail, return an empty list
    return []

def read_barcodes_enhanced(image_path):
    """
    Reads barcodes/QR codes from an image, applying preprocessing.
    """
    # 1. Read the image
    try:
        image = cv2.imread(image_path)
        if image is None:
            print(f"Error: Could not read image from {image_path}")
            return
    except Exception as e:
        print(f"Error loading image: {e}")
        return

    # 2. Decode using our enhanced function
    barcodes = find_best_scan(image)

    # 3. Check if any barcodes were found
    if not barcodes:
        print(f"No barcodes or QR codes found in '{image_path}' (even after preprocessing).")
        return

    print(f"Found {len(barcodes)} barcode(s) in '{image_path}':\n")

    # 4. Loop and display results
    for barcode in barcodes:
        barcode_data = barcode.data.decode('utf-8')
        barcode_type = barcode.type

        print(f"  > Type: {barcode_type}")
        print(f"  > Data: {barcode_data}\n")

        # Draw box on the original color image
        (x, y, w, h) = barcode.rect
        cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(image, f"{barcode_data} ({barcode_type})", (x, y - 10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Display the final image
    print("Displaying image with detected barcodes. Press any key to close.")
    cv2.imshow("Barcode Reader", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# --- How to use the function ---

if __name__ == "__main__":
    # Make sure this path is correct!
    image_to_scan = 'assets/barcodeimg/img2.png' 
    read_barcodes_enhanced(image_to_scan)