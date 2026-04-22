from importlib.metadata import version
import tiktoken
#什么是ticktoken?由于BPE的实现相对复杂，因此我们将使用现有的Python开源库tiktoken，它基于Rust的源代码非常高效地实现了BPE算法。
print("tiktoken version:", version("tiktoken"))

#实例化tiktoken中的BPE分词器:这个分词器与前面通过encode方法实现的SimpleTokenizerV2用法相似
tokenizer = tiktoken.get_encoding("gpt2")

text = (
    "Hello, do you like tea? <|endoftext|> In the sunlit terraces of someunknownPlace."
)
integers = tokenizer.encode(text, allowed_special={"<|endoftext|>"})
#[15496, 11, 466, 345, 588, 8887, 30, 220, 50256, 554, 262, 4252, 18250, 8812, 2114, 286, 617, 34680, 27271, 13]
print(integers)

words = tokenizer.decode(integers)
#Hello, do you like tea? <|endoftext|> In the sunlit terraces of someunknownPlace.
print(words)

#结果分析：
#第一，<|endoftext|>词元被分配了一个较大的词元ID，即50256。事实上，用于训练GPT-2、GPT-3和ChatGPT中使用的原始模型的BPE分词器的词汇总量为50 257，
#这意味着<|endoftext|>被分配了最大的词元ID。

#第二，BPE分词器可以正确地编码和解码未知单词，比如“someunknownPlace”​。BPE分词器是如何做到在不使用<|unk|>词元的前提下处理任何未知词汇的呢？
#BPE算法的原理是将不在预定义词汇表中的单词分解为更小的子词单元甚至单个字符，从而能够处理词汇表之外的单词


#练习
practice_text = "Akwirw ier"
token_ids = tokenizer.encode(practice_text, allowed_special={"<|endoftext|>"})
#token_ids=[33901, 86, 343, 86, 220, 959]
print("token_ids="+str(token_ids))

tokens = tokenizer.decode(token_ids)
#tokens=Akwirw ier
print("tokens="+tokens)