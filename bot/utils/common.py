from random import choice
from string import ascii_uppercase


def gen_refname():
    refname = "".join(choice(ascii_uppercase) for i in range(8))

    return refname