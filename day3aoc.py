def solve():

    final_jolt=0
    
    with open ('input3.txt','r') as file:
        for line in file:
            first_digit, second_digit=0,0
            
            rating = line.strip()

            length=len(rating)

            for i in range(0,length):
                jolt = int(rating[i])
                
                if ((jolt>first_digit) and (i<length-1)):
                    first_digit=jolt
                    second_digit=int(rating[i+1])
                    
                elif jolt>second_digit:
                    second_digit=jolt

            final_jolt += (int(first_digit)*10) + int(second_digit)

    return final_jolt



       
if __name__=="__main__":
    password=solve()   
    print(password)
