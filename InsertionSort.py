def insertionSort(a):
    n = len(a)
    for i in range(1,n):
        key = a[i]
        j = i-1

        while(j>= 0 and key < a[j]):
            a[j+1] = a[j]
            j = j-1

        a[j+1]= key

a = [78,56,43,23,12,33]
insertionSort(a)
print("Insertion-Sort""->",a)