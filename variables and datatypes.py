# First Program 

# Adding details about student (Me)
#Variables

name = "Supriya"
age = 22
edu = "Btech"
Gender = "Female"
Sup = "Currently im staying in banglore.\nLooking for job in Data Analyst Role."

print(f"Hi {name}, I'm {age} years old. I have Completed {edu}." #Printing staments and messages 
      f"As a {Gender}, I want to be indepent.{Sup}") #using f string to combine or make a sentence instead of  +


# DATA TYPES

#Integer - [int] - Whole numbers used to store numbers 
#Float - [float] - Decimal Numbers or fractional numbers 
#String - [str] - Used to store charcters in the form of messages and sentences
#Boolean - [bool] - it holds One of two values Either True or False only One value

Name = "SupriyaBojja"
Age = 23
CGPA = 8.96
Qualification = "Bachelor's"
Passed = True

#To  CHECK the DATA TYPE
#Way 1
print(type(Name))
print(type(Age))
print(type(CGPA))
print(type(Qualification))
print(type(Passed))

#Way 2

print(type(Name) == str)
print(type(Age) == int)
print(type(CGPA) == float)
print(type(Qualification) == int)
print(type(Passed) == bool)

#Way 3

print(isinstance(Name, str))
print(isinstance(Age, int))
print(isinstance(CGPA, float))
print(isinstance(Qualification, int))
print(isinstance(Passed, bool))


#To CHANGE the DATA TYPE

#Name = int("SupriyaBojja")      #Cann't Change Stright text STRING into INT
nAME = int("20") #Here number in string format so can change into INT
print(type(nAME))
Age = float(23)
print(type(Age))
CGPA = int(8.96)
print(type(CGPA))
Qualification = bool("Bachelor's")
print(type(Qualification))
Passed = str(True)
print(type(Passed ))


#Adding 2 number 

num_1 = 12
num_2 = 13

sum = num_1 + num_2
print(sum)

#User input 

num_3 = int(input("Enter the value of num3: ")) # need define data type or else it will take as String
num_4 = int(input("Enter the value of num4: "))
summ = num_3 + num_4
print("Result: ", summ)

#Subtracting 2 number 

a = 12
b = 13

sub = a + b
print(sub)

#User input 

c = int(input("Enter the value of c: ")) # need define data type or else it will take as String
d = int(input("Enter the value of d: "))
subb = c - d
print("Result: ", subb)