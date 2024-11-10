

""" Importation for debug visualizer """
import sys
import os
dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'tools'))
# Ajouter le dossier parent au chemin d'import
sys.path.append(dossier_parent)

# Maintenant, tu peux importer le fichier
import ArrayDescriber
""" Importation for debug visualizer """




def get_insert_position(arr, number_to_seek) -> str:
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
    return min  # is important




arr_input = [1, 3, 5, 6, 7, 8, 9, 10, 15, 16, 17, 17, 17, 19, 20]


print("-----------------Binary search tester starts")
arr_input = [1, 3, 5, 6, 7, 8, 9, 10, 15, 16, 17, 17, 17, 19, 20]

test_values = [4, 11, -1 , 0]
for i in test_values:
    print(get_insert_position(arr_input, i))
print("-----------------Binary search tester ends")
