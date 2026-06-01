import re # Regular expression module for text cleaning
from langchain_text_splitters import RecursiveCharacterTextSplitter # Importing the RecursiveCharacterTextSplitter class from the langchain_text_splitters module, which is used for splitting text into smaller chunks based on character limits.
from document_loader import DocumentLoader
def clean_text(text):
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip() # Replace multiple whitespace characters with a single space and remove leading/trailing whitespace
    return text
def split_text(text):

    splitter = RecursiveCharacterTextSplitter( #creates an instance of the RecursiveCharacterTextSplitter class, which is used to split the input text into smaller chunks based on specified parameters.
        chunk_size=500,
        chunk_overlap=100,
        length_function=len
    )

    return splitter.split_text(text) #calls the split_text method of the splitter instance, passing the cleaned text as an argument. This method splits the text into chunks based on the defined chunk size and overlap, and returns a list of text chunks.
def create_chunks(documents):

    all_chunks = []

    for doc in documents:

        cleaned_text = clean_text( #calls the clean_text function, passing the content of the current document (doc["content"]) as an argument. The clean_text function processes the text to remove extra whitespace and returns the cleaned version, which is stored in the cleaned_text variable.
            doc["content"]
        )

        chunks = split_text( #calls the split_text function, passing the cleaned text as an argument. The split_text function uses the RecursiveCharacterTextSplitter to divide the cleaned text into smaller chunks based on the defined chunk size and overlap. The resulting list of text chunks is stored in the chunks variable.
            cleaned_text
        )

        for idx, chunk in enumerate(chunks): #iterates through each chunk in the chunks list using a for loop. The enumerate function is used to get both the index (idx) and the chunk itself for each iteration.,simply index number for each chunk in the list of chunks.

            all_chunks.append(
                {
                    "chunk_id": f"{doc['filename']}_{idx}",
                    "source": doc["filename"],
                    "text": chunk
                }
            )

    return all_chunks



if __name__ == "__main__":

    loader = DocumentLoader(
        "data/company_docs"
    )

    docs = loader.load_documents()

    chunks = create_chunks(docs)

    print(f"\nTotal Chunks: {len(chunks)}\n")

    for chunk in chunks:

        print("=" * 50)

        print("ID:", chunk["chunk_id"])

        print("Source:", chunk["source"])

        print("Text:")

        print(chunk["text"])

        print()