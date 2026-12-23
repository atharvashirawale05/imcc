#2. Write a program to accept array elements from user and write a quick sort function to sort the array elements
class Sort:

    def __init__(self, arr):
        self.arr = arr
        self.partitions = 0
        self.swaps = 0

    def quicksort(self, low, high):

        if low < high:

            pivot = self.arr[high]
            i = low - 1

            for j in range(low, high):

                if self.arr[j] < pivot:

                    i += 1

                    self.arr[i], self.arr[j] = self.arr[j], self.arr[i]
                    self.swaps += 1

            self.arr[i+1], self.arr[high] = self.arr[high], self.arr[i+1]
            self.swaps += 1

            self.partitions += 1

            pi = i + 1

            self.quicksort(low, pi-1)
            self.quicksort(pi+1, high)

    def display(self):

        self.quicksort(0, len(self.arr)-1)

        print("Sorting complete")
        print("Sorted array:", self.arr)
        print("Number of partitions:", self.partitions)
        print("Number of swaps:", self.swaps)


arr = []

n = int(input("Number of elements in array: "))

for i in range(n):
    element = int(input("Enter the element: "))
    arr.append(element)

obj = Sort(arr)
obj.display()