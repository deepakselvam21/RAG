from sentence_transformers import SentenceTransformer

from document_loader import DocumentLoader
from text_splitter import create_chunks


class Embedder:

    def __init__(self):

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2" #specifies the pre-trained model to be used for generating sentence embeddings. In this case, the "all-MiniLM-L6-v2" model is a compact version of the MiniLM architecture, which is designed for efficient and effective sentence embedding generation. The SentenceTransformer class from the sentence_transformers library is used to load this model and create an instance that can be used to encode text into embeddings.
        )

    def embed_chunks(self, chunks):

        texts = [
            chunk["text"] #creates a list of text chunks by iterating through each chunk in the input chunks list and extracting the "text" field from each chunk dictionary. This list of text chunks is stored in the texts variable, which will be passed to the model's encode method to generate embeddings for each chunk of text.
            for chunk in chunks
        ]

        embeddings = self.model.encode( #calls the encode method of the model instance, passing the list of text chunks (texts) as an argument. The encode method processes each text chunk and generates a corresponding embedding vector for each chunk. The resulting list of embedding vectors is stored in the embeddings variable, which can be used for various downstream tasks such as similarity search, clustering, or classification.
            texts
        )

        return embeddings

    def create_embedding_records(
        self,
        chunks ):

        embeddings = self.embed_chunks( chunks )

        records = []

        for chunk, vector in zip( #iterates through both the chunks and their corresponding embedding vectors simultaneously using the zip function. This allows us to access each chunk and its associated embedding vector in the same loop iteration. The chunk variable represents the current text chunk being processed, while the vector variable represents the corresponding embedding vector generated for that chunk.
            chunks,
            embeddings
        ):

            records.append(
                {
                    "chunk_id": chunk["chunk_id"],
                    "source": chunk["source"],
                    "text": chunk["text"],
                    "embedding": vector
                }
            )

        return records


if __name__ == "__main__":

    loader = DocumentLoader(
        "data/company_docs"
    )

    docs = loader.load_documents()

    chunks = create_chunks(
        docs
    )

    embedder = Embedder()

    records = embedder.create_embedding_records(
        chunks
    )

    print(
        f"\nTotal Records: {len(records)}\n"
    )

    print("=" * 50)

    print(
        "Chunk ID:",
        records[0]["chunk_id"]
    )

    print()

    print(
        "Source:",
        records[0]["source"]
    )

    print()

    print(
        "Text:"
    )

    print(
        records[0]["text"]
    )

    print()

    print(
        "Embedding Dimension:",
        len(records[0]["embedding"])
    )

    print()

    print(
        "First 10 Values:"
    )

    print(
        records[0]["embedding"][:10]
    )