'''password Stength Checker 
What to build
check passward length
check digits, alphabets, symbols
Return strength: Weak / Mediam / strong
Concepts used
String methods
if-else conditions
set for required characters
loop to scan password
Function to evaluate strength'''
def pass_check(password):
    length = len(password)
    has_letter=False
    has_digits=False
    has_symbol=False
    for p in password:
        if p.isalpha():
            has_letter=True
        elif p.isdigit():
            has_digits=True
        else:
            has_symbol=True
    if has_letter==True and has_digits==True and has_symbol==True and len(password)>8:
        return "Strong password"
    elif has_letter==True and has_digits==True and len(password)>6:
        return "Moderate password"
    else:
        return "Weak password"
print(pass_check("rupesh@$"))
print(pass_check("rupesh1$"))
print(pass_check("rupesh%&$1"))
