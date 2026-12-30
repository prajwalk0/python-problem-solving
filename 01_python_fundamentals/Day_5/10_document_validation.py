# Problem 10 — Document Cleaning and Validation

documents = [
    {
        "content": "  Introduction to PostgreSQL  ",
        "metadata": {"page_number": 1, "printed_page": 10}
    },
    {
        "content": "   ",
        "metadata": {"page_number": 2, "printed_page": 11}
    },
    {
        "content": "Database Configuration\n",
        "metadata": {"page_number": 3, "printed_page": None}
    },
    {
        "content": "",
        "metadata": {"page_number": 4, "printed_page": 13}
    },
    {
        "content": "\n  Client Authentication  \n",
        "metadata": {"page_number": 5, "printed_page": 14}
    },
    {
        "content": "Database Roles",
        "metadata": {"page_number": 6, "printed_page": 0}
    },
    {
        "content": "\t  \n",
        "metadata": {"page_number": 7, "printed_page": None}
    }
]

# 1. Count the total number of documents.
print("total no. of documents", len(documents))
# 2. Extract the page numbers of documents containing empty or whitespace-only content.
missing_content_page = []
missing_page_number = []
for doc in documents:
    if not doc["content"].strip():
        missing_content_page.append(doc["metadata"]["page_number"])
    if doc["metadata"]["printed_page"] is None:
        missing_page_number.append(doc["metadata"]["page_number"])

print("page no. of documents containing empty or whitespace-only:", missing_content_page)

# 3. Extract the page numbers of documents with missing printed page numbers (None).
print("page numbers of documents with missing printed page numbers are:", missing_page_number)
# 4. Create a new list called cleaned_documents containing documents with non-empty content after removing leading and trailing whitespace.
# 5. Preserve the metadata of each retained document.
# 6. Add a new field called word_count inside the metadata of each cleaned document.
cleaned_documents= []
for doc in documents:
    cleaned_content = doc["content"].strip()
    if cleaned_content:
        new_metadata = doc["metadata"].copy()
        new_metadata["word_count"] = len(cleaned_content.split()) 
        cleaned_documents.append({
            "content" : cleaned_content,
            "metadata" : new_metadata
        })

print("Cleaned Documents with non-empty content:", cleaned_documents)


# 7. Create a dictionary mapping each retained page number to its word count.
documents_word_count = {
    doc["metadata"]["page_number"]: doc["metadata"]["word_count"]
    for doc in cleaned_documents
}

print("Mapping page number to word counts:", documents_word_count)