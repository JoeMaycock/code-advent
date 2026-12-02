traversal ="roygbv"
inputstring ="obbvb"
totaltraversed = 0



def rotate_string(text, d):
    # Left rotation: move first d characters to end
    left_first = text[0:d]
    left_second = text[d:]
    left_rotation = left_second + left_first

    return left_rotation

for char in inputstring:
    count = 1
    for x in traversal:

        if x == char:
            
            totaltraversed += count
            traversal = rotate_string(traversal, count)
            
            print(count)
            


        else:
            count += 1

print(totaltraversed -1 )     

