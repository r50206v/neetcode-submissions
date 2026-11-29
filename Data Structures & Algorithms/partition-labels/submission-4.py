class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        from collections import defaultdict

        indexMap = defaultdict(list)
        for idx, n in enumerate(s): 
            indexMap[n].append(idx)
        
        intervals = list(indexMap.values())
        intervals.sort()
        print(intervals)

        ans = []
        if len(intervals[0]) == 1:
            ans.append(intervals[0] + intervals[0])
        else: 
            ans.append(intervals[0])

        for intv in intervals[1:]:
            print(ans)
            if ans[-1][-1] > intv[0]:
                ans[-1] = [
                    ans[-1][0], 
                    max(ans[-1][-1], intv[-1])
                ]
            else: 
                if len(intv) == 1:
                    ans.append([intv[0], intv[0]])
                else: 
                    ans.append(intv)
        print(ans)
        return [intv[-1] - intv[0] + 1 for intv in ans]