from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

text = "the cat is sitting on the mat"

embedding = model.encode(text)

print("Vector length:", len(embedding))
print("Embedding:", embedding)
