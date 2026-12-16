def QuickSort(arr:list[int],low=0, high=None)-> list[int]:
    if high==None:
        high = len(arr)-1
    if low<high:
        p= partition(arr,low,high)
        QuickSort(arr,low,p-1)
        QuickSort(arr,p+1,high)
    return arr
def partition(arr:list[int],low: int,high: int):
    pivot = arr[high]
    i = low -1           # initially it is -1 because the window is not open
    for j in range(low, high): # here i is the boundary sepearting elemet that store the element less than the pivot 
        if arr[j]<= pivot:
            i+=1
            arr[i],arr[j]= arr[j], arr[i]
    arr[i+1], arr[high]= arr[high], arr[i+1]
    return i+1

if __name__ =='__main__':
    input_arr= input()
    input_arr=[int(x) for x in input_arr.split()]
    input_arr=QuickSort(input_arr)
    print(input_arr)            
