
f = open("D:\\Coding\\Code\\advent\\code-advent\\day 3\\map.txt", "r")
lines = [line.rstrip() for line in f.readlines()]

lines = ["#...#",
         ".....",
         "..#.#",
         ".....",
         "#.#.#"]
totalsquarecount = 0




def checkbottomright(topleft, linenumber, difference):
    
    if ( linenumber + difference) < len(lines) and (topleft + difference) < len(lines[linenumber]):
        if lines[linenumber][topleft] == "#":
            if lines[linenumber + difference][topleft + difference] == "#":
                return True
    return False



def checktopright(topleft, remainingString, linenumber): 
    count = 1
    squarecount = 0
    
    for char in remainingString:
        
        if char == "#":
            topright = (topleft + count)
            difference = count

            if checkbottomright(topright, linenumber, difference):
                squarecount += 1

        count += 1


    return squarecount
    
    

for x in range(len(lines)): # x gives line number
    count = 0
    
    for char in lines[x]:
        remainingString = lines[x][count + 1:]
        if char == "#":
            topleft = (count)
            if len(remainingString) > 0:
                 squares = checktopright(topleft, remainingString, x)
                 totalsquarecount += squares
            
        
        #print(remainingString)
       
        count += 1
print(totalsquarecount)
    
        



