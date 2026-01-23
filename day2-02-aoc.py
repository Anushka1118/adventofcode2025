'''
> l1 and l2 are length of the range1 and range2.
> low and high are range1 and range2 in int form .
> invalid ids are those reapeated exactly twice so its length must be even,
     so we generate numbers with only even number of digits.
>num are the all the numbers of reuired length.
>then we reapeat it twice and check if it lie between the given range.
>if it does lie then  we add it to the final answer and return it lastly.
'''





def solve():
    
    answer=0
    with open ('input2.txt','r') as file:
        for data in file:
            
            range_list=data.split(',')

            for value in range_list:
                id_list=value.split('-')

                l1= len(id_list[0])
                l2=len(id_list[1])
                low=int(id_list[0])
                high=int(id_list[1])

                for l in {l1,l2}:
                    if l % 2 == 0:
                        val=l//2
                        

                        for num in range(10**(val-1),10**(val)):
                            number=str(num)*2
                            num_val=int(number)

                            if len(number) > l:
                                break
                            
                            if(num_val>high):
                                break
                            
                            if(num_val>=low and num_val<=high):
                                answer+=num_val
                      

    return answer


if __name__=="__main__":
    invalid_id_sum=solve()   
    print(invalid_id_sum)