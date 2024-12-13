

def maxSumSubarray_KadanesAlgo(ints: list[int]) -> int:
    current_max = ints[0]
    max_so_far = ints[0]

    for i in range(1, len(ints)):
        """ 
        equivant to Math.max(current_max, current_max + ints[i])
        """
        current_max += ints[i]
        if current_max < ints[i]:
            current_max = ints[i]
        
        if current_max > max_so_far:
            max_so_far = current_max

    return max_so_far
        






input = [4, -5, 4, 6, -5, 1, -3, 7, 5, -4, 1]
max_ = maxSumSubarray_KadanesAlgo(ints=input)
print("max=", max_) # should be 15 <= {4, 6, -5, 1, -3, 7, 5} from index 2