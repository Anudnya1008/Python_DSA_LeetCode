#Rain water trapping T:o(n) , S: o(1)
arr = [4,2,0,3,2,5]
def RainWaterTrapping(height):
    l= 0
    r = len(height)-1
    ans =0
    lmax = 0
    rmax =0
    while l< r:
        lmax = max(lmax, height[l])
        rmax = max(rmax, height[r])
        if lmax < rmax:
            ans+= (lmax - height[l])
            l+=1
        else:
            ans+= (lmax - height[r])
            r-=1
    return ans

print(RainWaterTrapping(arr))


def largestRectangleArea(heights):
        stack = []
        n = len(heights)
        l = [0]*len(heights)
        r = [0]*len(heights)
        for i in range(n):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            l[i] = stack[-1] if stack else -1
            stack.append(i)

        stack = []

        for i in range(n-1, -1, -1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            r[i] = stack[-1] if stack else n
            stack.append(i)

        max_area = 0
        for i in range(n):
            width = r[i] - l[i] - 1
            area = heights[i] * width
            max_area = max(max_area, area)

        return max_area

def largestRectangleArea2(heights):
        stack = []
        max_area = 0
        heights.append(0)
        for i, h in enumerate(heights):
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                width = i if not stack else i-stack[-1]-1
                max_area = max(max_area, height*width)
            stack.append(i)
        return max_area

