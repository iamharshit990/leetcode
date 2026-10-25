class Solution:
    def countDaysTogether(self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str) -> int:
        def find(date):
            month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
            run=[]
            run.append(0)
            curr = month[0]
            for i in range(1,len(month)):
                run.append(curr)
                curr+=month[i]
            month=int(date[0:2])
            days = int(date[3:])

            return run[month-1]+days




        ab = find(arriveBob)
        lb = find(leaveBob)
        aa = find(arriveAlice)
        la = find(leaveAlice)

        return min(la,lb)-max(ab,aa)+1 if min(la,lb)-max(ab,aa)+1>0 else 0
        