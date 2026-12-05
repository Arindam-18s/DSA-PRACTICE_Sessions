# 4130. Time Needed to Receive Candy - 
# Given numAdults and numChildren, return the time (in minutes) when Bob receives a candy across two queues:
        # Queues: Adults (numAdults) and children (numChildren ahead of Bob, so numChildren + 1 total).
        # Schedule: Every 5 minutes starting at t = 0, a bag of 12 candies is distributed (1 candy per person 
        #           from the front of each queue; recipients leave).
        # Allocation: 8 candies target the children's queue and 4 target the adults' queue. Unused candies from 
        #           either queue roll over to the other queue; excess candies are discarded.
                        # Time Complexity — O(1)  |   Time Complexity — O(1)
class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        numChildren += 1
        timeframe = 0
        while numChildren > 0:
            numAdults -= 4
            if numAdults <= 0:
                numChildren -= -(numAdults) + 8
                numAdults = 0
            else:
                numChildren -= 8
            
            if numChildren <= 0:
                return timeframe
                
            timeframe += 5
            
        return timeframe

# 4131. Decrypt the Message - given a string s representing an encrypted message consisting of one or more tokens.
        # Each token consists of lowercase English letters, followed by '#' and an integer representing its encryption key. 
        # The tokens are separated by single spaces. To decrypt a token, shift each letter backward by the number of 
        # positions specified by its key. The alphabet wraps around, so shifting 'a' backward by one position produces 'z'.
        # Return the decrypted message, with the keys removed and the decrypted words in their original order, 
        # separated by single spaces.  |  Time Complexity — O(n)  | Space Complexity — O(n) {O(len(tokens))}

class Solution:
    def decryptMessage(self, s: str) -> str:
        s = "az#2 bcd#27"
        tokens = s.split()
        # print(tokens)
        result_tokens = []
        for token in tokens:
            keystr = ""
            for j in range(len(token) - 1, -1, -1):
                if token[j] == "#":
                    break
                keystr += token[j]
            key = int(keystr[::-1]) % 26

            each_decoded_token = ""
            base = ord("a")        # a : 97 (Sequence consists of lowercase english letters)
            for k in range(len(token)):
                if token[k] == "#":
                    break
                curr = token[k]

                idx = ord(curr) - base
                each_decoded_token += chr(base + ((idx - key) % 26))
            result_tokens.append(each_decoded_token)

        print(" ".join(result_tokens))

                


            