import tiktoken


tokenizer = tiktoken.get_encoding("gpt2")
# The usage of this tokenizer is similar to the SimpleTokenizerV2 we implemented previously
# via an encode method:
text = (
    "Hello, do you like tea? <|endoftext|> In the sunlit terraces"
    "of someunknownPlace."
)
integers = tokenizer.encode(text, allowed_special={"<|endoftext|>"})
print(f"total integers={len(integers)}")
print(f"{integers=}")

strings = tokenizer.decode(integers)
print(f"total strings={len(strings)}")
print(";;;".join(strings))
print(strings)