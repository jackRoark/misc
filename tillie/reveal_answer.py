import base64

def reveal_answer(jumbled_string):
    try:
        # 1. Reverse the character shift (-3) to get the clean Base64 string
        b64_string = "".join(chr(ord(c) - 3) for c in jumbled_string)
        
        # 2. Decode the Base64 string back to original text
        original_text = base64.b64decode(b64_string.encode('utf-8')).decode('utf-8')
        
        print(f"The answer is: {original_text}")
    except Exception:
        print("Invalid jumbled string. Make sure you copied it exactly!")

# Example test:
reveal_answer("VpIw][PjWZInd[Qyej@@")  # Outputs: James Madison