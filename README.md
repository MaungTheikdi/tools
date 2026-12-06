# Python tools

## Run HelloWorld on Windows

From the project folder, create a virtual environment once (Python 3 required):

```powershell
py -m venv .venv
```

Run the file without activating the environment:

```powershell
.\.venv\Scripts\python.exe .\src\HelloWorld.py
```

Expected output: `HelloWorld`. No third-party packages are required.

## Generate a URL QR code

Install the QR generator dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-qrcode.txt
```

Generate a `.jpg` image:

```powershell
.\.venv\Scripts\python.exe .\src\GenerateQRCodeForUrl.py "https://example.com" -o assets/example.jpg
```

Run without a URL to enter it at a prompt. The default output is `assets/qrcode.jpg`, relative to the current working directory. Output folders are created automatically, and the filename extension is always set to `.jpg`. An existing output file is overwritten.

## VS Code

Open this folder in VS Code and install the recommended Python and Python Debugger extensions. Use **Python: Select Interpreter** to select `.venv` if a different interpreter is already selected. Choose **Run HelloWorld** in Run and Debug, then press **F5** to debug or **Ctrl+F5** to run.

## Compress an image

Install the image dependency:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-image.txt
```

```powershell
.\.venv\Scripts\python.exe .\src\CompressImage.py .\assets\photo.jpg -q 80
.\.venv\Scripts\python.exe .\src\CompressImage.py .\assets\photo.png -o .\assets\photo.webp -q 75
```

The default output is a copy named with `_compressed` before its extension. JPEG, PNG and WebP output are supported; an existing output file is overwritten, but the input cannot be overwritten. Quality (1–95, default 80) applies to JPEG and WebP; PNG uses lossless optimization. Compression may not reduce every image's size. JPEG does not preserve transparency.

To compress all JPEG, PNG and WebP images directly inside `assets/before_compress`, run:

```powershell
.\.venv\Scripts\python.exe .\src\CompressImage.py -q 80
```

Files are saved with the same names in `assets/after_compress`; existing output files are overwritten. Subfolders are not processed. You can also specify an input directory and output directory with `-o`.

## Replace spaces in filenames

Rename files directly inside `assets/before_compress` by replacing each space with an underscore:

```powershell
.\.venv\Scripts\python.exe .\src\RenameFiles.py
```

Pass another directory as an argument to use it instead. Subfolders are not processed. Files whose new names already exist are skipped and reported; existing files are not overwritten. No third-party packages are required.

## Remove an image background

Install the background removal dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-background.txt
```

Remove the background from one image, or process all supported images in a folder:

```powershell
.\.venv\Scripts\python.exe .\src\RemoveBackground.py .\assets\photo.jpg
.\.venv\Scripts\python.exe .\src\RemoveBackground.py .\assets\photos -o .\assets\transparent
.\.venv\Scripts\python.exe .\src\RemoveBackground.py
```

The first run downloads the background-removal model and requires an internet connection. Individual images default to a `_no_background.png` file beside the original. With no input, images directly inside `assets/before_remove_background` are saved to `assets/after_remove_background`. JPEG, PNG and WebP inputs are supported; output is transparent PNG. Existing output files are skipped as errors, including when two inputs have the same stem. Subfolders are not processed.
