questions=("what is book?", 
           "what is car?",
           "what is house?")
options=(("A.knowladge", "B.work", "C.skill"),
         ("A.sports", "B.cow ride", "C.automobile" ),
         ("A.true" , "B.living", "C.family"))

answers=("A",  "C" ,"B")
guesses=[]
score=0
question_num=0
for question in questions: 
   print("______________")
   print(question)
   for option in options[question_num]:
     print(option)
   guess=input("Enter A , B , C,:").upper()
   guesses.append(guess)
    
   if guess==answers[question_num] :
       score+=1
       print("correct")
   else:
       print("incorrect") 
       print(f" {answers[question_num]}is correct answer ")  
   question_num+=1
print("______________")
print("     RESULT     ")
print("______________")

print("answers", end="")
for answer in answers:
    print(answer, end=" ")
print() 
 
   
print("guesses", end="")
for guess in guesses:
    print(guess, end=" ")
print() 

score= int(score/len(questions)*100)
print(f"your score is:{score}?%")
 
 

 
        
       
       
    
   
       