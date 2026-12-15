#Student marks analyzer 
import numpy as np

marks = []
Math = int(input("Enter your math marks>> "))
marks.append(Math)
Chem = int(input("Enter your chemistry marks.>> "))
marks.append(Chem)
Phy = int(input("Enter physics marks>>"))  
marks.append(Phy)
Eng = int(input("Enter your English marks>>"))
marks.append(Eng)
Cs = int(input("Enter your C.Sciennce marks>>"))
marks.append(Cs)

list_array = np.array(marks)

print("Your Report is Ready>>>")
a = int(input("Enter 1 to see report or 0 to exit: "))
if(a==1):
    print("\n Student Marks Report")
    print("-----------------------")
    print("Minimum score is :",list_array.min())
    print("Maximum score is :", list_array.max())
    print("Average marks :", list_array.mean())
    print("Standard Deviation: ", list_array.std())
    print('Variance :', round(list_array.var(), 2))
elif(a==0):
   print("It's Okay.... See u later")    
else:
    print("Invalid input. Please enter 0 or 1.")



    










