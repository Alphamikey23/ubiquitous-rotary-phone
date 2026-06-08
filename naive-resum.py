n = int(input("Enter the size of an array \n"))
print("Enter the array elements")
arr = []
for x in range(0,n):
    arr.append(int(input()))

k = int(input("Enter the size of k\n"))

max_sum = 0
for start in range(n-k+1):
    window_sum = 0
    for j in range(start, start+k):
        window_sum += arr[j]
    max_sum = max(max_sum,window_sum)


print(max_sum)