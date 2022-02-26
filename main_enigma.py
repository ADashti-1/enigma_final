import pickle

f = open("./rotors.enigma" , "rb")
alphabets, r1,r2,r3 = pickle.load (f)
f.close ()

# rotate rotors
# r1 = 'abcd'
# r2 = 'abcd'
# r3 = 'abcd'


def rotate_single_rotor (r,num):
  rotated_r = r [-num :] + r[: -num]

  return rotated_r
counter_r1 = 0
counter_r2 = 0

def rotate_rotors ():
  global r1, r2, r3, counter_r1, counter_r2
  counter_r1 += 1
  size = len(r1)
  #rotate r1
  r1 = rotate_single_rotor(r1,1)

  # rotate r2
  if counter_r1 == size :
    r2 = rotate_single_rotor(r2,1)
    counter_r1 = 0
    counter_r2 += 1
    
  # rotor 3
  if counter_r2 == size :
    r3 = rotate_single_rotor(r3,1)
    counter_r2 = 0

# reflector


def reflector (c,alphabets):
  l=alphabets.find(c)
  reflected_c = alphabets[-(l+1)]
  return reflected_c

# use single rotor
def single_rotor (c,input,output):
  c_index=input.find(c)
  return output[c_index]


# enigma function
def enigma(c,rotors):
  for rotor in rotors :
    c = single_rotor (c, alphabets, rotor)
  
  c= reflector(c,alphabets)
  
  for rotor in reversed(rotors):
    c = single_rotor(c, rotor, alphabets) 
  
  rotate_rotors()
  
  return c
# print (r1)
# print (r2)
# print (r3)
# print (enigma ("a", [r1,r2,r3]))

# text loop
def code_decode (plain):
  cipher = ''
  for c in plain:
    cipher += enigma(c,[r1,r2,r3])
  return cipher


# user input
user_input=input("Enter text to code/decode: ")
print(code_decode(user_input))

# save rotors
f = open('./rotors.enigma','wb')
pickle.dump ((alphabets,r1,r2,r3),f)
f.close ()

