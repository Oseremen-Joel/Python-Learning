EMPTY = 0
container = {}
order = []



def Array(rows,cols):
    return [[EMPTY for col in range(cols)] for row in range(rows)]

class Matrix:
    def __init__(self,rows,cols,array):
        self.rows = rows
        self.cols = cols
        self.array = array 

    

    def Multiply(self,Matrix):
        if self.cols != Matrix.rows:
            return False
            
        Grid = Array(self.rows,Matrix.cols)
        
       
        for rows in range(self.rows):
            for cols in range(Matrix.cols):
                Grid[rows][cols] = sum(self.array[rows][i] * Matrix.array[i][cols] for i in range(self.cols))

        return Grid
    
    
def format(array):
    for row in array:
        print(" ".join(map(str, row)))

amount = 2

for i in range(0,amount):
    name = input("Enter name of matrix: ")
    matrix = input("Enter dimensions of matrix: ")
    row,col = matrix.split("x") 
    row,col = int(row),int(col)
    array = Array(row,col)
    container[name] = Matrix(row,col,array)


for index,value in container.items():
    print(f"Enter elements for {index}: ")
    for rows in range(0,value.rows):
        for cols in range(0,value.cols):
            number = int(input())
            value.array[rows][cols] = number
    format(value.array)

for i in range(0,amount):
    name = str(input(f"What element should be number {i+1}? "))
    order.append(name)

if amount == 2:
    answer = container[order[0]].Multiply(container[order[1]])
    if answer:
        format(answer)
    else:
        print("Cant multiply")
    
    