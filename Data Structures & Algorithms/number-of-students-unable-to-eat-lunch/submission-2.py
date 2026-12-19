class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        n = len(students)
        stu = deque(students)

        res = n
        for sandwich in sandwiches:
            count = 0
            while count < n and stu[0] != sandwich:
                cur = stu.popleft()
                stu.append(cur)
                count += 1

            if stu[0] == sandwich:
                stu.popleft()
                res -= 1
            else:
                break
        return res