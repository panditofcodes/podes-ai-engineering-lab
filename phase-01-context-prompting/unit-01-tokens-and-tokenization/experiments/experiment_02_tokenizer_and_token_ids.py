import tiktoken


def analyze_tokenizer(text: str):

    # Step 1: Load tokenizer
    encoding = tiktoken.get_encoding("o200k_base")

    # Step 2: Convert text into token IDs
    token_ids = encoding.encode(text)

    # Step 3: Decode token IDs into individual pieces
    token_pieces = [encoding.decode([token_id]) for token_id in token_ids]

    # Step 4: Decode all IDs back into original text
    decoded_text = encoding.decode(token_ids)

    # Display results
    print("\nOriginal Text:", text)

    print("\nToken Pieces:")
    print(token_pieces)

    print("\nToken IDs:")
    print(token_ids)

    print("\nToken Count:")
    print(len(token_ids))

    print("\nDecoded Text:")
    print(decoded_text)

    print("\nOriginal and Decoded Text Match:")
    print(text == decoded_text)


if __name__ == "__main__":

    examples = [
        "Hello world",
        "I love Python",
        "Artificial Intelligence",
        "I am learning AI Engineering",
        "Hello, how are you?",
    ]

    for example in examples:
        analyze_tokenizer(example)
