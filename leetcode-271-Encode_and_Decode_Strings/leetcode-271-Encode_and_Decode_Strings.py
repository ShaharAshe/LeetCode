class Solution:

    def encode(self, strs: list[str]) -> str:
        parts: list[str] = []
        for s in strs:
            parts.append(str(len(s)) + "#" + s)
        return "".join(parts)
    
    def decode(self, s: str) -> list[str]:
        decode_strs: list[str] = []
        i: int = 0
        while i < len(s):
            start: int = i
            while s[i] != "#":
                i += 1
            str_len: int = int(s[start:i])
            i += 1
            decode_strs.append(s[i:i + str_len])
            i += str_len
        return decode_strs


if __name__ == "__main__":
    strs: list[str] = ["Hello","World"]

    encode_result = Solution().encode(strs)
    decode_result = Solution().decode(s=encode_result)

    print(encode_result)
    print(decode_result)
