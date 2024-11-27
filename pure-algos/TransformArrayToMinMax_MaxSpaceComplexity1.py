

def transform_array_to_min_max(arr: list[int]) -> None:
    """
    formula : 
    transformed_value = arr[i] + left % max_ref * max_ref
    transformed_value = arr[i] + right % max_ref * max_ref

    """
    print ("input=", arr)
    left = 0
    right = len(arr) - 1
    
    current_max_from_input = arr[right]

    max_ref = current_max_from_input + 10 # just use a value greater than the greatest value in the input array

    for i in range(0, len(arr)):
        if i % 2 == 0: # from left position => min
            arr[i] = arr[i] + (arr[left] % max_ref) * max_ref
            left += 1
        else:
            arr[i] = arr[i] + (arr[right] % max_ref) * max_ref
            right -= 1


    print ("intermediate=", arr)

    for i in range(0, len(arr)):
        arr[i] = arr[i] // max_ref


    print ("output=", arr)








arr = [1, 2, 3, 4, 5, 6, 7, 20]
transform_array_to_min_max(arr)
