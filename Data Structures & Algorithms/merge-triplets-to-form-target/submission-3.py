# class Solution:
#     def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
#         t1, t2, t3 = target

#         valid_triplets = []
#         for n in triplets:
#             n1, n2, n3 = n
#             if n1 > t1 or n2 > t2 or n3 > t3: continue
#             else: 
#                 valid_triplets.append(n)
        
#         ans = [False, False, False]
#         for n in valid_triplets:
#             n1, n2, n3 = n
#             if n1 == t1: ans[0] = True
#             if n2 == t2: ans[1] = True
#             if n3 == t3: ans[2] = True
    
#         return sum(ans) == 3


        

class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        mask = 0
        for t in triplets:
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue
            for i in range(3):
                if t[i] == target[i]:
                    mask |= 1 << i
            if mask == 0b111:
                return True
        return False