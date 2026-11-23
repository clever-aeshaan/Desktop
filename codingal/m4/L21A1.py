student_info = {
    "id1" : {'name' : 'ben', 'subject' : 'geography', 'class' : 5},
    "id2" : {'name' : 'mar', 'subject' : 'geography', 'class' : 6},
    "id3" : {'name' : 'sar', 'subject' : 'science', 'class' : 7},
    "id4" : {'name' : 'sat', 'subject' : 'math', 'class' : 5},
    "id5" : {'name' : 'sat', 'subject' : 'math', 'class' : 5},
}

result = {}
seenval = []

for student_info,details in student_info.items():
    uniquekey = (details['name'], details['subject'], details['class'])

    if uniquekey not in seenval:
        seenval.append(uniquekey)
        result[student_info] = details

for k, v in result.items():
    print(k, ":", v)