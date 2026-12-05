class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = defaultdict(list)
        for a, b in prerequisites:
            preMap[a].append(b)
        
        visiting = set()

        def dfs(a):
            if a in visiting:
                #cycle detected
                return False
            
            if preMap[a] == []:
                return True
            
            visiting.add(a)
            
            for b in preMap[a]:
                if dfs(b) == False:
                    return False
            
            visiting.remove(a)
            return True
            

        for course, _ in prerequisites:
            if dfs(course) == False:
                return False

        return True
        