def calculator():
    print("===== Calculator======")
    num1 = float(input("enter Firest number:: "))
    prosess= input("enter prosess(*,/,+,-)")
    num2= float(input("enter second number::"))
#####################################################(part one)################################
    if prosess == "+":
        result = num1 + num2
    elif prosess == "-":
        result = num1 - num2
    elif prosess == "*":
        result = num1 * num2
    elif prosess == "/":
        if num2 == 0:
            print("لا يمكن القسمة على صفر!")
            return
        result = num1 / num2
    else:
        print("عملية غير معروفة")
        return

    print(f"النتيجة = {result}")

calculator()
################################################(part two)#####################################