class Solution:
    def simplifyPath(self, path: str) -> str:
        files=path.split("/")
        print(files)
        stack=[]
        for file in files:
            if file =="" or file==".":
                continue
            if file=="..":
                if stack:
                    stack.pop()
            else:
                stack.append(file)
        return "/"+"/".join(stack)

    