from pypdf import PdfReader
from text_cleaner import clean_text
from text_chunker import chunk_text
from embedding_generator import generate_embeddings
from vector_store import store_embeddings

# PDF loading
pdf = PdfReader("data/Employee-Handbook-for-Nonprofits-and-Small-Businesses.pdf")

text = ""

for page in pdf.pages:
    text += page.extract_text() or ""

# Text cleaning
cleaned_text = clean_text(text)

# Text chunking
chunks = chunk_text(cleaned_text)

print("Total chunks:", len(chunks))

# Embedding generation
embeddings = generate_embeddings(chunks)
# Store embeddings
store_embeddings(chunks, embeddings)

print("Embeddings generated successfully!")
print("Embedding shape:", embeddings.shape)
print("First embedding:", embeddings[0])