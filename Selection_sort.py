def SelectionSort(a):
    n = len(a)

    for i in range(n):
        min = i
        for j in range(i,n):
            if(a[min] > a[j]):
                min = j
        a[i],a[min] = a[min],a[i]


a = [67,21,34,4,22,78,56]
SelectionSort(a)
print("SelectionSort"" ->", a)
