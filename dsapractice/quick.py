class sort:
    def __init__(self,arr):
        self.arr=arr
        self.partions=0
        self.swaps=0

    def quicksort(self,low,high):
        if low<high:
            pivot=self.arr[high]
            i=low-1

            for j in range(low,high):
                if self.arr[j]<pivot:
                    i+=1
                    self.arr[i],self.arr[j]=self.arr[j],self.arr[i]
                    self.swaps+=1
            self.arr[i+1],self.arr[high]=self.arr[high],self.arr[i+1]
            self.swaps+=1
            self.partions+=1

            pi=i+1

            self.quicksort(low,pi-1)
            self.quicksort(pi+1,high)

    def display(self):
        self.quicksort(0,len(self.arr)-1)

        print("sorted array:",self.arr)
        print("swaps",self.swaps)
        print("partions",self.partions)

arr = [28, 17, 44, 5, 10, 81, 11]
obj=sort(arr)
obj.display()