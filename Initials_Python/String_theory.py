"""1.Initialization
  string to list """
fruit="Jackfruit"
print(fruit)

"""2.Get the first letter"""
fruit="Grape Apple"
first_char=fruit[0];
print(first_char)

"""3.Slice value"""
fruit="Grape Apple"
slice_fruit=fruit[0:6]
print(slice_fruit)

"""
We know a string can considered as list too ,
so as that we can do slice in string as well

suppose there is a string name="Butterfly"

B  u  t  t  e  r  f  l  y
0  1  2  3  4  5  6  7  8

now when when we write slice_name=name[0:6] it mean variable=listname[start: end]
here start -> included
     end -> not included

so when we print slice_name we get "Butter" because

               B  u  t  t  e  r  f  l  y
               0  1  2  3  4  5  6  7  8
               ^                 ^
           start               end
                               (not included)

now when when we write slice_name=name[6:]
we will get from 6 to rest of all "fly" so as for the negative as well

now when when we write slice_name=name[:]
we will get all the values

now when when we write slice_name=name[:6]
we will get from  to 6 all "Butter"
                              

"""

fruit="Grape Apple"
slice_fruit=fruit[-5:]
print(slice_fruit)

"""
We know a string can considered as list too ,
so as that we can do slice in string as well

suppose there is a string name="Butterfly"

B   u   t   t   e   r   f   l   y
-9  -8  -7  -6  -5  -4  -3  -2  -1

now when when we write slice_name=name[-9:-3] it mean variable=listname[start: end]
here start -> included
     end -> not included

so when we print slice_name we get "Butter" because

              B   u   t   t   e   r   f   l   y
             -9  -8  -7  -6  -5  -4  -3  -2  -1
              ^                       ^
           start                     end
                                   (not included)

"""

"""
Format output
suppose i want 3 flower bouquet of white roses

"""
order="i want {} flower bouquet of {} {}" # {} is known as place holders

number_of_flower=input("Enter the number of flower: ")
color_of_flower=input("Enter the color of flower: ")
name_of_flower=input("Enter the name of flower: ")

print("output: ",order.format(number_of_flower,color_of_flower,name_of_flower))

"""List to string 

   USING : "".join(list name)
   
"""

fruitname=['B','A','N','A','N','A']
print("Output after list to string : ","".join(fruitname));

fruitnameList=['Banana','Avacado','Naspati','Mango','Lichi','Apple']
print("Output after list to string : ",", ".join(fruitnameList));

"""string length & split string """

#len of string
number_fruit=len('Pineapple');
print("len of pineapple: ",number_fruit)

#string splitting 

""" For variable in list name: """
print("after splitting: ")
for letter in fruit:
     print(letter)
     
# if i want to " " while printing we can use / / for that     
     
     
     


