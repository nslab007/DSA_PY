

""" Importation for debug visualizer """
import sys
import os
dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'tools'))
# Ajouter le dossier parent au chemin d'import
sys.path.append(dossier_parent)

# Maintenant, tu peux importer le fichier
import ArrayDescriber
""" Importation for debug visualizer """

from Merge_SortedArrays import merge_two_sorted_arrays


""" divide and conquer algorithm based on merged two sorted arrays """

def merge_sort_my_version(arr: list[int]) -> list[int]:
    length = len(arr)
    half = length // 2
    arr1 = arr[0: half] # python is not including right limit
    arr2 = arr[half: length] # python is including left limit

    return sort(arr1=arr1, arr2=arr2)
    
def sort(arr1, arr2):
    arr1_len = len(arr1)
    arr2_len = len(arr2)
    if arr1_len <= 1 and arr2_len <= 1:
        return merge_two_sorted_arrays(arr1=arr1, arr2=arr2)
    
    arr1_half = arr1_len // 2
    arr2_half = arr2_len // 2
    
    sorted_arr1 = sort(arr1=arr1[0: arr1_half], arr2=arr1[arr1_half: arr1_len])
    sorted_arr2 = sort(arr1=arr2[0: arr2_half], arr2=arr2[arr2_half: arr2_len])

    return merge_two_sorted_arrays(sorted_arr1, sorted_arr2)


arr_input = [2, 10, 5, 3, 6, 4, 11, 0]
merged_arr = merge_sort_my_version(arr_input)
print("Sort using merge-sort(conquer and divide) - my method: ", merged_arr)