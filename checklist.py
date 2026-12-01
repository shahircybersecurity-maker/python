marks={
    "math": 78,
    "english": 45,
    "science": 60
}

passed_subjects=0

for key, value in marks.items():
  print(f"{key}: {value}")
  if value>=50:
    passed_subjects+=1
    print("you passed")  
  else:  
    print("you failed")  

print(f"you passed:{passed_subjects}")