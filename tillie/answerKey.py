import base64

def make_jumbled_string(secret_answer):
    # 1. Convert plaintext to base64 string first
    b64_string = base64.b64encode(secret_answer.encode('utf-8')).decode('utf-8')
    
    # 2. Shift the base64 characters up by 3
    jumbled_text = "".join(chr(ord(c) + 3) for c in b64_string)
    return jumbled_text

secret_answers = '''
James Madison
James Monroe
George Washington
Thomas Jefferson
John Adams
'''

print(f"{'Original Answer':<25} | {'New Jumbled String'}")
print("-" * 65)
for line in secret_answers.strip().split('\n'):
    answer = line.strip()
    if answer:
        print(f"{answer:<25} | {make_jumbled_string(answer)}")