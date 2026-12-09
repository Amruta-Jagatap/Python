# Problem 1: First Non-Repeating Character (Easy)
# Given a string s consisting of lowercase English letters,
#  find the index of the first character that does not repeat anywhere in the string.
#  If every character repeats, return -1.
#  Example 1: 
#  s = "infosys" $\rightarrow$ 
#  Output: 0 ('i' appears only once, at index 0).
#  Example 2:
#   s = "aabbcc" $\rightarrow$
#    Output: -1Constraints: $1 \le \text{len}(s) \le 10^5$

s = "infosys"

def (self, s: str) :
       l = s.split() 
        for i in range(len(s)) :

           if s[i] == s.[0] :
             return i

       for i in range(len(l)) :
         

