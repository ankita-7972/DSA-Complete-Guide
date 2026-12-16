# Bubble sort Algorithem  Using array of list
def bubble_Sort(a):
    n = len(a)

    for i in range(n):
        for j in range(0, n-1-i):
            if(a[j]>a[j+1]):
                a[j],a[j+1] = a[j+1],a[j]

a = [50,23,45,12,78,44,28]
bubble_Sort(a)
print(" Sorting Array" " ->", a)
