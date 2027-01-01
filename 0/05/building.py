import sys
import string


def count_charact(sentence: str) -> None:
    capital = 0
    lower = 0
    space = 0
    digit = 0
    other = 0
    for c in sentence:
        if c.isnumeric():
            digit += 1
        elif c.isspace():
            space += 1
        elif c.isupper():
            capital += 1
        elif c.islower():
            lower += 1
        elif c in string.punctuation:
            other += 1
    print("The text contains", len(sentence), "characters:")
    print(capital, "upper letters")
    print(lower, "lower letters")
    print(other, "punctuation marks")
    print(space, "spaces")
    print(digit, "digits")


def main():
    try:
        assert len(sys.argv) <= 2, "More than one argument is provided"
        if len(sys.argv) == 2:
            sentence = sys.argv[1]
        else:
            print("What is the text to count?")
            sentence = sys.stdin.readline()
        count_charact(sentence)
    except AssertionError as error:
        print("AssertionError:", error)


if __name__ == "__main__":
    main()
