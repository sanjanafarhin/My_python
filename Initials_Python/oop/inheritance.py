# class parents:
#     def __init__(self,a,b,c):
#         self.a=a;
#         self.b=b;
#         self.c=c;
# class child(parents):
#     def __init__(self,a,b,c,d,e):
#         super().__init__(a,b,c)
#         self.d=d;
#         self.e=e;

class grandparents:
    def __init__(self,a,b):
        self.a=90;
        self.b=b;
          
        
        
class parents(grandparents): 
    def __init__(self,a,b,c):
        super().__init__(a,b)
        self.c=8;        
        
class child(parents):
    
    def __init__(self,a,b,c,d):
        super().__init__(a,b,c)
        self.d=6  
        
class grandchild(child):
    def __init__(self, d,e,f):
        super().__init__(0,0,0,d) 
        self.e=e;
        self.f=f;                
        

value=grandchild(3,4,5,)       
print("empty variable value (d)=",value.d);
value=child(10,12,11,23)       
print("empty variable value (a)=",value.a);
print("empty variable value (b)=",value.b);
print("empty variable value (c)=",value.c);
print("empty variable value (d)=",value.d);
        