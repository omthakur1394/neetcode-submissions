class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        windows = sum(arr[:k])
        current  = windows
        count = 0
        if current / k >= threshold:
            count = 1
        else:
            count = 0
        for i in range(k,len(arr)):
            windows += arr[i] - arr[i-k]
            current = windows/k
            if current >= threshold:
                count +=1 
        return count