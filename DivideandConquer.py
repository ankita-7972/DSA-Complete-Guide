def Find_min_max(arr, start,end):
    if(start == end):
        return arr[start], arr[end]
    if(start +1 ==  end):
        if(arr[start] < arr[end]):
            return arr[start],arr[end]
        else:
            return arr[end],arr[start]
    mid = (start + end)//2

    min1, max1 = Find_min_max(arr ,start, mid)
    min2, max2 = Find_min_max(arr, mid+1, end)

    return min(min1,min2), max(max1,max2)

arr = [12,34,3,5,67,35]
min, max = Find_min_max(arr,0,len(arr)-1)
print("Minimum Value -> ",min)
print("Maximum value ->",max)