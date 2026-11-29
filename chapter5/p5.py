"""Collect four people's preferred programming languages."""

languages = {}
for _ in range(4):
    name = input("Enter your name: ").strip()
    language = input("Enter your language: ").strip()
    languages[name] = language

print(languages)
