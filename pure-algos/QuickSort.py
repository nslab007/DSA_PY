""" Importation for debug visualizer """
import sys
import os

dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'tools'))
# Ajouter le dossier parent au chemin d'import
sys.path.append(dossier_parent)

# Maintenant, tu peux importer le fichier
import ArrayDescriber

""" Importation for debug visualizer """



def quick_sort_lomuto(arr: list[int]) -> None:
    length = len(arr)
    __quick_sort_lomuto(arr, 0, length - 1)

def quick_sort_hoare(arr: list[int]) -> None:
    length = len(arr)
    ___quick_sort_hoare(arr, 0, length - 1)


def ___partition_hoare(arr: list[int], left: int, right: int) -> int:
    #pivot = arr[(left + (right - left) // 2)]
    pivot = arr[left]
    
    i = left 
    j = right 
    
    while True:

        while arr[i] < pivot:
            i += 1
        
        while arr[j] > pivot:
            j -= 1
        
        if i >= j:
            return j

        arr[i], arr[j] = arr[j], arr[i]
        # those two next lines are very important, => move next after swap
        i += 1
        j -= 1

    
            

ef ___quick_sort_hoare(arr: list[int], left: int,  right: int):
    if left < right:
        partition_index = ___partition_hoare(arr, left,  right)
        print(arr)
        ___quick_sort_hoare(arr, left, partition_index)
        ___quick_sort_hoare(arr, partition_index + 1,  right)





def __partition_lomuto(arr: list[int], low: int, high: int) -> int:
    i = low
    j = low

    pivot = arr[(low + (high - low) // 2)]
    """
        If the pivot is not the rightmost, swap it (this is my technique with the last)
    """
    t = arr[(low + (high - low) // 2)]
    arr[(low + (high - low) // 2)] = arr[high]
    arr[high] = t

    """
    The last part of this loop will place the pivot at it's right position;
	If we didnt swap it before the loop, we have to ignore it inside it (the loop)
	"""
    while i <= high: # transform it to use for loop instead of while

        if arr[i] <= pivot:
            temp = arr[i]
            arr[i] = arr[j]
            arr[j] = temp
            j += 1
        i += 1

    return j - 1


def __quick_sort_lomuto(arr: list[int], low: int, high: int) -> None:
    if low >= high:
        return

    pivotIdx = __partition_lomuto(arr, low, high)

    __quick_sort_lomuto(arr, low, pivotIdx - 1)
    __quick_sort_lomuto(arr, pivotIdx + 1, high)


arr_input = [2, 10, 5, 3, 6, 4, 11, 0, 4]
quick_sort_lomuto(arr_input)
print("Sort using quick-sort Lomuto (conquer and divide): ", arr_input)


# arr_input = [3, 0, 2, 10, 5, 2, 6, 4, 11, 0, 4]
# quick_sort_hoare(arr_input)
# print("Sort using quick-sort Hoare (conquer and divide): ", arr_input)



arr_input = [2, -1, -2, -4, 10, 11, 12, 13, 0, 4]
quick_sort_hoare(arr_input)
print("Sort using quick-sort Hoare (conquer and divide): ", arr_input)































''' Python implementation of QuickSort using Hoare's 
partition scheme. '''

''' This function takes first element as pivot, and places
      all the elements smaller than the pivot on the left side
      and all the elements greater than the pivot on
      the right side. It returns the index of the last element
      on the smaller side '''


def partition(arr, low, high):

    pivot = arr[low]
    i = low - 1
    j = high + 1

    while (True):

        # Find leftmost element greater than
        # or equal to pivot
        i += 1
        while (arr[i] < pivot):
            i += 1

        # Find rightmost element smaller than
        # or equal to pivot
        j -= 1
        while (arr[j] > pivot):
            j -= 1

        # If two pointers met.
        if (i >= j):
            return j

        arr[i], arr[j] = arr[j], arr[i]


''' The main function that implements QuickSort 
arr --> Array to be sorted, 
low --> Starting index, 
high --> Ending index '''


def quickSort(arr, low, high):
    ''' pi is partitioning index, arr[p] is now 
    at right place '''
    if (low < high):

        pi = partition(arr, low, high)

        # Separately sort elements before
        # partition and after partition
        quickSort(arr, low, pi)
        quickSort(arr, pi + 1, high)


''' Function to print an array '''


def printArray(arr, n):
    for i in range(n):
        print(arr[i], end=" ")
    print()


# Driver code
arr =  [2, -1, -2, -4, 10, 11, 12, 13, 0, 4]
n = len(arr)
quickSort(arr, 0, n - 1)
print("Sorted array:")
printArray(arr, n)

# This code is contributed by shubhamsingh10