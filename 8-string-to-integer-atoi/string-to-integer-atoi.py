class Solution:
    def myAtoi(self, s: str) -> int:
        if not s:
            return 0

        INT_MAX=2**31-1
        INT_MIN=-2**31
        N=len(s)
        i=0
        while i<N and s[i]==" ":
            i+=1

        if i==N:
            return 0

        sigh=1
        if s[i]=="+":
            i+=1

        elif s[i]=='-':
            sigh=-1
            i+=1


        res=0
        while i<N and s[i].isdigit():
            digit=int(s[i])
            res=(res*10)+digit

            if res*sigh<=INT_MIN:
                return INT_MIN

            elif res*sigh>=INT_MAX:
                return INT_MAX

            i+=1


        return res*sigh