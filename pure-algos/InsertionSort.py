
""" Importation for debug visualizer """
import sys
import os
dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'tools'))
# Ajouter le dossier parent au chemin d'import
sys.path.append(dossier_parent)

# Maintenant, tu peux importer le fichier
import ArrayDescriber
""" Importation for debug visualizer """




def insertion_sort(arr_input: list[int]) -> list[int]:
    for i in range(1, len(arr_input)): # python is not taking the last item of range function

        temp = arr_input[i]
        j = i - 1

        while arr_input[j] is not None and j >= 0 and arr_input[j] > temp:        
            arr_input[j + 1] = arr_input[j]
            arr_input[j] = None
            j -= 1
            
        arr_input[j + 1] = temp
        
    return arr_input




arr = [5, 1, 9, 2, 10]
sorted_arr = insertion_sort(arr_input=arr)
print("sorted :", sorted_arr)