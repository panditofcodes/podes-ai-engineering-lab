import tiktoken


def analyze_text(text: str) -> None:
    encoding = tiktoken.get_encoding("o200k_base")

    character_count = len(text)
    word_count = len(text.split())
    token_ids = encoding.encode(text)
    token_count = len(token_ids)
    token_pieces = [encoding.decode([token_id]) for token_id in token_ids]

    print(f"\nText: {text}")
    print(f"Characters: {character_count}")
    print(f"Words: {word_count}")
    print(f"Tokens: {token_count}")
    print("Token pieces:", token_pieces)
    print("Token IDs:", token_ids)


if __name__ == "__main__":
    examples = [
        "Hello world",
        "Artificial Intelligence",
        "ChatGPT is changing software engineering.",
        "I am building AI applications using Python.",
        "Tokenization is interesting!",
        "AI",
        "AI AI AI",
        "ArtificialIntelligence",
        "Artificial Intelligence",
        "artificial intelligence",
        "Hello, world!",
        "Hello world",
        "Piyush is learning Artificial Intellingense",
        "Hello",
        "Hello!",
        "hello",
        "HELLO",
        "HelloHello",
        "Hello Hello",
        "Hello123",
        "123Hello",
    ]

    for example in examples:
        analyze_text(example)
