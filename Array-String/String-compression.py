class Solution:
    def compress(self, chars: list[str]) -> int:
        i = 0
        current_i = 0

        while i < len(chars):
            char = chars[i]
            count = 0

            while i < len(chars) and chars[i] == char:
                count += 1
                i += 1

            chars[current_i] = char
            current_i += 1

            if count > 1:
                for digit in str(count):
                    chars[current_i] = digit
                    current_i += 1

        return current_i
