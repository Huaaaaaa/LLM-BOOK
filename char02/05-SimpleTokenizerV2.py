#引入特殊上下文词元：
# 我们引入了<|unk|>词元来表示那些未出现在训练数据中，因而没有被包含在现有词汇表中的新词和未知词。
# 我们还引入了<|endoftext|>词元来分隔两个不相关的文本来源

import re
class SimpleTokenizerV2:

    def __init__(self, vocab):
        #将词汇表作为类属性存储，以便在encode和decode方法中访问
        self.str_to_int = vocab
        #创建一张逆向词汇表，将词元ID映射回原始文本词元
        self.int_to_str = {i:s for s,i in vocab.items()}
    #encode方法接收文本样本，将其分词为单独的词元，然后再利用词汇表将词元转换为词元ID
    def encode(self, text):
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', text)
                                
        preprocessed = [
            item.strip() for item in preprocessed if item.strip()
        ]

        #用unk词元来替换未知单词
        preprocessed = [item if item in self.str_to_int else "<|unk|>" for item in preprocessed]
        ids = [self.str_to_int[s] for s in preprocessed]
        return ids   
    #decode方法接收一组词元ID，将其转换回文本词元，并将文本词元连接起来，形成自然语言文本
    def decode(self, ids):
        text = " ".join([self.int_to_str[i] for i in ids])
        # Replace spaces before the specified punctuations
        #移除特定标点符号前的空格
        text = re.sub(r'\s+([,.?!"()\'])', r'\1', text)
        return text

#引入特殊上下文词元，构建扩展词汇表
def build_extended_vocab_from_file(file_path="the-verdict.txt", preview_limit=50):
    """读取文本文件，按与 SimpleTokenizerV1 相同的规则分词并构建 token -> id 词汇表。"""
    with open(file_path, "r", encoding="utf-8") as f:
        raw_text = f.read()
    preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
    #原始词元
    preprocessed = [item.strip() for item in preprocessed if item.strip()]
    print("该小说的词元数量:" + str(len(preprocessed))) 
    #原始词汇表
    all_tokens = sorted(list(set(preprocessed)))
    print("去重后的词元数量:" + str(len(all_tokens))) 
    #将这两个特殊词元<unk>和<|endoftext|>添加到词汇表中
    all_tokens.extend(["<|endoftext|>", "<|unk|>"])
    print("更新后的词元数量" + str(len(all_tokens)))
    extended_vocab = {token:integer for integer,token in enumerate(all_tokens)}
    #更新后的词汇表的大小为1132（更新前的词汇表的大小为1130）​
    print("更新后的词汇表大小:" + str(len(extended_vocab)))
    #打印新的词汇表的最后5个条目
    for i, item in enumerate(list(extended_vocab.items())[-5:]):
        print(item)
        if i >= preview_limit:
            break
    return extended_vocab


#构建由两个独立且无关的句子拼接起来的文本
def build_two_text():
    text1 = "Hello, do you like tea?"
    text2 = "In the sunlit terraces of the palace."
    text = " <|endoftext|> ".join((text1, text2))
    print(text)
    return text


#结论：通过对比反词元化后的文本与原始输入文本，可以确认训练数据集，即短篇小说The Verdict，不包含“Hello”和“palace”这两个词。
if __name__ == "__main__":
    text = build_two_text()
    extended_vocab = build_extended_vocab_from_file("the-verdict.txt")
    tokenizer = SimpleTokenizerV2(extended_vocab)
    ids = tokenizer.encode(text)
    #ids:[1131, 5, 355, 1126, 628, 975, 10, 1130, 55, 988, 956, 984, 722, 988, 1131, 7]
    #1131是未知词元，1130是分割符
    print("ids:" + str(ids))

    decoded = tokenizer.decode(ids)
    #decoded:<|unk|>, do you like tea? <|endoftext|> In the sunlit terraces of the <|unk|>.
    #与词元ID保持一致
    print("decoded:" + str(decoded))
  

#总结
# 在不同的大语言模型中，研究人员可能会考虑引入如下这些特殊词元。
# • [BOS]（序列开始）​：标记文本的起点，告知大语言模型一段内容的开始。
# • [EOS]（序列结束）​：位于文本的末尾，类似<|endoftext|>，特别适用于连接多个不相关的文本。例如，在合并两篇不同的维基百科文章（或两本不同的图书）时，[EOS]词元指示一篇文章的结束和下一篇文章的开始。
# • [PAD]（填充）​：当使用批次大小(batch size)大于1的批量数据训练大语言模型时，数据中的文本长度可能不同。为了使所有文本具有相同的长度，较短的文本会通过添加[PAD]词元进行扩展或“填充”​，以匹配批量数据中
