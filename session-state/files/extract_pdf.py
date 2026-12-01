from pypdf import PdfReader

path = r"D:\SQLSMS\7_apta_uy_tapsyrmasy_tuzetilgen.docx.pdf"
reader = PdfReader(path)
output = [f"PAGES {len(reader.pages)}"]
for index, page in enumerate(reader.pages, start=1):
	output.append(f"---PAGE {index}---")
	output.append(page.extract_text() or "")

with open(r"D:\VS C#\Capstone Project\session-state\files\extracted.txt", "w", encoding="utf-8") as file:
	file.write("\n".join(output))
