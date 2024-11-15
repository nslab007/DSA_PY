""" Importation for debug visualizer """
import sys
import os
dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'tools'))
# Ajouter le dossier parent au chemin d'import
sys.path.append(dossier_parent)

# Maintenant, tu peux importer le fichier
import ArrayDescriber
""" Importation for debug visualizer """




def merge_sort(arr):
    temp = [None] * len(arr)
    ___sort(arr, temp, 0, len(arr) - 1)
    return arr



def ___sort(arr, temp, low, high) -> None:
    if low < high:
        mid = low + (high - low) // 2 # as its mesured from the beginning of the initial array
        ___sort(arr, temp, low, mid)
        ___sort(arr, temp, mid + 1, high)
        ___merge(arr, temp, low, mid, high) 
    



def ___merge(arr: list[int], temp: list[int], low: int, mid: int, high: int) -> None:
    # [low, mid, mid+1, high]

    i = low # for arr1
    j = mid + 1 # for arr2
    k = low # for result

    for x in range(low, high + 1):
        temp[x] = arr[x]


    """ take the smallest value of arr1 and arr2 and insert it in result """
    while i <= mid and j <= high:
        if temp[i] < temp[j]:
            arr[k] = temp[i]
            i += 1
        else:
            arr[k] = temp[j]
            j += 1
        
        k += 1
    
    """ if one of the two arrays isn't totally visited, append the rest at the end of result"""
    while i <= mid:
        arr[k] = temp[i]
        i += 1
        k += 1
    
    while j <= high:
        arr[k] = temp[j]
        j += 1
        k += 1

    



arr_input = [2, 10, 5, 3, 6, 4, 11, 0]
merged_arr = merge_sort(arr_input)
print("Sort using merge-sort(conquer and divide): ", merged_arr)