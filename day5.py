
'''
> time complexity->O(R log R + I log R)
> space complexity-> O(R + I)   (r->number of id range , i->number of imgredient id)
> firstly seperate range id and ingredient id 
>then sort and merge range ids.
>then apply binary search to search for ingredient id in id range.

'''

def solve():
    answer=0
    blank=False
    id_range=[]
    ing_id=[]

    with open('input5.txt','r') as file:
        for line in file:
            val=line.strip()

            if val=="":  
                blank=True
                continue

            if blank==False: #befor empty string appear , all are range
                id_range.append(val.split('-'))
            
            else:        #once empty string appear, rest are ingreadient id to be check
                ing_id.append(val)

    id_range_int = [[int(start), int(end)] for start, end in id_range]  #coverting range from string to int

    '''id_range_int.sort(key=lambda x: x[0])'''

    id_range_int=sorted(id_range_int)

    
    merged_id_range=[id_range_int[0]]
    for r in range(1,len(id_range_int)):  #merged the overlapping range
        
        current = id_range_int[r]
        last = merged_id_range[-1]
    
        if current[0] <= last[1]:  
            last[1] = max(last[1], current[1])  
        else:
            merged_id_range.append(current)  

    for value in ing_id:
        id=int(value)
        answer+=b_search(merged_id_range,id)

    return answer



def b_search(merged_list,id): #binary search to search for id in range
    
    low = 0
    high = len(merged_list) - 1
    while low<=high:

        mid = (low + high) // 2
        start, end = merged_list[mid]

        if start<= id <= end:
            return 1
        elif id<start:
            high=mid-1
        else:
            low=mid+1
        
    return 0
    

if __name__=="__main__":
    answer=solve()   
    print(answer)