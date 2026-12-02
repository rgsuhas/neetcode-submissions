class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        mpp={}
        mpp2={}

        for char in s:
            mpp[char]=mpp.get(char,0) +1
        for ch in t:
            mpp2[ch]=mpp2.get(ch,0)+1
        return mpp==mpp2