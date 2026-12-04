f=open("D:\\Coding\\Code\\advent\\code-advent\\day 4\\barcode.txt", "r")
barcodes = [line.rstrip() for line in f.readlines()]
f.close()
#rgbrgbrgbr     rgb
#?rv            vr
#o??v???y       ovyvo
#??bg?v??       ovbg
#??b?????       vvb
#???            a

#    o??v???y

# does the letter exist?
# where did it appear

for y in range(len(barcodes)-1):
    letters ={}
    count = 0
    for c in barcodes[y]:
        if c is not "?":
            letters[c] += 1
        count += 1
    
    print(letters)


