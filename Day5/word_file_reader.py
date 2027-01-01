from docx import Document

def read_word_file(file_path):
    doc = Document(file_path)

    content = "\n".join(
        paragraph.text for paragraph in doc.paragraphs
    )

    return content 

