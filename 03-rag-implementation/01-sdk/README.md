## `langchain/textsplitters`
1. Text structure-based : `RecursiveCharacterTextSplitter`

```py
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=90,
    chunk_overlap=10,
    length_function=len,
    is_separator_regex=False,
)
```

- chunk_size: The maximum size of a chunk, where size is determined by the `length_function`.
- length_function: Function determining the chunk size.
- is_separator_regex: Whether the separator list (defaulting to ["\n\n", "\n", " ", ""]) should be interpreted as regex.

2. Length-based : `CharacterTextSplitter`
- Token-based
- Character-based

```
pip install tiktoken
```

> tiktoken is a fast BPE tokenizer created by OpenAI.

```py
from langchain_text_splitters import CharacterTextSplitter

text_splitter = CharacterTextSplitter.from_tiktoken_encoder(
    encoding_name="cl100k_base", chunk_size=100, chunk_overlap=0
)
texts = text_splitter.split_text(document)
```

3. Embeedding using openai




