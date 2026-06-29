# source .venv/bin/activate
# pip install transformers OR pip install -U transformers
from transformers import AutoTokenizer
sentence = "Hello, Sweetie!"
tokenizer = AutoTokenizer.from_pretrained("bert-base-cased")
tokens = tokenizer.tokenize(sentence)
print("Tokens:", tokens)
token_ids = tokenizer(sentence).input_ids
print("Token IDs:", token_ids)
tokens = tokenizer.convert_ids_to_tokens(token_ids)
print("Tokens:", tokens)

"""
It’s a specific BERT model.

* bert = the model family
* base = medium-sized version
* cased = preserves uppercase and lowercase

Apple
apple


3 words:     Hello, Sweetie ! 
5 tokens: ['Hello', ',', 'Sweet', '##ie', '!']
7 IDs:  [101, 8667, 117, 7643, 1663, 106, 102]



Notice there are 7 IDs but only 5 tokens before.

That’s because BERT automatically added two special tokens:

101 = [CLS] (Classification token)
102 = [SEP] (Seperator token)

where:

* [CLS] = “start of sequence”
* [SEP] = “end of sequence”

"""

# A list of colors in RGB for representing the tokens
colors = [
    '102;194;165', '252;141;98', '141;160;203',
    '231;138;195', '166;216;84', '255;217;47'
]

def show_tokens(sentence: str, tokenizer_name: str):
    """ Show the tokens each separated by a different color """

    # Load the tokenizer and tokenize the input
    tokenizer = AutoTokenizer.from_pretrained(tokenizer_name)
    token_ids = tokenizer(sentence).input_ids

    # Extract vocabulary length
    print(f"Vocab length: {len(tokenizer)}")

    # Print a colored list of tokens
    for idx, t in enumerate(token_ids):
        print(
            f'\x1b[0;30;48;2;{colors[idx % len(colors)]}m' +
            tokenizer.decode(t) +
            '\x1b[0m',
            end=' '
        )

text = """
English and CAPITALIZATION
🎵 鸟
show_tokens False None elif == >= else: two tabs:"    " Three tabs: "       "
12.0*50=600
"""

# bert-base-cased
show_tokens(text, "bert-base-cased")

# Optional - bert-base-uncased
show_tokens(text, "bert-base-uncased")

# GPT-4
show_tokens(text, "Xenova/gpt-4")

# gpt2
show_tokens(text, "gpt2")

# Flan-T5-small
show_tokens(text, "google/flan-t5-small")

# Starcoder 2 - 15B
show_tokens(text, "bigcode/starcoder2-15b")

# Phi-3
show_tokens(text, "microsoft/Phi-3-mini-4k-instruct")

# Qwen2 - Vision-Language Model
show_tokens(text, "Qwen/Qwen2-VL-7B-Instruct")




