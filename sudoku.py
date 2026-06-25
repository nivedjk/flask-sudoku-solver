import random

def checkBox(matrix,rowstart,columnstart,num):
    for i in range(3):
        for j in range(3):
            if(matrix[rowstart+i][columnstart+j]==num):
                return False
    return True

def checkrow(matrix,row,num):
    return num not in matrix[row]

def checkcolumn(matrix,column,num):
    for i in range(9):
        if(matrix[i][column]==num):
                return False
    return True

def issafe(matrix,row,column,num):
     return ((checkrow(matrix,row,num)) and (checkcolumn(matrix,column,num)) and checkBox(matrix,row-row%3,column-column%3,num))

def filldiagonal(matrix):
    for maini in range(0,9,3):
        for i in range(3):
            for j in range(3):
                while True:
                    num=random.randint(1,9)
                    if (issafe(matrix,maini+i,maini+j,num)):
                        break
                matrix[maini+i][maini+j]=num

def fillremaining(matrix,row,column):
    if(row==8 and column==9):
        return True
    if(column==9):
        row+=1
        column=0
    if(matrix[row][column]!=0):
        return fillremaining(matrix,row,column+1)
    for num in range(1,10):
        if issafe(matrix, row, column, num):
            matrix[row][column] = num
            if fillremaining(matrix, row, column + 1):
                return True
            matrix[row][column] = 0 
    return False

def removedigits(matrix,count):
    while count>0:
        row=random.randint(0,8)
        column=random.randint(0,8)
        if matrix[row][column]!=0:
            matrix[row][column]=0
            count-=1

def create_puzzle(diff="easy"):
    matrix=[[0]*9 for i in range(9)]
    random.seed()
    filldiagonal(matrix)
    fillremaining(matrix,0,0)
    if diff=="hard":
        removedigits(matrix,65)
    elif diff=="medium":
        removedigits(matrix,55)
    else:
        removedigits(matrix,40)
    return matrix
