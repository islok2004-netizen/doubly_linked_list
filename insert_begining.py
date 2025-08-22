# Step 1: Create nodes using dictionaries
a = {"data": 10, "previous": None, "next": None}
b = {"data": 20, "previous": None, "next": None}
c = {"data": 30, "previous": None, "next": None}

# Step 2: Link them forward
a["next"] = b
b["next"] = c

# Step 3: Link them backward
b["previous"] = a
c["previous"] = b

# Step 4: Head points to first node
head = a

# Step 5: Traverse forward
current = head
print("Forward:", end=" ")
while current:
    print(current["data"], end=" -> ")
    last = current   # keep track of last node
    current = current["next"]
print("None")

# Step 6: Traverse backward (from last node)
print("Backward:", end=" ")
current = last
while current:
    print(current["data"], end=" -> ")
    current = current["previous"]
print("None")
