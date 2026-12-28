# 1. Sort the following data using 
# merge sort algorithm [28, 17, 44, 5, 10, 81, 11]

def mergeArray(left,right):
    i,j=0,0
    n=len(left)
    m=len(right)
    result=[]
    while i<n and j<m:
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    if i < n:
        while i < n:
            result.append(left[i])
            i+=1
    if j < m:
        while j < m:
            result.append(right[j])
            j+=1

    return result

def mergeSort(nums):
    if len(nums)<=1:
        return nums

    mid=len(nums)//2
    left=nums[:mid]
    right=nums[mid:]

    left=mergeSort(left)
    right=mergeSort(right)

    return mergeArray(left,right)

nums=[28, 17, 44, 5, 10, 81, 11]
print("Merge sort:",mergeSort(nums))