marks = [
    int(input(f"Enter mark {index}: "))
    for index in range(1, 7)
]
print("Entered marks:", marks)
marks.sort()
print("Sorted marks:", marks)
