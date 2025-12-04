num1=int(input("Enter a number "))
num2=int(input("Enter a number "))

LCM= 0

for i in range(1,(num1*num2)+1):
        if i % num1 ==0 and i %num2 ==0:
            LCM= i
            break
result_LCM= LCM
print(f"The LCM of {num1} and {num2} is {result_LCM}") 