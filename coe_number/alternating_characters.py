def fetch_string_from_api(record_id):
    pass

def alternatingCharacters(s):
    deletions = 0
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            deletions += 1
    return deletions

def process_alternating_record(record_id):
    s = fetch_string_from_api(record_id)
    return alternatingCharacters(s)