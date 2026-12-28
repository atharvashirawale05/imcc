class sort:
    def __init__(self,arr):
        self.arr=arr
    def bubble(self):
        n=len(self.arr)
        for i in range(n):
            for j in range(0,n-i-1):
                if self.arr[j]>self.arr[j+1]:
                    self.arr[j],self.arr[j+1]=self.arr[j+1],self.arr[j]
        print("sorting complete")
        print("sorted aray:",self.arr)

    def ls(self,key):
        n=len(self.arr)
        for i in range(n):
            if self.arr[i]==key:
                print("found at :",i+1)
                return
        print("not found")


    def bs(self,key):
        low=0
        high=len(self.arr)-1

        while low<=high:
            mid=(low+high)//2

            if self.arr[mid]==key:
                print("found at:",mid+1)
                return
            elif self.arr[mid]<key:
                low=mid+1
            else:
                high=mid-1
        print("not found")

arr=[]
n=int(input("number of elements in array:"))
for i in range (n):
    element=int(input("enter the elemnets:"))
    arr.append(element)
s1=sort(arr)
s1.ls(9)
s1.bubble()
s1.bs(5)
