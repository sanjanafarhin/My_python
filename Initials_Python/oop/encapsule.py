"""
class private_class:
    def __init__(self,variable_1):
        self.__variable_1=variable_1
        
    def set_variable(self,var):
        self.__variable_1=var    
        
    def get_variable(self):
        return  self.__variable_1  
        
        //call methord like : self.method()
        //access to instance : self.instance_variable_name
        
        """
        
class election :
    def __init__(self,name,age):    
        self.name=name;
        self.__age=age;    
        
    def get_age(self):
        return self.__age;    
    
    def set_age(self,ages):
        self.__age=ages
        
    def can_vote(self,):
        vote_age=self.get_age();
        if(vote_age > 18):
            print(f"Participant {self.name} can vote")    
        else:
            print(f"the Participant {self.name} cannot vote because he/she is under aged")   
            
voter_info=election("Sanjana Farhin Astha",12);
voter_info.can_vote();   

voter_info=election("Abu huraira",24);
voter_info.can_vote();           