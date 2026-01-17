
def solve():

    current=50
    count=0

    with open('input.txt','r') as f:
        for line in f:
            
            direction,move=line[0], int(line[1:])

            if direction=='R':
                current=current+move
            elif direction=='L':
                current=current-move

            current=(current%100)

            if current==0:
                count+=1
    return count





    
if __name__=="__main__":
    password=solve()   
    print(password)

    
    