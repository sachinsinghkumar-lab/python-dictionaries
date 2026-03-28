students = {
    "amit":"A",
    "sara":"B",
    "john":"A",
    "ravi":"C",
    "mira":"B"
}

freq = {}
for grade in students.values():
    if grade in freq:
        freq[grade] += 1
    else:
        freq[grade] = 1

print(freq)

