import string
import numpy as np

class Tokenizer:

    # class attributes define here for tokenizer

    # Vocabulary : assigning unique integer to each charaters - which is called vocabulary [ these are only identifiers not rankings ]
    def __init__(self):
        self.unique_id = range(1,53)
        self.characters = list(string.ascii_letters)
        self.char_2_int_map = dict(zip(self.characters,self.unique_id))
        self.int_2_char_map = dict(zip(self.unique_id,self.characters))


    # identifying unique characters
    def get_unique_characters(self,input_text):
        return dict.fromkeys(input_text)


    # text into integer sequences - ENCODING
    def encoding(self,input_text):
        encoded = []
        for chars in input_text:
            if chars in self.char_2_int_map:
                encoded.append(self.char_2_int_map.get(chars))
            else:                                         # handled unknown characters
                index = len(self.char_2_int_map)+1
                self.char_2_int_map[chars] = index
                self.int_2_char_map[index] = chars
                encoded.append(self.char_2_int_map.get(chars))
        return np.array(encoded)


    # integer into text sequences - DECODING
    def decoding(self,vectors):
        decoded = []
        for vector in vectors:
            vc = self.int_2_char_map.get(vector)
            if vc:
                decoded.append(self.int_2_char_map.get(vector))
        return "".join(decoded)



tokenizer1 = Tokenizer()
tokenizer2 = Tokenizer()

print(tokenizer1.decoding(tokenizer1.encoding("Apple!!!")))  # tokenizer2 does not know about '!'
print(tokenizer2.decoding(tokenizer2.encoding("Banana")))  