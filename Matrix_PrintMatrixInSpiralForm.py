from Matrix_WiseMatrixInitializer import init_matrix, print_matrix

matrix = init_matrix(xmax=6, ymax=6)
print_matrix(matrix=matrix)

def print_in_spiral_matrix(matrix) -> None:
    y_boundary = len(matrix)
    x_boundary = len(matrix[0])
    
    column: int = 0
    row: int = 0

    i: int = 0

    out_text = ""
    while(column < x_boundary and row < y_boundary):
        for i in range(column, x_boundary):
            out_text += " " + str(matrix[row][i])
        row += 1
        out_text += " -> "

        for i in range(row, y_boundary):
            out_text += " " + str(matrix[i][x_boundary - 1])
        x_boundary -= 1   
        out_text += " -> "
  
        if column < x_boundary:
            for i in reversed(range(column, x_boundary)):
                out_text += " " + str(matrix[y_boundary - 1][i])
            y_boundary -= 1
            out_text += " -> "

        if row < y_boundary:
            for i in reversed(range(row, y_boundary)):
                out_text += " " + str(matrix[i][column])
            column += 1
            out_text += " -> "

    print (out_text)
    print("end")

print_in_spiral_matrix(matrix=matrix)




