from Matrix_WiseMatrixInitializer import init_matrix, print_matrix


def find_position_in_matrix(matrix, searchValue: int) -> str:
    i = len(matrix[0]) - 1
    j = 0

    while (i >= 0 and j < len(matrix)):
        if matrix[j][i] == searchValue:
             return "x:" + str(i) + ", y=" + str(j)

        if (matrix[j][i] > searchValue):
             i -= 1
        else:
             j += 1
    return "not found"


matrix = init_matrix(10, 10)
print_matrix(matrix)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=0)
print(" 0 Position : ", foundPos)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=23)
print("23 Position : ", foundPos)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=32)
print("32 Position : ", foundPos)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=44)
print("44 Position : ", foundPos)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=2)
print("2 Position : ", foundPos)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=42)
print("42 Position : ", foundPos)
