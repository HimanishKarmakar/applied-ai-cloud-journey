import re

def regex_extractv1():
    url = input("Enter url: ").strip()
    username = re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)
    print("Username:", username)

def regex_extractv2():
    url = input("Enter url: ").strip()
    if matches := re.search(r"^(https?://)?(?:www\.)?twitter\.com/([a-z0-9_]+)", url, re.IGNORECASE): # if somone enters wrong url, it won't print anything eg. www.google.com etc.
        print(f"Username: {matches.group(1)}")


def naive_extract():
    url = input("Enter url: ").strip()
    # username = url.replace("https://twitter.com/", "")
    username = url.removeprefix("https://twitter.com/", "")
    print("Username:", username)

#naive_extract()
#regex_extractv1()
regex_extractv2()