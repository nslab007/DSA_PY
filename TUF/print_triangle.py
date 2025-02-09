def nForest(n:int) ->None:
    # Write your solution here.
    for i in range(0, n):
        s = ""
        for j in range(0, i + 1):
            s += "* "
        print(s)
    pass

# nForest(10)



def nTriangle(n:int) ->None:
    for i in range(0, n):
        s = ""
        for j in range(0, i + 1):
            s += str(j + 1) + " "
        print(s)
    pass



# nTriangle(10)



def triangle(n:int) ->None:
    for i in range(0, n):
        s = ""
        for j in range(0, i + 1):
            s += str(i + 1) + " "
        print(s)

    pass


# triangle(10)



def seeding(n: int) -> None:
    for i in range(0, n):
        s = ""
        for j in range(0, n - i):
            s += " "
        print(s)
    pass


# seeding(10)




def nNumberTriangle(n: int) -> None:
    for i in range(0, n):
        s = ""
        for j in range(0, n - i):
            s += str(j + 1) + " "
        print(s)
    pass


#nNumberTriangle(10)


def nStarTriangle(n: int) -> None:
    for i in range(0, n):
        s = ""
        for j in range(0, n - i - 1):
            s += "-"
        for j in range(0, 1 + i * 2):
            s += "*"
        for j in range(0, n - i - 1):
            s += "-"
        print(s)


#nStarTriangle(5)



def nStarTriangle_reverse(n: int) -> None:
    k = n * 2 - 1
    for i in range(0, n):
        s = ""
        for j in range(0, i):
            s += " "
        for j in range(0, k - i * 2):
            s += "*"
        for j in range(0, i):
            s += " "
        print(s)


#nStarTriangle_reverse(3)



def nStarDiamond(n: int) -> None:
    for i in range(0, n):
        s = ""
        for j in range(0, n - i - 1):
            s += "-"
        for j in range(0, 1 + i * 2):
            s += "*"
        for j in range(0, n - i - 1):
            s += "-"
        print(s)

    k = n * 2 - 1
    for i in range(0, n):
        s = ""
        for j in range(0, i):
            s += "-"
        for j in range(0, k - i * 2):
            s += "*"
        for j in range(0, i):
            s += "-"
        print(s)


#nStarDiamond(3)




def nStarTriangle_vertical(n: int) -> None:
    for i in range(0, n):
        s = "_"
        for j in range(0, i+1):
            s += "*"
        print(s)
    for i in range(1, n):
        s = "-"
        for j in range(0, n - i):
            s += "*"
        print(s)



#nStarTriangle_vertical(3)


def nBinaryTriangle(n: int) -> None:
    initial_state = 1
    for i in range(0, n):
        s = ""
        state = initial_state
        for j in range (0, i + 1):
            s += str(state) + " "
            state = 1 - state
        print(s)
        initial_state = 1 - initial_state
    pass



#nBinaryTriangle(3)


def numberCrown(n: int) -> None:
    for i in range(0, n):
        s = ""
        for j in range(0, i + 1):
            s += str(j + 1) + " "
        for j in range(0, (n * 2) - (i + 1) * 2):
            s += "-+"
        for j in range(i + 1, 0, -1): # reverse loop
            s += str(j) + " "

        print(s)
    pass


# numberCrown(3)




def nNumberTriangle(n: int) -> None:
    val = 1
    for i in range(0, n):
        s = ""
        for _ in range(0, i + 1):
            s += str(val) + " "
            val += 1
        print(s)
    pass


#nNumberTriangle(5)



def nLetterTriangle(n: int) -> None:
    ascii_A = ord('A')

    for i in range(0, n):
        s = ""
        for j in range(0, i + 1):
            s += chr(ascii_A + j) + " "
        print(s)

    pass



#nLetterTriangle(5)


def alphaRamp(n: int) -> None:
    ascii_start = ord('A')
    for i in range(0, n):
        s = ""
        curr = chr(ascii_start) + " "
        for _ in range(0, i + 1):
            s += curr
        print(s)
        ascii_start += 1

    pass


#alphaRamp(5)



def alphaHill(n: int):
    ascii_A = ord('A')
    n_minus_1 = n - 1
    for i in range(0, n):
        s = ""
        for _ in range(0, n_minus_1 - i):
            s += "-+"
        for j in range(0, i + 1):
            s += chr(ascii_A + j) + "+"
        for j in range(i - 1, -1, -1):
            s += chr(ascii_A + j) + "+"

        print(s)



#alphaHill(3)



def alphaTriangle(n: int):
    ascii_A = ord('A')
    n_minus_1 = n - 1
    for i in range(n_minus_1, -1, -1):
        s = ""
        for j in range(n_minus_1, i - 1, -1):
            s += chr(ascii_A + j) + " "
        print(s)
    pass




#alphaTriangle(3)



"""
n = 3
* * * * * *
* *     * *
*         *
*         *
* *     * *
* * * * * *

"""


def symmetry(n: int):
    for i in range(0, n):
        s = ""
        for _ in range(0, n - i):
            s += "* "
        for _ in range(0, i * 2):
            s += "- "
        for _ in range(0, n - i):
            s += "* "
        print(s)


    for  i in range (0, n):
        s = ""
        for _ in range(0, i + 1):
            s += "* "
        for _ in range(0, 2 * (n - (i + 1))):
            s += "- "
        for _ in range(0, i + 1):
            s += "* "
        print(s)

    pass


#symmetry(3)






"""
*         *
* *     * *
* * * * * *
* *     * *
*         *
"""

def symmetry_central(n: int):
    for i in range(0, n):
        s = ""
        for _ in range(0, i + 1):
            s += "* "
        for _ in range(0, 2 * (n - (i + 1))):
            s += "- "
        for _ in range(0, i + 1):
            s += "* "
        print(s)

    for i in range (1, n):
        s = ""
        for _ in range(0, n - i):
            s += "* "
        for _ in range(0, i * 2):
            s += "- "
        for _ in range(0, n - i):
            s += "* "

        print(s)


    pass




#symmetry_central(3)





"""
n = 5
*****
*   *
*   *
*   *
*****


n =8
********
*      *
*      *
*      *
*      *
*      *
*      *
********
"""
def getStarPattern(n: int) -> None:
    s = ""
    for _ in range(0, n):
        s += "*"
    print(s)

    if n == 1:
        return
    if n > 2:
        s = "*"
        for _ in range (1, n - 1): # horizontally
            s += " "
        s += "*"

        for _ in range(1, n - 1): # vertically
            print(s)

    s = ""
    for _ in range(0, n):
        s += "*"
    print(s)

    pass





#getStarPattern(5)




"""
n = 3

33333
32223
32123
32223
33333



n = 5
555555555
544444445
543333345
543222325
543212345
543222325
543333345
544444445
555555555

"""
def getNumberPattern(n: int) -> None:
    for i in range(0, n):
        s = ""
        n_plus_one = n + 1
        for j in range(n, n - i - 1, -1):
            s += str(j)
        for j in range(i + 1, n):
            s += str(n - i)
        for j in range(1, n - i):
            s += str(n - i)
        for j in range(n - i + 1, n + 1):
            s += str(j)
        print(s)

    for i in range(1, n):
        s = ""
        for j in range(0, n - i):
            s += str(n - j)
        for j in range(n - i, n):
            s += str(i + 1)
        for j in range(1, i):
            s += str(i + 1)
        for j in range(i, n):
            s += str(j + 1)
        print(s)
    pass



getNumberPattern(4)