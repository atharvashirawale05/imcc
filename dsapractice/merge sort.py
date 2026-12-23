#1. Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]

class Sort:

    def __init__(self, arr):
        self.arr = arr
        self.partitions = 0
        self.comparisons = 0

    def mergesort(self, arr):

        if len(arr) > 1:

            mid = len(arr) // 2

            left = arr[:mid]
            right = arr[mid:]

            self.partitions += 1

            self.mergesort(left)
            self.mergesort(right)

            i = j = k = 0

            while i < len(left) and j < len(right):

                self.comparisons += 1

                if left[i] < right[j]:
                    arr[k] = left[i]
                    i += 1

                else:
                    arr[k] = right[j]
                    j += 1

                k += 1

            while i < len(left):
                arr[k] = left[i]
                i += 1
                k += 1

            while j < len(right):
                arr[k] = right[j]
                j += 1
                k += 1

    def display(self):

        self.mergesort(self.arr)

        print("Sorting complete")
        print("Sorted array:", self.arr)
        print("Number of partitions:", self.partitions)
        print("Number of comparisons:", self.comparisons)


arr = [28, 17, 44, 5, 10, 81, 11]



obj = Sort(arr)
obj.display()