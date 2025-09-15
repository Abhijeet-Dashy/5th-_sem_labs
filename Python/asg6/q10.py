marks_mid = {'Gopal': 10, 'Shyam': 20, 'Krishna': 15}
marks_end = {'Gopal': 60, 'Krishna': 55, 'Shyam': 50}

Exam = {name: [marks_mid[name], marks_end[name]] for name in marks_mid}
print(Exam)
