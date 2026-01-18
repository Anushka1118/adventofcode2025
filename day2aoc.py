def solve():
    
    answer=0
    with open ('input2.txt','r') as file:
        for data in file:
            
            range_list=data.split(',')

            for val in range_list:
                item_id_list=val.split('-')

                id1=int(item_id_list[0])
                id2=int(item_id_list[1])

                for value in range(id1,id2+1):
                    id=str(value)
                    length= len(id)
                    
                    if length%2==0:
                        if id[0:length//2]==id[length//2:]:
                            answer+=int(id)
                            

    return answer





if __name__=="__main__":
    invalid_id_sum=solve()   
    print(invalid_id_sum)