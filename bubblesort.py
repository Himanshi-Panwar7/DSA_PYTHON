def BubbleSort(arr:list[int])-> list[int]:
    for i in range(len(arr)):
        swapped = False
        for j in range(0,len(arr)-i-1):    # here i represent the number of digit alredy sorted in their right position
            if arr[j]> arr[j+1]:
                arr[j],arr[j+1]= arr[j+1],arr[j]
                swapped = True
        if swapped== False:
            break
    return arr            

if __name__ =='__main__':
    input_arr= input()
    input_arr=[int(x) for x in input_arr.split()]
    input_arr=BubbleSort(input_arr)
    print(input_arr)






