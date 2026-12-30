# Day 05 — Nested dictionary practice

doc = {
    "content": "Hello Python",
    "metadata": {
        "page_number": 1,
        "printed_page": 10
    }
}



doc["metadata"]["word_count"] = len(doc["content"].split())

print("Page number:",doc["metadata"]["page_number"])
print("Printed page:",doc["metadata"]["printed_page"])
print("Updating a dictionary:", doc)

original = {
    "content": "Hello Python",
    "metadata": {
        "page_number": 1,
        "printed_page": 10
    }
}

copied = original.copy()

copied["metadata"]["word_count"] = 2

print(original)
print(copied)

print(original is copied) # False
print(original["metadata"] is copied["metadata"]) # True