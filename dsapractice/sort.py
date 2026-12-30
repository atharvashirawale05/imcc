class sort:
    def __init__(self,arr):
        self.arr=arr

    def bubble(self):
        swaps=0
        comparisons=0
        n=len(self.arr)
        for i in range(n):
            for j in range(0,n-i-1):
                comparisons+=1
                if self.arr[j]>self.arr[j+1]:
                    self.arr[j],self.arr[j+1]=self.arr[j+1],self.arr[j]
                    swaps+=1
        print("array sorted:",self.arr)
        print("swaps:",swaps)
        print("comparisons:",comparisons)

    def ls(self,key):
        n=len(self.arr)
        for i in range(n):
            if self.arr[i]==key:
                print(f"{key} found at {i+1}")
                return
        print(f"{key} not found")

    def bs(self,key):
        high=len(self.arr)-1
        low=0
        while low<=high:
            mid=(high+low)//2

            if self.arr[mid]==key:
                print(f"{key}found at {mid+1}")
                return
            elif self.arr[mid]<key:
                low=mid+1
            else:
                high=mid-1
        print("not found")



    



arr=[45,89,65,41,25,78,96,32,41,75,65]
obj=sort(arr)
obj.bubble()
obj.ls(45)
obj.bs(91)

    