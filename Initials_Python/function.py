# #INTRODUCTION OF FUNCTION

# structure
# def function_name(parameter):
#     work
    
# customaise main function

# def customaise_main():

# if __name__ == "__main__" :
#     customaise_main()

# def factorial(n):
#     fact=1;
#     for i in range(1,n+1):
#         fact=fact*i
        
#     return fact;

# def main():
#     number=int (input("number: "))
#     Factorial=factorial(number)
#     print("Factorial: ", Factorial)
    
# if __name__ == "__main__":
#      main()
     
def salary_counter(balance,days):
    salary=balance*days
    return salary;

def main():
    name=input("Name of employee: ")
    Days_of_work=int(input("Days of work: "))
    Balance=int(input("Balance of per day: "))
    salary=salary_counter(Balance,Days_of_work)
    print(f"{name} gets {salary} tk in the working period") 

if __name__ == "__main__":
    main()    
             