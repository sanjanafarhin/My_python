import heapq

Graph={
    'A':{'B':10,'C':12,'D':5},
    'B':{'A':10,'E':11},
    'C':{'A':12,'D':6,'E':11,'F':8},
    'D':{'A':5,'C':6,'F':14},
    'E':{'B':11,'C':11},
    'F':{'C':8,'D':14}
}

heuristic={'A':10,'B':15,'C':5,'D':5,'E':10,'F':0}

def A_star(Start,goal,Graph):
    parent={}
    pq=[]
    heapq.heappush(pq,(heuristic[Start],Start))
    Goal_cost={}
    
    for node in Graph:
        Goal_cost[node]=float("inf")
    Goal_cost[Start]=0
    
    while pq:
        F,current_node=heapq.heappop(pq)
        
        #when we found the goalwe will trace the path
        if current_node==goal:
            Final_path=[]
            
            #using while as we don't know where the path
            while current_node in parent:
                Final_path.append(current_node)
                current_node=parent[current_node]
             
            #start as the path is started with 
            Final_path.append(Start)    
            Final_path.reverse()
            return Final_path,Goal_cost[goal]
        
        #if current node is not goal , it will check another neightbouring node one by one
        for expanded_node in Graph[current_node]:
            
            weight=Graph[current_node][expanded_node]
            
            new=Goal_cost[current_node]+weight 
            
            if new < Goal_cost[expanded_node]:
                Goal_cost[expanded_node]=new
                parent[expanded_node]=current_node 
                F=new+heuristic[expanded_node]
                
                heapq.heappush(pq,(F,expanded_node))
    return None,float("inf")

Start='A' 
Goal='F'

Path,Cost=A_star(Start,Goal,Graph)

print("Path :",Path);
print("Cost : ",Cost);            