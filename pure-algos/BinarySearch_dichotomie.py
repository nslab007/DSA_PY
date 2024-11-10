
""" Importation for debug visualizer """
import sys
import os
dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'tools'))
# Ajouter le dossier parent au chemin d'import
sys.path.append(dossier_parent)

# Maintenant, tu peux importer le fichier
import ArrayDescriber
""" Importation for debug visualizer """


def binary_search(arr, number_to_seek) -> str:
    min = 0
    max = len(arr) - 1

    while min <= max:
        mid = min + (max - min) // 2 # better for integer overflow exception
        # mid = max + min // 2
        if (number_to_seek == arr[mid]):
            return mid
        elif number_to_seek < arr[mid]:
            max = mid - 1
        else:
            min = mid + 1
    return -1


def print_result(searched_value: int, index_result_value: int):
    if index_result_value == - 1:
        print (" ===> not found value=", searched_value)
    else:
        print  (" ===> value=", searched_value, " was found at index=", index_result_value)




print("-----------------Binary search tester starts")
arr_input = [1, 3, 5, 6, 7, 8, 9, 10, 15, 16, 17, 17, 17, 19, 20]

test_values = [1, 3, 5, 10, 17, 20, 4, 22]
for i in test_values:
    print_result(i, binary_search(arr_input, i))
print("-----------------Binary search tester ends")

