setone={1,2,3,4}
setfour=setone
settwo={2,3,8,9,14}
setthree={1,2}

#union
set_union=setone | settwo
print("set after union: ",set_union)

#interjuction
set_interjuction=setone & setthree
print("set after interjuction: ",set_interjuction)

#not in
set_not_in=setone-setthree
print("set after not in: ",set_not_in)

if(setone is set_union):
    set_union.add(10)
else:
    set_union.add(11)
    
print("Set after adding: ",set_union)

    
if(setone is setfour):
    set_union.add(5)
else:
    set_union.add(6)
    
print("Set after adding: ",set_union)

print(dir([setone])) #all methord
