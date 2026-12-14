alice=open(r"D:\quatum-Computer\quantum_cft_hackton\question1\alice.csv",'r')
next(alice)
i_d=[]
bit=[]
basis=[]
for line in alice:
    line=line.strip().split(",")
    i_d.append(line[0])
    bit.append(line[1])
    basis.append(line[2])

    
bob=open(r"D:\quatum-Computer\quantum_cft_hackton\question1\bob.csv","r")
next(bob)
i_d1=[]
bit1=[]
basis1=[]
for l in bob:
    l=l.strip().split(",")
    i_d1.append(l[0])
    basis1.append(l[1])
    bit1.append(l[2])

result=[]
for x in range(512):
    if (basis[x]==basis1[x]):
        result.append(x)
    else:
        continue

final=[]
for i in result:
    final.append(bit[i])

print(final)

length1=len(final)
print(length1)

byte_strings = [''.join(final[i:i+8]) for i in range(0, len(final), 8)]

print(byte_strings)
new_len=len(byte_strings)
print(new_len)

with open(r"D:\quatum-Computer\quantum_cft_hackton\question1\message.hex", 'r') as f:
    hex_str = f.read().strip()

ciphertext = bytes.fromhex(hex_str)
key_bytes = [int(b, 2) for b in byte_strings if len(b) == 8]
text = bytes(c ^ k for c, k in zip(ciphertext, key_bytes)).decode("utf-8")
print(text)


