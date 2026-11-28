arr = list(map(int, input("Enter elements: ").split()))

if len(arr) > 0:
    first = arr[0]

    for i in range(len(arr) - 1):
        arr[i] = arr[i + 1]

    arr[-1] = first

print("Rotated array:", arr)