class Solution:
    def compress(self, chars: List[str]) -> int:
        index = 0
        d = {}

        for i in range(len(chars)):
            char = chars[i]
            d[char] = d.get(char, 0) + 1

            if i == len(chars) - 1 or char != chars[i + 1]:
                chars[index] = char
                index += 1

                if d[char] > 1:
                    for digit in str(d[char]):
                        chars[index] = digit
                        index += 1

                del d[char]

        return index