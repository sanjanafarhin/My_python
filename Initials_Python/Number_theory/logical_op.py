"""
Logical operator
or ,and,not

"""
#or 
log= 2>=1 or 3>=2
print("log= 2>=1 or 3>=2: ",log)
log= 3>=2 or 2==9
print("log= 3>=2 or 2==9: ",log)
log= 2>=0 or 5==5
print("log= 2>=0 or 5==5: ",log)

#and
log= 2>=1 and 3>=2
print("log= 2>=1 and 3>=2: ",log)
log= 3>=2 and 2==9
print("log= 3>=2 and 2==9: ",log)
log= 2>=0 and 5==5
print("log= 2>=0 and 5==5: ",log)

#not
log= not (2>=1)
print("log= not (2>=1): ",log)
