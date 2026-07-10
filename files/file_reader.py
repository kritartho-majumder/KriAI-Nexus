import os

from pypdf import PdfReader
from docx import Document



def read_txt(path):

    try:

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as file:

            return file.read()

    except Exception as e:

        return f"TXT Read Error:\n{e}"




def read_pdf(path):

    try:

        reader = PdfReader(path)

        text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text + "\n"

        return text

    except Exception as e:

        return f"PDF Read Error:\n{e}"




def read_docx(path):

    try:

        doc = Document(path)

        text = ""

        for para in doc.paragraphs:

            text += para.text + "\n"

        return text

    except Exception as e:

        return f"DOCX Read Error:\n{e}"




def get_file_text(path):

    extension = os.path.splitext(path)[1].lower()


    if extension == ".txt":

        return read_txt(path)


    elif extension == ".pdf":

        return read_pdf(path)


    elif extension == ".docx":

        return read_docx(path)


    else:

        return "This file type is not supported yet."