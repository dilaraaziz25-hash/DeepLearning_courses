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

101 = [CLS]
102 = [SEP]

where:

* [CLS] = “start of sequence”
* [SEP] = “end of sequence”

"""





