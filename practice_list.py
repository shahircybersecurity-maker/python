marks = [35, 80, 55, 20, 90, 40]
grades_pass=[grade for grade in marks if grade > 50]
grades_fail=[grade for grade in marks if grade < 50]
bonus_for_pass=[grade + 5 for grade in marks if grade > 50]
print(f"fail:{grades_fail}")
print(f"passd:{grades_pass}")
print(f"bonus:{bonus_for_pass}")
print(f"Total pass:{len(grades_pass)}")