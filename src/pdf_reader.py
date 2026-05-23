

import fitz  
import os


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Open a PDF file and extract all readable text from its pages.

    Parameters
    ----------
    pdf_path : str
        Absolute or relative path to the PDF file on disk.

    Returns
    -------
    str
        The concatenated text of all pages.

    Raises
    ------
    FileNotFoundError
        If the file path does not exist.
    ValueError
        If the PDF contains no extractable text (e.g. scanned image PDF).
    """

  
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"File not found: {pdf_path}")

    # 2. Open the PDF document
    doc = fitz.open(pdf_path)
    full_text = ""


    for page_num in range(len(doc)):
        page = doc[page_num]
        page_text = page.get_text()         

        if page_text.strip():                
            full_text += f"\n--- Page {page_num + 1} ---\n{page_text}"

    doc.close()

   
    if not full_text.strip():
        raise ValueError(
            "No readable text found in this PDF. "
            "The file may be a scanned image — try OCR software first."
        )

    return full_text.strip()


def extract_text_from_upload(uploaded_file) -> str:
    """
    Helper for Streamlit: accepts a file-like object from st.file_uploader,
    saves it temporarily to disk, extracts text, then removes the temp file.

    Parameters
    ----------
    uploaded_file : UploadedFile
        The Streamlit UploadedFile object.

    Returns
    -------
    str
        Extracted text content.
    """
    import tempfile

    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.getvalue())
        tmp_path = tmp.name

    try:
        text = extract_text_from_pdf(tmp_path)
    finally:
        
        os.unlink(tmp_path)

    return text
