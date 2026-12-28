class sort:
    def __init__(self,arr):
        self.arr=arr
        self.partions=0
        self.comparions=0

    def mergersort(self,arr):
        if len(arr)>1:
            mid=len(arr)//2

            left=arr[:mid]
            right=arr[mid:]

            self.partions+=1

            self.mergersort(left)
            self.mergersort(right)

            i=j=k=0

            while i<len(left) and j<len(right):
                self.comparions+=1

                if left[i]<right[j]:
                    arr[k]=left[i]
                    i+=1
                else:
                    arr[k]=right[j]
                    j+=1
                k+=1

            while i<len(left):
                arr[k]=left[i]
                i+=1
                k+=1

            while j<len(right):
                arr[k]=right[j]
                j+=1
                k+=1
    def display(self):
        self.mergersort(self.arr)

        print("sorting complete")
        print("\n sorted array",self.arr)
        print("\n number of partions:",self.partions)
        print("\n number of compariosns:",self.comparions)
arr = [28, 17, 44, 5, 10, 81, 11]
obj=sort(arr)

obj.display()