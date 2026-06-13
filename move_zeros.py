def move_zeros(a):
    
    c = 0
    for x in a:           
        if x != 0:
            a[c] = x
            c += 1
    while c < len(a):  
        a[c] = 0
        c += 1
    return a


if __name__ == "__main__":
    print(move_zeros([0, 1, 2, 0, 4, -5]))   
   