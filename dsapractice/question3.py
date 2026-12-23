# 3. Write a program to accept array elements from user and perform following operations 
#           a. Create Bubble_Sort Function to sort given array 
#           b. Create Binary_Search  Function to search any elements in the data set
class Sort:
    def __init__(self,arr):
        self.arr=arr
#a. Create Bubble_Sort Function to sort given array 
    def bubblesort(self):
        n=len(self.arr)
        for i in range(n):
            for j in range(0,n-i-1):
                if  self.arr[j]>self.arr[j+1]:
                    self.arr[j],self.arr[j+1]=self.arr[j+1],self.arr[j]
        print("sorting complete")
        print("sorted array:",self.arr)

#b. Create Binary_Search  Function to search any elements in the data set
    def binary_search(self,key):
        low=0
        high=len(self.arr)-1

        while low<=high:
            mid=(low+high)//2

            if self.arr[mid]==key:
                print("value found at position:",mid+1)
                return
            elif self.arr[mid]<key:
                low=mid+1
            else:
                high=mid-1
        print("number not found")


arr=[]
n=int(input("number of elements in array:"))
for i in range (n):
    element=int(input("enter the elemnets:"))
    arr.append(element)
obj=Sort(arr)
obj.bubblesort()
key=int(input("enter a number to search:"))
obj.binary_search(key)