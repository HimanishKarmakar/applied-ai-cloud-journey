import re # import regular expressions library

email = input("enter e-mail: ").strip()

def regex_checkv1():
    if re.search('.+@.+.com', email): # similar could be achieved with ..*@..*.com, regex uses finite state machine (non-deterministic finite automaton).
        print('Valid')
    else:
        print('Invalid Email')

def regex_checkv2():
    if re.search(r'^.+@.+\.com$', email): # r treats it as raw string, \. specify '.' instead of any chara in regex.
        print('Valid') 
    else:
        print('Invalid Email')

def regex_checkv3():
    if re.search(r'^[^@]+@[^@]+\.com$', email): # [^@]+ meaning one or more of any chara except @.
        print('Valid') 
    else:
        print('Invalid Email')

def regex_checkv4():
    if re.search(r'^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.com$', email): # [a-zA-Z0-9_] is alphanumeric set of characters alongside _.
        print('Valid') 
    else:
        print('Invalid Email')

def regex_checkv5():
    if re.search(r'^\w+@\w+\.(com|edu|gov|net|org)$', email, re.IGNORECASE): # \w is word, we can use it instead of [a-zA-Z0-9_] in regex.
        print('Valid') 
    else:
        print('Invalid Email')

def regex_checkv6():
    if re.search(r'^\w+@(\w+\.)?\w+\.(com|edu|gov|net|org|in)$', email, re.IGNORECASE): # (\w+\.)? specifies for 0 or 1 repetition (once or not at all).
        print('Valid') 
    else:
        print('Invalid Email')

def split_check():
    username, domain = email.split('@')

    if username and domain.endswith('.com'):
        print('Valid')
    else:
        print('Invalid Email')

# split_check()
# regex_checkv1()
# regex_checkv2()
# regex_checkv3()
# regex_checkv4()
#regex_checkv5()
regex_checkv6()
