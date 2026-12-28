class Solution:
    def minLights(self, lights: list[int]) -> int:
        N = len(lights)
        diff = [0] * (N + 1)

        for i in range(N):
            if lights[i] > 0:
                maxi = max(0, i - lights[i])
                mini = min(N - 1, i + lights[i])

                diff[maxi] += 1
                diff[mini + 1] -= 1

        pre = [0] * N
        cur = 0

        for i in range(N):
            cur += diff[i]
            if cur > 0:
                pre[i] = 1

        count=0
        for i in range(N):
            if pre[i]==0:
                count+=1
                if i+1<N:
                    mx=max(0,i)
                    mn=min(N-1,i+2)
                    for k in range(mx,mn+1):
                        if pre[k]==1:
                            continue
                        pre[k]=1
                else:
                    mx=max(0,i-1)
                    mn=min(N-1,i+1)
                    for k in range(mx,mn+1):
                        if pre[k]==1:
                            continue
                        pre[k]=1

        return count