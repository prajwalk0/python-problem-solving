## Document Filtering

documents = [
    {"page": 1, "content": "Introduction to PostgreSQL", "word_count": 120},
    {"page": 2, "content": "Database Configuration", "word_count": 350},
    {"page": 3, "content": "", "word_count": 0},
    {"page": 4, "content": "Client Authentication", "word_count": 280},
    {"page": 5, "content": "", "word_count": 0},
    {"page": 6, "content": "Database Roles", "word_count": 150},
    {"page": 7, "content": "Server Configuration", "word_count": 420}
]
# 1. Counts the total number of documents.
# 2. Extracts the page numbers of documents with empty content.
# 3. Extracts the titles (content) of documents containing more than 200 words.
# 4. Calculates the total word count of all documents.
# 5. Finds the page number of the document with the highest word count.

print("total no. of documents:", len(documents))
empty_pages=[]
long_documents = []
total_word_count = 0
highest_word_count = documents[0]["word_count"]
page_with_most_words = documents[0]["page"]
for doc in documents:
    #if doc["content"]== "":
    if not doc["content"]:
        empty_pages.append(doc["page"])
    if doc["word_count"] > 200:
        long_documents.append(doc["content"])
    total_word_count += doc['word_count']
    if doc["word_count"] > highest_word_count:
        highest_word_count = doc["word_count"]
        highest_word_count_page = doc["page"]

print("page numbers of documents with empty content is:", empty_pages) 
print("titles contraing more than 200 words is:", long_documents)   
print("the total word count of all documents:", total_word_count)
print("the page number containing highest word count is:", highest_word_count_page)