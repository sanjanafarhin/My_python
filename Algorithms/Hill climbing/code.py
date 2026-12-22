

values = [10, 20, 30, 25, 22, 35, 40, 38]

def function(x):
    return values[x];

def get_neightbour(x):
    neightbour=[]
    
    if x>0:
        neightbour.append(x-1)
    
    if x<7:
        neightbour.append(x+1)
        
    return neightbour;

def Hill(initial):
    
    current=initial
    iteration=1
    
    while True:
        neightbour=get_neightbour(current)
        best=max(neightbour,key=function)
        
        print("Iteration: ",iteration)
        print("Current: ",current,"value: ",function(current))
        print("Best: ",best,"Value: ",function(best)) 
        
        if function(best)>function(current):
            current=best;
            print("Continue")       
        else:
            print("STOP!")
            break;
        
        
        iteration+=1
    return current;


result=Hill(0)
print ("Optimal Node: ",result)
print("Maximum value: ",function(result))      

