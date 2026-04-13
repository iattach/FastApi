
def calculate_homework(home):
    sum = 0
    for h in home:
        sum += h
    final_grade = round(sum / len(home),2)
    print(final_grade)