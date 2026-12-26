data = {
    "name": "",
    "marks": 0,
    "subjects": [],
    "active": False
}

print("1",bool(data))              # True
print("2",bool(data["name"]))      # False
print("3",bool(data["marks"]))     # False
print("4",bool(data["subjects"]))  # False
print("5",bool(data["active"]))    # False
print("6",not data)                # False
print("7",not data["subjects"])    # True