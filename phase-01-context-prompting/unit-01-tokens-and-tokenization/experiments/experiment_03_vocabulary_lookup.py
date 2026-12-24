import tiktoken

encoding = tiktoken.get_encoding("o200k_base")

text = "Hello world"

token_ids = encoding.encode(text)

print("Original text:", text)

print("\nToken-to-ID mapping:")

for token_id in token_ids:

    token_piece = encoding.decode([token_id])

    print(f"Token: {token_piece!r} | ID: {token_id}")