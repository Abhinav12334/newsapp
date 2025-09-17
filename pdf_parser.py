# pdf_parser.py
import pdfplumber
import os

def extract_text_from_pdf(pdf_path: str):
    """
    Extract text from PDF file with error handling
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")
    
    try:
        text = ''
        with pdfplumber.open(pdf_path) as pdf:
            print(f"PDF has {len(pdf.pages)} pages")
            for i, page in enumerate(pdf.pages):
                page_text = page.extract_text()
                if page_text:
                    text += page_text + '\n'
                    print(f"Extracted text from page {i+1}: {len(page_text)} characters")
                else:
                    print(f"No text found on page {i+1}")
        
        print(f"Total extracted text: {len(text)} characters")
        return text.strip()
        
    except Exception as e:
        print(f"Error extracting text from PDF: {str(e)}")
        raise