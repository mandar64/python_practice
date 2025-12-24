def sum_of_num(num1,num2):
   num1=int(input("Enter the number1 for sum "))
   num2=int(input("Enter the number2 for sum "))
   sum=num1+num2
   print(sum)
env=str(input("Enter the environment  :"))
print("User environment is :", env)
if env=="prod":
   sum_of_num()
def take_backup():
   print("taking backup inititated")
day=str(input("enter the day "))
if day== "monday":
    take_backup()
else:
   print("take a chill pill")