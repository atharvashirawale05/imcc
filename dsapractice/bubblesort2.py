class sort:
    def __init__(self,arr):
        self.arr=arr
    def Bubblesort(self):
        n=len(self.arr)
        for i in range (n):
            for j in range(0,n-i-1):
                if self.arr[j]>self.arr[j+1]:
                    self.arr[j],self.arr[j+1]=self.arr[j+1],self.arr[j]
        print("sorting complete")
        print("sorted array is:",self.arr)
    def binary_search(self,key):
        low=0
        high=len(self.arr)-1
        while low<=high:
            mid=(low + high)//2

            if self.arr[mid]==key:
                print("value found at position:",mid+1)
                return

            elif self.arr[mid]<key:
                low=mid+1
            else:
                high=mid-1
        print('element not found')
arr=[]
n=int(input("enter the number os elements:"))
for i in range(n):
    elements=int(input("enter the elements:"))
    arr.append(elements)
obj=sort(arr)
obj.Bubblesort()
key=int(input("enter a number to search:"))
obj.binary_search(key)
