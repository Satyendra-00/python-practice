"""Check whether a post mentions Harry as a complete word."""

import re


def mentions_harry(post):
    return re.search(r"\bharry\b", post, flags=re.IGNORECASE) is not None


def main():
    post = input("Enter your post: ")
    if mentions_harry(post):
        print("This post is about harry")
    else:
        print("This post is not about harry")


if __name__ == "__main__":
    main()
