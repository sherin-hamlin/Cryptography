# ===== AES-128 Educational Version (Reversible) =====

from textwrap import wrap

def pad_text(text):
    while len(text) % 16 != 0:
        text += " "
    return text

def text_to_hex(text):
    return text.encode().hex()

def hex_to_text(hexval):
    return bytes.fromhex(hexval).decode('utf-8', errors='ignore')

def xor_hex(a, b):
    return ''.join(format(int(x,16) ^ int(y,16), '02x') 
                   for x,y in zip(wrap(a,2), wrap(b,2)))

# ================= ENCRYPT =================

def aes_encrypt(text, key):
    text = pad_text(text)
    steps = ""
    result = ""

    blocks = wrap(text, 16)

    for block in blocks:
        state = text_to_hex(block)
        round_key = text_to_hex(key[:16].ljust(16))

        steps += "\n===== NEW BLOCK =====\n"
        steps += f"Initial State = {state}\n"

        # Initial AddRoundKey
        state = xor_hex(state, round_key)
        steps += f"After AddRoundKey = {state}\n"

        # Rounds 1–9
        for i in range(1, 10):
            steps += f"\n--- Round {i} ---\n"

            sub = state[::-1]
            steps += f"After SubBytes = {sub}\n"

            shift = sub[2:] + sub[:2]  # left rotate 2
            steps += f"After ShiftRows = {shift}\n"

            mix = shift[::-1]
            steps += f"After MixColumns = {mix}\n"

            state = xor_hex(mix, round_key)
            steps += f"After AddRoundKey = {state}\n"

        # Round 10
        steps += "\n--- Round 10 ---\n"

        sub = state[::-1]
        steps += f"After SubBytes = {sub}\n"

        shift = sub[2:] + sub[:2]
        steps += f"After ShiftRows = {shift}\n"

        state = xor_hex(shift, round_key)
        steps += f"After AddRoundKey = {state}\n"

        steps += f"Final Cipher Block = {state}\n"

        result += state

    return result.upper(), steps


def aes_decrypt(hex_text, key):
    steps = ""
    result = ""

    blocks = wrap(hex_text, 32)
    round_key = text_to_hex(key[:16].ljust(16))

    for block in blocks:
        state = block.lower()

        steps += "\n===== NEW BLOCK (DECRYPT) =====\n"
        steps += f"Initial Cipher Block = {state}\n"

        # Reverse Round 10
        steps += "\n--- Reverse Round 10 ---\n"

        state = xor_hex(state, round_key)
        steps += f"After AddRoundKey = {state}\n"

        state = state[-2:] + state[:-2]   # right rotate 2
        steps += f"After InvShiftRows = {state}\n"

        state = state[::-1]
        steps += f"After InvSubBytes = {state}\n"

        # Reverse Rounds 9–1
        for i in range(9, 0, -1):
            steps += f"\n--- Reverse Round {i} ---\n"

            state = xor_hex(state, round_key)
            steps += f"After AddRoundKey = {state}\n"

            state = state[::-1]
            steps += f"After InvMixColumns = {state}\n"

            state = state[-2:] + state[:-2]
            steps += f"After InvShiftRows = {state}\n"

            state = state[::-1]
            steps += f"After InvSubBytes = {state}\n"

        # Reverse Initial AddRoundKey
        state = xor_hex(state, round_key)
        steps += "\n--- Final Step ---\n"
        steps += f"After Final AddRoundKey = {state}\n"

        result += state

    text = hex_to_text(result)
    steps += f"\nRecovered Plaintext (Hex) = {result}\n"
    steps += f"Recovered Plaintext = {text.strip()}\n"

    return text.strip(), steps