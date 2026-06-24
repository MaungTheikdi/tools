import PyPDF2

# ပေါင်းမည့် PDF ဖိုင်အမည်များကို List ထဲထည့်ပါ
pdf_files = [r'd:\shienmee_tools\data\a-1.pdf', r'd:\shienmee_tools\data\a-2.pdf', r'd:\shienmee_tools\data\a-3.pdf', r'd:\shienmee_tools\data\a-4.pdf', r'd:\shienmee_tools\data\a-5.pdf']

# Merger Object တစ်ခုဆောက်ပါ
merger = PyPDF2.PdfMerger()

for pdf in pdf_files:
    # ဖိုင်တစ်ခုချင်းစီကို merger ထဲသို့ ပေါင်းထည့်ပါ
    merger.append(pdf)

# ရလာတဲ့ရလဒ်ကို ဖိုင်အသစ်အနေနဲ့ သိမ်းပါ
merger.write("merged_document.pdf")

# Merger ကို ပိတ်ပေးပါ
merger.close()

print("PDF ဖိုင်များ အောင်မြင်စွာ ပေါင်းပြီးပါပြီ။")