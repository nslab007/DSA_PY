
""" Importation for debug visualizer """
import sys
import os
dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'tools'))
# Ajouter le dossier parent au chemin d'import
sys.path.append(dossier_parent)

# Maintenant, tu peux importer le fichier
import ArrayDescriber
""" Importation for debug visualizer """

from algoviz.vizlist import VizList



def dutch_national_flag_problem_sorter(arr: list[int]) -> list[int]:
    zero_pointer = 0
    two_pointer = len(arr) - 1
    i = 0

    while i <= two_pointer:
        if arr[i] == 0:
            swap(arr, zero_pointer, i)
            zero_pointer += 1
            i += 1
        elif arr[i] == 2:
            swap(arr, two_pointer, i)
            two_pointer -= 1
        elif arr[i] == 1:
            i += 1
    return arr


def swap(arr: list[int], index_1: int, index_2: int):
    temp = arr[index_1]
    arr[index_1] = arr[index_2]
    arr[index_2] = temp



arr_test = [1, 2, 0, 0, 2, 1, 0, 1, 1, 2, 0 , 0]
sorted_arr = dutch_national_flag_problem_sorter(arr_test)
print("Dutch national flag problem sorted :", sorted_arr)
VizList.debug_print(arr_test)

arr_raw = [2, 0, 2, 2, 0, 1]
arr_merged = [0, 0, 1, 2, 2, 2]
sorted_arr = dutch_national_flag_problem_sorter(arr_test)
print("Dutch national flag problem sorted :", sorted_arr)