def encrypt(text,key):
    result =""
    for char in text:
        new_num = ord(char) + key 
        result = result + chr(new_num)
    return result.encode().hex()


def decrypt(hex_text,key):
    text = bytes.fromhex(hex_text).decode()


    result = ""
    for char in text:
        new_num = ord(char)-key
        result = result + chr(new_num)
    return result

user_input = input("what do you want to encode")
my_key = 5

secret_hex = encrypt(user_input, my_key)

print("your encode is", secret_hex)
original = decrypt(secret_hex , my_key)
print("your original is ", original)
