class sort:
    def __init__(self,arr):
        self.arr=arr
        self.comparisons=0
        self.partions=0


    def mergesort(self,arr):
        if len(arr)>1:
            mid=len(arr)//2
            left=arr[:mid]
            right=arr[mid:]

            self.partions+=1

            self.mergesort(left)
            self.mergesort(right)

            i=j=k=0

            while i<len(left) and j<len(right):
                self.comparisons+=1

                if left[i]<right[j]:
                    self.arr[k]=left[i]
                    i+=1

                else:
                    self.arr[k]=right[j]
                    j+=1
                k+=1
            while i<len(left):
                self.arr[k]=left[i]
                i+=1
                k+=1

            while j<len(right):
                self.arr[k]=right[j]
                j+=1
                k+=1
    def display(self):
        self.mergesort(self.arr)
        print("sorted arr",self.arr)
        print("partions",self.partions)
        print("comparisons",self.comparisons)

arr=[45,89,65,41,25,78,96,32,41,75,65]
obj=sort(arr)
obj.display()       