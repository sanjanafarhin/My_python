import random 

flower=['Dahlia','Rose','Lily','Marygold']
print("Randomly choose one flower: ",random.choice(flower)) #randomly pick a flower

print("Random any number: ",random.random()) #random any number
print("Random any int: ",random.randint(1,1000)) #random integer number
print("Random float number from 1 to 10: ",random.uniform(1,100)) #random float number in range 1 to 100
print("Random sample from list of flower: ",random.sample(flower,3) ) # randomly pick 3 flower from list 

random.shuffle(flower)
print("Randomly shuffle list : ",flower) #randomly shuffle the list


