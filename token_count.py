
import tiktoken

encoding = tiktoken.get_encoding("o200k_base")

def count_tokens(messages):
    total_tokens = 0

    for message in messages:
        content = message["content"]

        tokens = encoding.encode(content)

        total_tokens += len(tokens)

    return total_tokens


messages = [
    {
        "role": "system",
        "content": "Explain everything in simple English."
    },
    {
        "role": "user",
        "content": "What is Python?"
    },
    {
        "role": "assistant",
        "content": "Python is a programming language."
    }
]

total = count_tokens(messages)

print("Total conversation tokens:", total)
