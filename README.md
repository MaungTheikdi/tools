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
