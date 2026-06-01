from pathlib import Path
from pypdf import PdfReader
class DocumentLoader:
    def __init__(self, folder_path):
        self.folder_path = Path(folder_path)

    def load_txt(self, file_path):
        with open(file_path, "r", encoding="utf-8") as file:#opens the file in read mode with utf-8 encoding(all characters are represented in a standard way)
            return file.read()

    def load_pdf(self, file_path):
        reader = PdfReader(file_path) #creates a PdfReader object to read the PDF file specified by file_path

        text = ""#initializes an empty string variable text to store the extracted text from the PDF pages

        for page in reader.pages:#iterates through each page in the PDF document using a for loop. The reader.pages attribute provides access to the individual pages of the PDF.
            text += page.extract_text() + "\n" #uses the extract_text() method of the page object to extract the text content from the current page. The extracted text is then appended to the text variable, along with a newline character ("\n") to separate the content of different pages.

        return text #returns the complete extracted text from all the pages of the PDF document as a single string.

    def load_documents(self): #initializes an empty list called documents to store the loaded documents. It then iterates through each file in the specified folder using self.folder_path.iterdir(). For each file, it checks the file extension (suffix) to determine whether it's a .txt or .pdf file. Depending on the file type, it calls the appropriate loading method (load_txt or load_pdf) to extract the text content. The filename and extracted content are stored as a dictionary in the documents list, which is returned at the end of the method.
        documents = []

        for file in self.folder_path.iterdir():#loops through each file in the specified folder using self.folder_path.iterdir(). This method returns an iterator that yields Path objects for each file in the directory.

            if file.suffix == ".txt":
                text = self.load_txt(file)

            elif file.suffix == ".pdf":
                text = self.load_pdf(file)

            else:
                continue

            documents.append(
                {
                    "filename": file.name,
                    "content": text
                }
            )

        return documents


if __name__ == "__main__":

    loader = DocumentLoader( #creates an instance of the DocumentLoader class, passing the path to the folder containing the documents as an argument
           "data/company_docs"
    )

    docs = loader.load_documents()  #calls the load_documents method of the loader instance to load the documents from the specified folder. The loaded documents are stored in the docs variable.

    for doc in docs:
        print("=" * 50)
        print(doc["filename"])
        print(doc["content"][:300])