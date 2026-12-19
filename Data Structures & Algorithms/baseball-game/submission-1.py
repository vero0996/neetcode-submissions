class Solution:
    def calPoints(self, operations: List[str]) -> int:

        points = 0
        record = []

        for p in range(len(operations)):
            if operations[p] == "+":
                operations[p] = record[-1] + record[-2]
                points += int(operations[p])
                record.append(operations[p])
            
            elif operations[p] == "D":
                operations[p] = record[-1] * 2
                points += int(operations[p])
                record.append(operations[p])
            
            elif operations[p] == "C":
                points -= record[-1]
                record.pop(-1)
            
            else:
                points += int(operations[p])
                record.append(int(operations[p]))
        
        return points
        