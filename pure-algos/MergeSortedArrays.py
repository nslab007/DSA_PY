""" Importation for debug visualizer """
import sys
import os
dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'tools'))
# Ajouter le dossier parent au chemin d'import
sys.path.append(dossier_parent)

# Maintenant, tu peux importer le fichier
import ArrayDescriber
""" Importation for debug visualizer """

def merge_two_sorted_arrays(arr1: list[int], arr2: list[int]) -> list[int]:
    n = len(arr1)
    m = len(arr2)
    result_len = n + m

    result = [None] * result_len

    i = 0 # for arr1
    j = 0 # for arr2
    k = 0 # for result
    
    """ take the smallest value of arr1 and arr2 and insert it in result """
    while i < n and j < m:
        if arr1[i] < arr2[j]:
            result[k] = arr1[i]
            i += 1
        else:
            result[k] = arr2[j]
            j += 1
        
        k += 1
    
    """ if one of the two arrays isn't totally visited, append the rest at the end of result"""
    while i < n:
        result[k] = arr1[i]
        i += 1
        k += 1
    
    while j < m:
        result[k] = arr2[j]
        j += 1
        k += 1
    
    return result




arr1 = [1, 2, 5, 7, 11, 20]
arr2 = [1, 3, 4, 9]
merged_arrays = merge_two_sorted_arrays(arr1=arr1, arr2=arr2)
print("merged array :", merged_arrays)