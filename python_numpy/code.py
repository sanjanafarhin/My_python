import heapq as hq
Graph={
    0:{1:3,2:4},
    1:{3:6,4:10},
    2:{1:5,4:8},
    3:{4:7,5:3},
    4:{5:9},
    5:{}
}

heuristic ={
    0:0.2,
    1:2,
    2:2.4,
    3:6,
    4:6.4,
    5:8.2,
    }

def A_star(start,goal,Graph):
    
    pq=[]
    hq.heappush(pq,(heuristic[start],start))
    G_cost={}
    
    for node in Graph:
        G_cost[node]=float("inf")
        
    G_cost[start]=0;
    parent={}
    
    while pq:
        F,current=hq.heappop(pq)
        
        if current==goal:
            path=[current]
            for current in parent:
                current=parent[current]
                path.append(current)
                
            path.append(start)    
            path.reverse()
            return path,G_cost[goal]
        
        for extended in Graph[current]:
            weight=Graph[current][extended]
            new=G_cost[current]+weight
            
            if new < G_cost[extended]:
                F=new+heuristic[extended]
                parent[extended]=current
                G_cost[extended]=new
                hq.heappush(pq,(F,extended))
                
    return None,float("inf")  

start=0
end=5 
path,cost=A_star(start,end,Graph)
print(path)
print(cost)