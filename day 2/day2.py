traversal ="roygbv"
inputstring ="yrrvrrrrggrrvogvryryvrgryvyoroyrvrygrrooyggvgrgygooyrrgryoryovryryrrrrrggoryoryryrrvvrrogrryrrvrrrrogvgogrgrggyyyoryrrrvroyoyogvrrrrovgogyyrryorovovyrvovroryroyryryvrrvrrryvoyrgyyyrorgyvrogrvrgrvyvyvryrgyvrrygyryvgvvryyvyyvgrgogoryryrvgrogryrogorgrrrrrgoyvryvrororgvrooryrgyyvvooyyvorvrroovoggyyyvrvvyvyrrgrrgrvrvvyyyryygygrrgvrorryvrryyyrrooovgvggroryorgrrogryrvryoggvorgvyyryyygoorvooryorgryrryvrogyorrryvgvrvvyyryyygvyvoorrgvrgyyryryyrvorovryryvrrvryrryrggryvryorvrvoyogggovyvyrrryrggyyryygvvyoyorgyvrvvyrggygrrvygrggryyoyygvoyyorryrrggovoryorvgyggyyvororgoyrgyrgovoryvrorrryoygryggorvrroygyorrvrvyrgyyryygggyyryovrgryryrgorygrrygyvvogyvrgvyrgrvyyogrggrovrovrrryrvrgyrrrgrgrvryorgyyrvyyyorvogrryvvryyovogvogggogyoyryryvrgryygrrovvyrogoggrovovryvvyrygvgoogggyovyvrryogrrovroyrgyggggyryyryygvyroyrrrggryvgvyyggyvrrovyvvgyrgrvgrogvryyvvryyoryggvyroggygrgvygorvgryrrgrgrorrvoovyyoyvrrvyyoryrogroggoyyorryroyor"
#inputstring = "roygbv"
totaltraversed = 0

checkorder = "rvbgyo"


inputstring = sorted(inputstring, key=lambda x: checkorder.index(x))
print(inputstring)


def rotate_string(text, d):
    # Left rotation: move first d characters to end
    left_first = text[0:d]
    left_second = text[d:]
    left_rotation = left_second + left_first

    return left_rotation



if inputstring[0] == "r":
    traversal = rotate_string(traversal, 1)

for char in inputstring:
    count = 1
    
    for x  in traversal:
        
        if x == char:
            print(traversal, "->", char, "->", count)
            
            traversal = rotate_string(traversal, count)
            totaltraversed += count
            break
            

        else:
            count += 1

print(totaltraversed)     

