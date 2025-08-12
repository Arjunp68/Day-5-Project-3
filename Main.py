print("Enter marks obtained in 4 objects")
math = int(input("maths :"))
english = int(input("english :"))
science = int(input("science :"))
spanish = int(input("spanish :"))

sum = math+english+science+spanish
print("The sum of math,english,science,spanish is:", sum)

perc= (sum/400)*100

print(end ="Percentage Mark =")
print(perc)