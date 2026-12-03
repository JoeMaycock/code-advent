
f = open("D:\\Coding\\Code\\advent\\code-advent\\day 3\\map.txt", "r")
lines = [line.rstrip() for line in f.readlines()]
width = len(lines[0])
height = len(lines)

line = ["#...#",
         ".....",
         "..#.#",
         ".....",
         "#.#.#"]
totalsquarecount = 0




def checkbottom(xright, y, difference):
    
    #print(f"checking down {difference} from: {xright}, {y}")
    y += difference # how far down to check for a square

    
    if y > len(lines):
        return False
    
    #print(lines)
    #print(xright, y)
    print("checking for bottom right tree at: ", xright, y)
    if y < len(lines) and (xright ) < len(lines[y]): # check the bottom right

        print( xright, y)
        
        if lines[xright][y] == "#": # finds the bottom right tree
            print("Found bottom right tree at: ", xright, y)
            print("checking : ", xright-difference, y)



            if y < len(lines) and (xright - difference) < len(lines[y]): 
                if lines[xright - difference][y] == "#":# check the bottom left
                    print("Found bottom left tree at: ", xright - difference, y)
                    print("found a square")
                    print("_________________________")
                    return True
            print("_________________________")



          
    
    return False



def checktopright(x, remainingString, linenumber): # linenumber is our y value
    count = 1 # because the first character in the remaining string is the one to the right of the tree, so it is 1 away from the tree
    squarecount = 0
    
    for char in remainingString:
        
        if char == "#":
            topright = (x + count) #finds value of the top right corner of the square
            print ("Found top right tree at: ", topright, linenumber) # prints coordinates of the tree
            difference = count

            if checkbottom(topright, linenumber, difference): # are there two trees below left and right
                squarecount += 1
                

        count += 1


    return squarecount
    
    

for y in range(len(lines)): # y gives line number
    count = 0
    
    for char in lines[y]: # char goes through the line
        remainingString = lines[y][count + 1:] # sets the string to the right of the last character checked
        if char == "#": # if a tree is found
            topleft = (count) # where in the string is the tree 

            # print("Found a tree at: ", topleft, y) # prints coordinates of the tree

            if len(remainingString) > 0 and y < len(lines) - 1: # if there is still a string to the right of the tree and another line below it
                 print("found top left tree at: ", topleft, y)
                 squares = checktopright(topleft, remainingString, y)
                 
                 totalsquarecount += squares
                 
            
        
        #print(remainingString)
       
 
        count += 1 # tracks how far through the line the loop is




print(totalsquarecount)
    
        



