import PyPDF2
try:
    with open('/home/claudiu/Licenta/documentatie/declaratie_semnata.pdf', 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            print(page.extract_text())
except Exception as e:
    print(e)
