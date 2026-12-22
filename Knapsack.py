def Fractional_knapsack(item_wt,price,capacity):
    n = len(item_wt)

    items =[(price[i], item_wt[i], price[i]//item_wt[i]) for i in range(n)]

    for i in range(n):
        for j in range(i+1,n):
            if(items[i][2] < items[j][2]):
                items[i],items[j] = items[j],items[i]

    profit = 0.0

    for price, item_wt, perkgPrice in items :
        if (capacity >= item_wt):
            capacity = capacity - item_wt
            profit = profit + price

        else:
            profit = profit + perkgPrice*capacity

    print("Total Profit = ", profit)

profit = [24, 21,12,10]
items_wt = [7,3,4,5]
capcity = 20

Fractional_knapsack(items_wt, profit , capcity)

