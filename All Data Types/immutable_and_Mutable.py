"""
In Python, every variable is a reference to an object, but not the object itself.
When we write:
    num = 10
the computer's RAM finds a free space that holds an integer number.

A variable is not a data type; it's just a reference, and that's it.
It's so easy to determine the data type of a variable in Python.
"""

"""
MUTABLE OBJECT: an object that can have its value modified in place.

i. these are seperated so any change will not effect another value
ii. Can be change

EX:
    dictionary, list, set -> mutable
"""

One_list = [3, 2, 4, 5]
print("List: ", One_list)

# If I want to change any value, I can change it in place
One_list[0] = 9
One_list[1] = 80
print("list: ", One_list)
print(id(One_list), "\n")
print(id(One_list))

"""
IMMUTABLE OBJECT: an object that can't have its value modified in place;
to modify it, we have to create a whole new object.

i.Linked so it will effect other value
ii. Can't be change

EX:
    integer, float, string, tuple -> immutable
"""

name = "Rahi"
#name[0] = 'A'
#print(name)  # causes an error

"""Other fact :
if two variable are indicating the same value , means
                            a=5
                            b=a
at that time both a and b point at only 5

        Names              Memory (RAM)
   +-------+          +----------------+
   |   a   | -------> |  int object    |
   +-------+          |  value: 5      |
   +-------+          |  type: int     |
   |   b   | -------> +----------------+
   +-------+
   
suppose we wanna do a=a+2 at that time a changes the object and find 
another place to store value with a+a+2

   
        Names              Memory (RAM)
   +-------+          +----------------+
   |   a   | ----+    |  int object    |
   +-------+     |    |  value: 5      |
   +-------+     |    |  type: int     |
   |   b   | -------> +----------------+
   +-------+     |
                 |    created new memory to store a=a+2 o we can say 7 
                 |    +----------------+
                 +--->|  int object    |
                      |  value: 7      |  a=5
                      |  type: int     |  a=5+2=7
                      +----------------+
"""
a=1
b=a
print("a: ",a,"b: ",b); #a=1,b=1
a=a+1;
print("a: ",a,"b: ",b); #a=2,b=1