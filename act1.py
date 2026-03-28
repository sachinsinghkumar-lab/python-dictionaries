#this rewmoves duplicates from the python dictiobary 
students_data={
    "id1": {"name": "Sara", "class": "V"},
    "id2": {"name": "David", "class": "V"},
    "id3": {"name": "Sara", "class": "V"},
    "id3": {"name": "David", "class": "V"},
}

result={}
seen = set()

for sid,details in students_data.items():
    key = (details['name'],details['class'])

    if key not in seen:
        seen.add(key)
        result[sid] = details
print(result)