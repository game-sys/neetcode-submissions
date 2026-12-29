class Solution:

    def encode(self, strs: List[str]) -> str:

        encoded_string=""
        for i in strs:

            encoded_string=encoded_string+(str(len(i))+"#"+i)

        print(encoded_string)
        return encoded_string


    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0                       # where a length starts

        while i < len(s):
            j = i
            while s[j] != "#":      # walk to the #
                j = j + 1

            length = int(s[i:j])    # the number before the #
            start = j + 1           # the word starts after the #
            stop = start + length   # and ends length letters later

            decoded_strs.append(s[start:stop])
            i = stop                # the next length starts here
        return decoded_strs


