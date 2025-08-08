math_marks = float(input("Enter your math marks: "))
english_marks = float(input("Enter your english marks: "))
biology_marks = float(input("Enter your biology marks: "))
chemistry_marks = float(input("Enter your chemistry marks: "))
physics_marks = float(input("Enter your physics marks: "))

def get_average(math_marks, english_marks, biology_marks, chemistry_marks):
    result = (math_marks + english_marks + biology_marks + chemistry_marks + physics_marks) / 5
    if result >= 80 and result <= 100:
        print(result,"A")
    elif result >= 70 and result < 80:
        print(result,"B")
    elif result >= 60 and result < 70:
        print(result,"C")
    elif result >= 50 and result < 60:
        print(result,"D")
    elif result < 50:
        print(result,"Fail")
    else:
        print(result,"Invalid grade")
get_average(math_marks, english_marks, biology_marks, chemistry_marks)

