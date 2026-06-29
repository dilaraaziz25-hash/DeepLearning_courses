Deep Learning Notes & Experiments

01_tokenization.py
- Hugging Face transformers
- BERT tokenizer
- Token IDs
- CLS and SEP tokens

Special Tokens:

[CLS] = Classification token
Placed at the beginning of the sequence.
Used by BERT to capture information about the entire sentence.

[SEP] = Separation token
Marks sentence boundaries and separates sentence pairs.

Tokenizer Comparison Notes

bert-base-cased
- Preserves capitalization
- Uses [UNK] for unknown tokens

bert-base-uncased
- Converts text to lowercase
- Different token splits

GPT-family tokenizers
- Better handling of unusual characters
- Fewer unknown tokens

Code-oriented models
- Handle Python keywords and operators efficiently

Observation:
Different models tokenize the same text differently.
Therefore the same prompt can have different token counts depending on the model.

Key Learning:

The same text can produce very different tokenizations
depending on the model.

Different tokenizers:
- preserve capitalization differently
- handle emojis differently
- handle non-English characters differently
- split words differently
- have different vocabulary sizes

Therefore token counts are model-dependent.

Observation on "Qwen/Qwen2-VL-7B-Instruct"
This tokenizer splits CAPITALIZATION into CAPITAL + IZATION, struggles with some Unicode characters, and breaks numbers into individual digits/symbols.

ocab length: 28996
[CLS] English and CA ##PI ##TA ##L ##I ##Z ##AT ##ION [UNK] [UNK] show _ token ##s F ##als ##e None el ##if = = > = else : 

UNK = Unknown token


English  and  CAPITAL IZATION 
 🎵  � � � 
 show _tokens  False  None  elif  ==  >=  else :  two  tabs :"      "  Three  tabs :  "         "
 1 2 . 0 * 5 0 = 6 0 0 
 %                                                            

02_embeddings.py
- Coming soon

