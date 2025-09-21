import itertools
import string

def brute_force(password_to_crack, max_length=4):
    chars = string.ascii_lowercase  # a-z
    attempts = 0

    for length in range(1, max_length + 1):
        for guess in itertools.product(chars, repeat=length):
            attempts += 1
            guess_str = ''.join(guess)
            print(f"Trying: {guess_str}")
            if guess_str == password_to_crack:
                print(f"Password cracked: {guess_str} in {attempts} attempts!")
                return guess_str
    print("Password not found.")
    return None
