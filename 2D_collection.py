#students=["tabib" , "muttakir", "shahir"]
#sections=["red", "blue", "black"]
#levels=  ["classone" , "classtwo" , "classthree"]

#school=[["tabib" , "muttakir", "shahir"], 
        #["red", "blue", "black"], 
        #["classone" , "classtwo" , "classthree"]]

#school=(("tabib" , "muttakir", "shahir"), 
        #("red", "blue", "black"), 
        #("classone" , "classtwo" , "classthree"))


#school=({"tabib" , "muttakir", "shahir"}, 
        #{"red", "blue", "black"}, 
        #{"classone" , "classtwo" , "classthree"})



#for achivment in school:
    #for school in achivment:
        #print(school, end=" ")




#for achivment in range(len(school)):
    #print(achivment)



num_pad=((1,2,3),
         (4,5,6),
         (7,8,9),
         ("*",0,"#" ))
for row in num_pad:
    for num_pad in row:
        print(num_pad, end=" ")
    print()  