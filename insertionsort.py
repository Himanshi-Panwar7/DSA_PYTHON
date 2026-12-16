def InsertionSort(arr: list[int])->list[int]:
    for i in range(1,len(arr)):
        key =arr[i]
        j = i-1
        while j>=0 and arr[j]> key:
            arr[j+1] = arr[j]
            j-=1
        arr[j+1]= key
    return arr
if __name__ =='__main__':
    input_arr= input()
    input_arr=[int(x) for x in input_arr.split()]
    input_arr=InsertionSort(input_arr)
    print(input_arr)