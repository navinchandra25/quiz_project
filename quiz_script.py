# Quiz Script
print("Welcome to My Quiz.....")

# input box for user inputs

playing = input("Do you want play (yes/no)? : ")
if playing.lower() != 'yes':
    print("The user is not interested and is quitting the quiz...")
    quit()
else:
    print("Let's Play:)")
score = 0
answer = input("1.What does CPU stands for? : ")
if answer.lower()=="central processing unit":
    print("Correct!!")
    score+=1
else:
    print("Incorrect!!")

answer = input("2.What does RAM stands for? : ")
if answer.lower()=="random access memory":
    print("Correct!!")
    score += 1
else:
    print("Incorrect!!")

answer = input("3.What does PSU stands for? : ")
if answer.lower()=="power supply unit":
    print("Correct!!")
    score += 1
else:
    print("Incorrect!!")

answer = input("5.What does ROM stands for? : ")
if answer.lower()=="read only memory":
    print("Correct!!")
    score += 1
else:
    print("Incorrect!!")

print(f"you got {score} questions correct!")
percentage = (score/4)*100
if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 60:
    grade = "D"
else:
    grade = "F"
print(f"you {(score/4)*100} '%' percentage in this quiz.")
print(f"your grade is {grade}. {'Congratulations!!!!' if grade in['A','B'] else 'Keep Trying.....'}")













