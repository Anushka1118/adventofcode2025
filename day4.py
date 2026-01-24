'''
time complexity -> O(rxc)
space complexity -> O(rxc)

>grid is list of all the row.
>check_dir() check number of @ in all 8 directions
>dir is list of tuples, which has relative position to the current position in grid



'''





def solve():

    answer=0
    with open ('input4.txt','r') as file:
        grid=file.readlines()

        row_num=len(grid)

        for i in range(0,row_num):
            grid[i]=grid[i].strip()

        for row in range(0,row_num):
            col_num=len(grid[row])

            for col in range (0, col_num):
                if(grid[row][col]=='@'):

                    roll_count=check_dir(grid,row,col) #to avoid dynamically checking in each direction
                    
                    '''if(row-1>-1 and col-1>-1):  #dynamic way

                        if(grid[row-1][col-1]=='@'):
                            roll_count+=1

                    if(row-1>-1 ):
                        if(grid[row-1][col]=='@'):
                            roll_count+=1

                    if(row-1>-1 and col+1<col_num):
                        if(grid[row-1][col+1]=='@'):
                            roll_count+=1

                    if(col-1>-1):
                        if(grid[row][col-1]=='@'):
                            roll_count+=1

                    if(col+1<col_num):
                        if(grid[row][col+1]=='@'):
                            roll_count+=1

                    if(row+1<row_num and col-1>-1):
                        if(grid[row+1][col-1]=='@'):
                            roll_count+=1

                    if(row+1<row_num ):
                        if(grid[row+1][col]=='@'):
                            roll_count+=1

                    if(row+1<row_num and col+1<col_num):
                        if(grid[row+1][col+1]=='@'):
                            roll_count+=1'''
                
                    if(roll_count<4 ):
                        answer+=1

    return answer


def check_dir(grid,r,c,):
    roll_count=0

    dir = [
        (-1, -1), (-1, 0), (-1, 1), 
        (0, -1),          (0, 1),
        (1, -1), (1, 0), (1, 1), 
    ]
    for dx,dy in dir:
                ri = r + dx
                ci = c + dy

    if (0 <= ri < r) and (0 <= ci < c) and (grid[ri][ci]=='@'):
                    roll_count += 1
                    
    return roll_count





if __name__=="__main__":
    invalid_id_sum=solve()   
    print(invalid_id_sum)