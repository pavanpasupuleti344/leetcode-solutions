class Solution:
    def minimumBuckets(self, hm: str) -> int:
        if len(hm)<2:
            if hm[0]=='H':return -1
            return 0
        h=list(map(str,hm))
        c=0
        i=0
        if h[i]=='H' :
            if h[i+1]!='.':return -1
            else:
                c+=1
                i+=3
        else:i+=1

        while i<len(h):
            if h[i]=='.':
                i+=1
                continue
            if i==len(h)-1:
                if h[-2]=='H':return -1
                c+=1
                break
            if h[i+1]=='.':
                c+=1
                i+=3
            elif h[i-1]=='.':
                c+=1
                i+=1
            else:
                return -1
        return c