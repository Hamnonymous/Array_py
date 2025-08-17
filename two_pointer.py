def remove_dup(arr):
    i = 0
    j = i+1
    while i < len(arr)-1:
        j = i + 1
        while j < len(arr):
            if arr[i] != arr[j]:
                j += 1
            else:
                arr.pop(j)
            
        i += 1
    return arr
                        

arr = [1, 2, 2, 3, 4, 4, 5]
print("Original array:", arr)
print("Array after removing duplicates:", remove_dup(arr))