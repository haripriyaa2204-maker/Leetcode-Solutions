from collections import deque
def first_neg(arr,k):
    n=len(arr)
    dq=deque()   
    result=[]
    if k<=0 or k>n:
        return []
    for i in range(n):
        if arr[i]<0:
            dq.append(i)
        if i>=k-1:
            while dq and dq[0]<=i-k:
                dq.popleft()
            if dq:
                result.append(arr[dq[0]])
            else:
                result.append(0)
    return result
arr=[12,-1,-7,8,-15,30,16,28]
print(first_neg(arr,3))
            
