def fetch_string_from_db(record_id):
    pass

def funnyString(s):
    r = s[::-1]
    for i in range(1, len(s)):
        if abs(ord(s[i]) - ord(s[i-1])) != abs(ord(r[i]) - ord(r[i-1])):
            return "Not Funny"
    return "Funny"

def process_funny_string_record(record_id):
    s = fetch_string_from_db(record_id)
    return funnyString(s)