# makes rotors
import random
import string
import pickle

alphabets = string.ascii_lowercase

r1 = string.ascii_lowercase
r1 = list(r1)
random.shuffle(r1)
r1 = ''.join(r1)

r2 = string.ascii_lowercase
r2 = list(r2)
random.shuffle(r2)
r2 = ''.join(r2)

r3 = string.ascii_lowercase
r3 = list(r3)
random.shuffle(r3)
r3 = ''.join(r3)

f = open("./rotors.enigma" , "wb")

pickle.dump ( (alphabets ,r1,r2,r3), f )
f.close ()