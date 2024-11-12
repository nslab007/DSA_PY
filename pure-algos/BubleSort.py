
""" Importation for debug visualizer """
import sys
import os
dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'tools'))
# Ajouter le dossier parent au chemin d'import
sys.path.append(dossier_parent)

# Maintenant, tu peux importer le fichier
import ArrayDescriber
""" Importation for debug visualizer """


def bubble_sort_array(arr_input: list[int]) -> list[int]:
    print("input array=", arr_input)

    for j in range(0, len(arr_input) - 1):
        is_swapped = False
        max_ = len(arr_input) - 1 - j
        print("max is now: ", max_)

        for i in range(0, max_):
            if arr_input[i + 1] < arr_input[i]:
                temp = arr_input[i + 1]
                arr_input[i + 1] = arr_input[i]
                arr_input[i] = temp
                is_swapped = True

        print("end of loop with i_max: ", max_, "; array=", arr_input)

        if is_swapped == False:
            print("stopped at i_max=", max_)
            return arr_input
    return arr_input




arr = [3, 2, 7, 1, 5, 6, 0, 39 , 1, 5, 6, 0]
sorted_arr = bubble_sort_array(arr_input=arr)
print(sorted_arr)

arr = [3]
sorted_arr = bubble_sort_array(arr_input=arr)
print(sorted_arr)

arr = [3, 2, 7, 1, 5, 6, 8]
sorted_arr = bubble_sort_array(arr_input=arr)
print(sorted_arr)