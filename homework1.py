secret = input("enter a secret string: ")
text = input("enter your text: ")

if(len(text) >= len(secret)):
    encrypted_text =""
    for i in range(0,len(text)):
        new_char = chr(ord(secret[i%(len(secret))]) + ord(text[i]))
        encrypted_text += str(new_char)
    print(f"encrypted text: {encrypted_text}")
else:
    print("text should be same or longer size than secret")