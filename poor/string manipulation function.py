1.
def reverse_string(s):
    return s[::-1]

print(reverse_string("hat"))


2.
def uppercase_string(s):
    return s.upper()

print(uppercase_string("aeroplane"))

3.
def lowercase_string(s):
    return s.lower()

print(lowercase_string("scientist"))

4.
def capitalize_string(s):
    return s.capitalize()

print(capitalize_string("organism"))

5.
def length_of_string(s):
    return len(s)

print(length_of_string("doctor"))

6.
def split_into_chars(s):
    return list(s)

print(split_into_chars("directly"))

7.
def replace_char(s, old, new):
    return s.replace(old, new)

print(replace_char("director", "i", "a"))

8.
def count_char(s, char):
    return s.count(char)

print(count_char("remote", "i"))

9.
def is_palindrome(s):
    return s == s[::-1]

print(is_palindrome("micro"))

10.
def concatenate_strings(s, addition):
    return s + addition

print(concatenate_strings("right", " now"))  
