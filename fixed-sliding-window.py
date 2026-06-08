n = int(input("Enter the size of an array \n"))
print("Enter the array elements")
arr = []
for x in range(0,n):
    arr.append(int(input()))

k = int(input("Enter the size of k\n"))
max_sum = 0

window_sum = sum(arr[:k])
for i in range(k,n):
    window_sum += arr[i]
    window_sum -=  arr[i-k]
    print(window_sum,max_sum)
    max_sum = max(max_sum, window_sum)

print(max_sum)