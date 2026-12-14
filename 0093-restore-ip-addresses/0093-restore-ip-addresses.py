
class Solution:
    def restoreIpAddresses(self, s: str):
        result = []

        if len(s) < 4 or len(s) > 12:
            return result

        def backtrack(index, parts):
            if len(parts) == 4:
                if index == len(s):
                    result.append(".".join(parts))
                return

            remaining = len(s) - index
            needed = 4 - len(parts)

            if remaining < needed or remaining > needed * 3:
                return

            for length in range(1, 4):
                if index + length > len(s):
                    break

                part = s[index:index + length]

                if length > 1 and part[0] == '0':
                    break

                if int(part) > 255:
                    break

                backtrack(index + length, parts + [part])

        backtrack(0, [])
        return result
