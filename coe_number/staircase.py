def staircase(n, display):
    if not (0 < n <= 30):
        return "Out of range"
    res = ""
    for i in range(1, n + 1):
        res += " " * (n - i) + display * i + ("\n" if i < n else "")
    return res