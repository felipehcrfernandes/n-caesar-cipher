import string

def encode_caesar(message : string, n: int) -> string:
    message = message.lower()
    letters = list(string.ascii_lowercase)
    encoded = []
    for l in message:
        inew = (letters.index(l) + n) if (letters.index(l) + n) < 26 else (letters.index(l) + n)  - 26
        encoded.append(letters[inew])
    return ",".join(encoded).replace(",","")

def  decode_caesar(message: string, n: int) -> string:
    message = message.lower()
    letters = list(string.ascii_lowercase)
    decoded = []
    for l in message:
        inew =  (letters.index(l) - n) if (letters.index(l) - n) >= 0 else (letters.index(l) - n)  + 26
        decoded.append(letters[inew])
    return ",".join(decoded).replace(",","")

