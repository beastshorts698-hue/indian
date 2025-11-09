def naive_search(t, p):
    n = len(t)
    m = len(p)
    found = False

    for i in range(n - m + 1):
        if t[i:i + m] == p:
            print("Pattern found at index", i)
            found = True

    if not found:
        print("Pattern not found in the text.")


# Input from user
text = input("Enter text: ")
pattern = input("Enter pattern: ")
naive_search(text, pattern)
