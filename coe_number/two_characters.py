def fetch_raw_string(record_id):
    pass

def alternate(s):
    chars = list(set(s)) 
    max_len = 0
    
    for i in range(len(chars)):
        for j in range(i + 1, len(chars)):
            char1, char2 = chars[i], chars[j]
            
            filtered = [c for c in s if c == char1 or c == char2]
            
            is_valid = True
            for k in range(1, len(filtered)):
                if filtered[k] == filtered[k-1]:
                    is_valid = False
                    break

            if is_valid:
                max_len = max(max_len, len(filtered))
                
    return max_len

def process_two_characters(record_id):
    s = fetch_raw_string(record_id)
    return alternate(s)