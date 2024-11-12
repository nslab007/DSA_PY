
""" Importation for debug visualizer """
import sys
import os
dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'tools'))
# Ajouter le dossier parent au chemin d'import
sys.path.append(dossier_parent)

# Maintenant, tu peux importer le fichier
import ArrayDescriber
""" Importation for debug visualizer """



def selection_sort(input_arr: list[int]) -> list[int]:
    for i in range(0, len(input_arr) - 1): # should by len(input_arr) - 1 but python range is not returning the last item
        min = input_arr[i] # should not use it in order to use less memory 
        min_index = i
        for j in range(i + 1, len(input_arr)): # skip the last - 2 item as at last it will be sorted
            if input_arr[j] < min: # use directly input_arr[i] in comparison
                min = input_arr[j]
                min_index = j
        temp = input_arr[i]
        input_arr[i] = min
        input_arr[min_index] = temp
    return input_arr



arr = [5, 1, 10, 2, 9]
sorted_arr = selection_sort(arr)
print("sorted :", sorted_arr)