# Time Complexity : O(m+n)
# Space Complexity : o(1) 
# Did this code successfully run on Leetcode :Yes 


#Intution( Two pointers)
#Start from bottom-left or top-right corner of the matrix.
#If the number is bigger, move up; if it's smaller, move right. in other case do vice versa
#Keep going until you find the target or run out of bounds.


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        p,q=m-1,0
        while(p>=0 and q<n):
            if target==matrix[p][q]:
                return True
            elif target<matrix[p][q]: 
                p-=1 
            else:
                q+=1

        return False
        