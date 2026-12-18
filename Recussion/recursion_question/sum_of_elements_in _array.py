def array_sum(arr, index=0):
    # Base case: reached the end of the array
    if index == len(arr):
        return 0
    
    # Recursive case: current element + sum of the rest
    return arr[index] + array_sum(arr, index + 1)

# Example usage
nums = [1, 2, 3, 4, 5]
print(array_sum(nums))  # Output: 15