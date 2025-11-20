# Even Better Bubble Sort
# Azhi Amin
# 20/11/2025
# OCR AS Computer Science

blist = [23,42,11,17,34,56]
print(f"Unsorted list: {blist}\n")

#...
def bubbleSort(blist):
    try:
        comparisons = 0
        swaps = 0
        length = len(blist)-1
        swapped = True
        while swapped:
            swapped = False
            for i in range(0, length):
                if blist[i] > blist[i+1]:
                    temp = blist[i]
                    blist[i] = blist[i+1]
                    blist[i+1] = temp
                    swapped = True
                    swaps += 1
                comparisons += 1
            length -= 1
        print(f"Sorted list: {blist}\nComparsions: {comparisons}\nSwaps: {swaps}")
    except Exception as e:
        print("Error occurred:",e)


def main():
    try:
        bubbleSort(blist)
    except Exception as e:
        print("Error occurred:",e)

#program starts here
if (__name__ == "__main__"):
    main()
