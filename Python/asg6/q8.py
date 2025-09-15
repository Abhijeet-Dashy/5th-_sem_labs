marks = {'Physics': 77, 'Math': 95, 'Chem': 67, 'Biology': 67}
min_value = min(marks.values())

min_marks = {key: value for key, value in marks.items() if value == min_value}

print(min_marks)

