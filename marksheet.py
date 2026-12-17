name = input("enter student name:")

sub1 = int(input("enter marks of english:"))
sub2 =int(input("enter marks of maths:"))
sub3 =int(input("enter marks of python:"))

total = sub1 +sub2 + sub3 
percentage = total /3

print("student name:" ,name)
print("english :" ,sub1)
print("maths:" ,sub2)
print("python:", sub3)
print("total marks:",total)
print("percentage:",percentage)

if percentage >=90:
    print("Grade: A")
elif percentage >=75:
    print("Grade: B")
elif percentage >= 50:
    print("Grade: C")
else:
    print("Grade :Fail")
