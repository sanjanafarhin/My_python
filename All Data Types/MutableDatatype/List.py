# INITIALIZATION
food_collection_list = ['Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer']

# LIST PRINT
print("Food menu: ", food_collection_list)

# INDEX TRACKING
print("WHEN INDEX NO: 1 ", food_collection_list[1])
print("WHEN INDEX NO: -1 ", food_collection_list[-1])

# SLICING
print("WHEN INDEX range 2 to 3:  ", food_collection_list[2:4])
print("WHEN INDEX range start to 3:  ", food_collection_list[:4])
print("WHEN INDEX range 2 to end:  ", food_collection_list[2:])
print("WHEN INDEX range start to end:  ", food_collection_list[:])

"""EXPLANATION
LISTNAME[START:END] <- SLICE ACCORDING TO THE FIRST INDEX (INCLUDED) AND THE ENDING INDEX (NOT INCLUDED)

SUPPOSE:
    case 01:

        [2:4]  starting: 2 & ending: 4

        Value:    'Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer'

        Index:            0                1                2              3             4
                                                            ^                            ^
                                                          start                         end (not included)

        IN THE CASE: LIST PRINT: 'Paneer Tikka', 'Bhoti Kabab'
    .....................................................................................................
    case 02:

        [:4]  starting: (empty) & ending: 4
        WHEN NUMBER IS EMPTY, WE CONSIDER THE DEFAULT WHICH IS 0

        Value:    'Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer'

        Index:            0                1                2              3             4
                          ^                                                               ^
                        starting                                                          end (not included)

        IN THE CASE: LIST PRINT: 'Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab'
    .....................................................................................................
    case 03:

        [2:]  starting: 2 & ending: (empty)
        WHEN NUMBER IS EMPTY, WE CONSIDER THE DEFAULT WHICH IS 0

        Value:    'Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer'

        Index:            0                1                2              3             4
                                                            ^
                                                         starting

        IN THE CASE: LIST PRINT: 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer'
    .....................................................................................................
    case 04:

        [:]  starting: (empty) & ending: (empty)
        WHEN NUMBER IS EMPTY, WE CONSIDER THE DEFAULT WHICH IS 0

        Value:    'Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer'

        Index:            0                1                2              3             4
                          ^
                        starting

        IN THE CASE: LIST PRINT: 'Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer'
"""

print("WHEN INDEX range -5 to :  ", food_collection_list[-5:])
print("WHEN INDEX range start to -3:  ", food_collection_list[:-3])
print("WHEN INDEX range -4 to -1:  ", food_collection_list[-4:-1])
print("WHEN INDEX range -4 to -4:  ", food_collection_list[-4:-4])

"""EXPLANATION
LISTNAME[START:END] <- SLICE ACCORDING TO THE FIRST INDEX (INCLUDED) AND THE ENDING INDEX (NOT INCLUDED)

SUPPOSE:
    case 01:

        [-5:]  starting: -5 & ending: (empty)

        Value:    'Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer'

        Index:           -5                -4              -3             -2            -1
                          ^                                                                    ^
                        start                                                           end (not included)

        IN THE CASE: LIST PRINT: 'Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer'
    .....................................................................................................
    case 02:

        [:-3]  starting: (empty) & ending: -3
        WHEN NUMBER IS EMPTY, WE CONSIDER THE DEFAULT WHICH IS 0

        Value:    'Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer'

        Index:           -5                -4              -3             -2            -1
                          ^                                 ^
                        start                         end (not included)

        IN THE CASE: LIST PRINT: 'Butter Chicken', 'Butter Masala'
    .....................................................................................................
    case 03:

        [-4:-1]  starting: -4 & ending: -1

        Value:    'Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer'

        Index:           -5                -4              -3             -2            -1
                                            ^                                            ^
                                        starting                                        ending

        IN THE CASE: LIST PRINT: 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab'
    .....................................................................................................
    case 04:

        [-4:-4]  starting: -4 & ending: -4

        Value:    'Butter Chicken', 'Butter Masala', 'Paneer Tikka', 'Bhoti Kabab', 'Palak Paneer'

        Index:           -5                -4              -3             -2            -1
                                            ^
                                     starting-ending

        IN THE CASE: LIST PRINT: []
"""

food_collection_list[:1] = "Masala Chicken"  # every letter will be treated as an individual element
print(food_collection_list)

food_collection_list = [item for item in food_collection_list if len(item) != 1]

"""EXPLANATION
LIST = [ITEM (WHICH WILL BE ADDED TO THE LIST)
        for ITEM in LIST
        if (CONDITION REQUIRED TO ADD IT TO THE LIST)]
"""

food_collection_list[:1] = ["Masala Chicken"]  # now the whole thing is one item
print(food_collection_list)

food_collection_list[2:2] = ["Masala Dosa", "Samber", "Dhokla", "Alu k Paratha"]  # insert items at index 2
print(food_collection_list)

food_collection_list[2:6] = []  # items from index 2 to 5 are removed
print(food_collection_list)

food_collection_list.append("Butter paneer")  # add an item to the end of the list
print(food_collection_list)

"""LOOP IN LIST"""

print("list print: ")
for food in food_collection_list:
    print(food)

print("list print: ")
for food in food_collection_list:
    print(food, end=", ")  # 'end' replaces the "\n" that print() adds by default

"""WORK WITH INDEXES IN LOOP IN LIST"""

# WAY ONE:
for index, food in enumerate(food_collection_list):
    food_collection_list[index] = food_collection_list[index] + " (Indian food)"

print("\n")

# WAY TWO:
for index in range(len(food_collection_list)):
    print(index + 1, '.', food_collection_list[index])

"""CONDITIONAL STATEMENTS IN LIST"""

# WAY ONE
i = 4
if food_collection_list[i] == 'Butter paneer (Indian food)':
    food_collection_list[i] = food_collection_list[i] + "- CUSTOMER'S MOST FAV"

# WAY TWO
if "Paneer Tikka (Indian food)" in food_collection_list:
    i = food_collection_list.index("Paneer Tikka (Indian food)")  # tracked index
    food_collection_list[i] = food_collection_list[i] + " Most sold "

print("\n")

print("after the ranks: ")
for index in range(len(food_collection_list)):
    print(index + 1, '.', food_collection_list[index])

"""DELETION"""

# WAY ONE (DELETE THE LAST ITEM)
last_deleted = food_collection_list.pop()
print(food_collection_list)
print("last deleted: ", last_deleted)  # pop() also returns the deleted item

# WAY TWO (DELETE ACCORDING TO THE ITEM)
food_collection_list.remove("Bhoti Kabab (Indian food)")
print(food_collection_list)

# WAY THREE (DELETE ITEM ACCORDING TO INDEX)
del food_collection_list[0]
print(food_collection_list)

"""ADD item in list"""

food_collection_list=food_collection_list.append("Butter Chicken and paneer")
print("after adding : ",food_collection_list)