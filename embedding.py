from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(chunks):
    """
    Convert text chunks into embeddings
    """

    embeddings = model.encode(chunks)

    return embeddings


def create_query_embedding(query):
    """
    Convert user question into embedding
    """

    query_embedding = model.encode(query)

    return query_embedding