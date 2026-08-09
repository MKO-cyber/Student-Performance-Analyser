again = "yes"
while again == "yes":
    name=input("What is your  Name?")
    maths=int(input("What is your score in Mathematics?"))
    eng=int(input("What is your score in English?"))
    econs=int(input("What is your score in Economics?"))
    def greet(name):
        print("Hello,",name,"and welcome to the Student Performance Analyser.")
    greet(name)
    def calculate_average(maths,eng,econs):
        return(maths+eng+econs)/3
    average = calculate_average(maths,eng,econs)
    def get_grade(average):
        if average >= 70:
            grade = "A"
        elif average >= 60:
            grade = "B"
        elif average >= 50:
            grade = "C"
        elif average >= 40:
            grade = "D"
        elif average >= 30:
            grade = "E"
        else:
            grade = "F"
        return(grade)
    grade = get_grade(average)
    def remark(grade):
        if grade == "A":
            remark = "Excellent"
        elif grade == "B":
            remark = "Very Good"
        elif grade == "C":
            remark = "Good"
        elif grade == "D":
            remark = "Fair"
        elif grade == "E":
            remark = "Pass"
        else:
            remark = "Fail"
        return (remark)    
    student_remark =  remark(grade)        
    def print_student_result(name,maths,eng,econs,average,grade,student_remark):
        print("==========STUDENT RESULT==========")
        print("Name:",name)
        print("Maths Score:",maths)
        print("English Score:",eng)
        print("Economics Score:",econs)
        print("Average Score:",average)
        print("Grade:",grade)
        print("Remark:",student_remark)
    print_student_result(name,maths,eng,econs,average,grade,student_remark)
    print("Thank you for using our Platform,",name)
    print("===================================================================")
    again=input("Would you like to check for another student?(Yes/No):")
print()    
print("Thank You very much!")
