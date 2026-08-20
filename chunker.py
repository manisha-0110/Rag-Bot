import os


# Read the scraped content
with open(
    "data/raw/content.txt",
    "r",
    encoding="utf-8"
) as file:
    text = file.read()


# Remove unnecessary extra spaces
text = " ".join(text.split())


# Size of each chunk
chunk_size = 1000

# Overlap between chunks
overlap = 200


chunks = []

start = 0

while start < len(text):

    end = start + chunk_size

    chunk = text[start:end]

    chunks.append(chunk)

    start = end - overlap


# Create processed folder
os.makedirs("data/processed", exist_ok=True)


# Save chunks
with open(
    "data/processed/chunks.txt",
    "w",
    encoding="utf-8"
) as file:

    for i, chunk in enumerate(chunks):

        file.write(f"\n--- CHUNK {i + 1} ---\n")
        file.write(chunk)
        file.write("\n")


print("Chunking completed successfully!")
print(f"Total chunks created: {len(chunks)}")
print("Saved to: data/processed/chunks.txt")