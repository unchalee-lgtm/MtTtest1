weight = float(input("กรุณาใส่น้ำหนัก (kg): "))
height = float(input("กรุณาใส่ส่วนสูง (m): "))

bmi = weight / (height ** 2)

print("BMI = %.2f" % bmi)

if bmi < 18.5:
    print("คุณผอม")
elif bmi < 23:
   weight = float(input("กรุณาใส่น้ำหนัก (kg): "))
height = float(input("กรุณาใส่ส่วนสูง (m): "))

bmi = weight / (height ** 2)

print("BMI = %.2f" % bmi)

if bmi < 18.5:
    print("คุณผอม")
elif bmi < 23:
    print("คุณน้ำหนักปกติ")
elif bmi < 25:
    print("คุณน้ำหนักเกิน")
elif bmi < 30:
    print("คุณอ้วน")
else:
    print("คุณอ้วนมาก")