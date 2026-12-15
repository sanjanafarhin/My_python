def mylove() :
    return "Astha", "I love you"
    
# value = 100
# message = mylove()
# print(message[0] + message[1])

class Car:
    
    def __init__(self, brand, model) :
        self.brand = brand
        self.model = model
    
    def printmycar(self) :
        return f"{self.brand} {self.model}"

myCar = Car("Toyota", "Esquire")
# print(myCar.printmycar()[0] + myCar.printmycar()[1])

#inheritence:

class Toyota(Car) :
    
    def __init__(self, brand, model, price) :
        super().__init__(brand, model)
        self.price = price
        
myToyota = Toyota("Toyota", "Land Cruiser", 10000000)
infoCar = myToyota.printmycar()
# print(f"{infoCar[0]} {infoCar[1]} {myToyota.price}")

#encapsulation:

class Byd(Car) :
    
    def __init__(self, brand, model, batteryCapacity) :
        super().__init__(brand, model)
        self.__batteryCapacity = batteryCapacity
    
    def getcap(self) :
        return self.__batteryCapacity
    
    def setcap(self, newCap) :
        self.__batteryCapacity = newCap
        
# def astha() :
#     myBYD = Byd("BYD", "Seal 5", 12.4)
#     print(myBYD.printmycar())
#     myBYD.setcap(14.78)
#     print(myBYD.getcap())
    
# if __name__ == "__main__":
#     astha()
    
#polymorphism:

class A:
    
    def print(self) :
        return "a"
    
class B(A) :
    
    def print(self) :
        return "b"
    
class C(B) :
    
    def print(self) :
        return "c", super().print()
    
class D() :
    
    def print(self) :
        return "d"
  
c = C()
res = c.print()
print(res[0], res[1])  
# a= A()
# b= B()
# c= C()
d= D()

# list = [a,b,c,d]
# for i in range(len(list)) :
#     print(list[i].print())

print(isinstance(d, A))