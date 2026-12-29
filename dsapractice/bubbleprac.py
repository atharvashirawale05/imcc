class sort:
    def __init__(self,arr):
        self.arr=arr
    def bubble(self):
        n=len(self.arr)
        comparisons=0
        swaps=0
        for i in range(n):

            for j in range(0,n-i-1):
                comparisons+=1
                if self.arr[j]>self.arr[j+1]:
                    self.arr[j],self.arr[j+1]=self.arr[j+1],self.arr[j]
                    swaps+=1

        print("sorting complete")
        print("sorted arr:",self.arr)
        print("number of swaps:",swaps)
        print("number of comparsions:",comparisons)

    def ls(self,key):
        n=len(self.arr)
        for i in range(n):
            if self.arr[i]==key:
                print(f"{key} found at {i+1}")
                return
        print(f"{key} not found")

    def binarysearch(self,key):
        high=len(self.arr)-1
        low=0
        while low<=high:
            mid=(high+low)//2

            if self.arr[mid]==key:
                print(f"{key} found at {mid+1}")
                return
            elif self.arr[mid]<key:
                low=self.arr[mid+1]
                return
            else:
                high=self.arr[mid-1]

arr=[10,89,75,41,65,42,75]
obj=sort(arr)
obj.bubble()
obj.ls(41)
obj.binarysearch(65)