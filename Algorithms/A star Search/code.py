import heapq

graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 6},
    'C': {'A': 4, 'B': 2, 'D': 3},
    'D': {'B': 6, 'C': 3}
}


heuristic = {
    'A': 6,
    'B': 5,
    'C': 3,
    'D': 0
}


def A_star(Start,Goal,graph):
    queue=[] #creating priority queue
    parents={} #tracking parents
    G_Cost={} #tracking path cummiliative cost
    
    #initial the path cost as infinite
    for node in graph:
        G_Cost[node]=float("inf")
    
    heapq.heappush(queue,(heuristic[Start],Start))        
    G_Cost[Start]=0 
    
    while queue:
        
        f,current=heapq.heappop(queue)
        
        #if we finally found the Goal 
        if current==Goal:
            
            path=[current]
            
            while current in parents:
                current=parents[current]
                path.append(current)   
                
            path.reverse()
            return path,G_Cost[Goal]     
        
        #if we don't find the goal and node will expand
        
        for neightbour in graph[current]: #tracking neight node and keep in the queue
            
            weight=graph[current][neightbour]
            
            new=G_Cost[current]+weight 
            
            if new < G_Cost[neightbour]:
                
                f=new+heuristic[neightbour]
                parents[neightbour]=current
                G_Cost[neightbour]=new
                
                heapq.heappush(queue,(f,neightbour))
    return None,float('inf')

Start='A'
Goal='D'

final_path,Final_Cost=A_star(Start,Goal,graph)

print("shortest path: ",final_path)
print("Final Cost : ",Final_Cost)            
        