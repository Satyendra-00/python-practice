"""Read and print the contents of file.txt using a context manager."""

with open("file.txt", "r", encoding="utf-8") as file:
    data = file.read()
print(data)
