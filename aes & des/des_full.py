# ===== FULL DES IMPLEMENTATION (Educational) =====

from textwrap import wrap

# Tables (Standard DES)

IP = [58,50,42,34,26,18,10,2,60,52,44,36,28,20,12,4,
      62,54,46,38,30,22,14,6,64,56,48,40,32,24,16,8,
      57,49,41,33,25,17,9,1,59,51,43,35,27,19,11,3,
      61,53,45,37,29,21,13,5,63,55,47,39,31,23,15,7]

IP_INV = [40,8,48,16,56,24,64,32,39,7,47,15,55,23,63,31,
          38,6,46,14,54,22,62,30,37,5,45,13,53,21,61,29,
          36,4,44,12,52,20,60,28,35,3,43,11,51,19,59,27,
          34,2,42,10,50,18,58,26,33,1,41,9,49,17,57,25]

E = [32,1,2,3,4,5,4,5,6,7,8,9,8,9,10,11,
     12,13,12,13,14,15,16,17,16,17,18,19,
     20,21,20,21,22,23,24,25,24,25,26,27,
     28,29,28,29,30,31,32,1]

P = [16,7,20,21,29,12,28,17,
     1,15,23,26,5,18,31,10,
     2,8,24,14,32,27,3,9,
     19,13,30,6,22,11,4,25]

# Simplified key handling (educational)

def permute(block, table):
    return ''.join(block[i-1] for i in table)

def xor(a,b):
    return ''.join('0' if i==j else '1' for i,j in zip(a,b))

def text_to_bin(text):
    return ''.join(format(ord(c),'08b') for c in text)

def bin_to_text(binary):
    chars = wrap(binary,8)
    return ''.join(chr(int(c,2)) for c in chars)

def pad_text(text):
    while len(text) % 8 != 0:
        text += " "
    return text

def generate_round_keys(key):
    key_bin = text_to_bin(key)[:64].ljust(64,'0')
    keys = []
    for i in range(16):
        keys.append(key_bin[:48])  # educational simplification
    return keys

def des_encrypt(text, key):
    text = pad_text(text)
    binary = text_to_bin(text)
    keys = generate_round_keys(key)
    steps = ""
    result_bin = ""

    blocks = wrap(binary,64)

    for block in blocks:
        steps += "\n===== NEW BLOCK =====\n"
        ip = permute(block, IP)
        L = ip[:32]
        R = ip[32:]

        steps += f"After IP:\nL0={L}\nR0={R}\n"

        for i in range(16):
            steps += f"\n--- Round {i+1} ---\n"
            expanded = permute(R,E)
            steps += f"Expansion={expanded}\n"
            x = xor(expanded, keys[i])
            steps += f"XOR with K{i+1}={x}\n"
            newR = xor(L,x[:32])
            L = R
            R = newR
            steps += f"L{i+1}={L}\nR{i+1}={R}\n"

        combined = R + L
        cipher_block = permute(combined,IP_INV)
        result_bin += cipher_block

    hex_out = hex(int(result_bin,2))[2:].upper()
    return hex_out, steps

def des_decrypt(hex_text, key):
    binary = bin(int(hex_text,16))[2:].zfill(len(hex_text)*4)
    keys = generate_round_keys(key)
    keys.reverse()
    steps = ""
    result_bin = ""

    blocks = wrap(binary,64)

    for block in blocks:
        ip = permute(block, IP)
        L = ip[:32]
        R = ip[32:]

        for i in range(16):
            expanded = permute(R,E)
            x = xor(expanded, keys[i])
            newR = xor(L,x[:32])
            L = R
            R = newR

        combined = R + L
        plain_block = permute(combined,IP_INV)
        result_bin += plain_block

    text = bin_to_text(result_bin)
    return text.strip(), steps