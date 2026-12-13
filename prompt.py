import requests
from urllib.parse import quote

print("Hello my name is Hamida, Marry Christmas!")

print("Ask the AI anything. Type 'quit' to stop.\n")

while True:
    question = input("you:")

    response = requests.get("https://text.pollinations.ai/" + quote(question))

    print("ai:",response.text)
    print()