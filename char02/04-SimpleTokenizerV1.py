#分词器类。
# 此类包含一个用于将文本分词的encode方法，并通过词汇表将字符串映射到整数，以生成词元ID
# 一个decode方法，执行从整数到字符串的反向映射，将词元ID还原回文本。
import re
class SimpleTokenizerV1:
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
        ids = [self.str_to_int[s] for s in preprocessed]
        return ids   
    #decode方法接收一组词元ID，将其转换回文本词元，并将文本词元连接起来，形成自然语言文本
    def decode(self, ids):
        text = " ".join([self.int_to_str[i] for i in ids])
        # Replace spaces before the specified punctuations
        #移除特定标点符号前的空格
        text = re.sub(r'\s+([,.?!"()\'])', r'\1', text)
        return text


def build_vocab_from_file(file_path="the-verdict.txt", preview_limit=50):
    """读取文本文件，按与 SimpleTokenizerV1 相同的规则分词并构建 token -> id 词汇表。"""
    with open(file_path, "r", encoding="utf-8") as f:
        raw_text = f.read()
    preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
    preprocessed = [item.strip() for item in preprocessed if item.strip()]
    print("该小说的词元数量:" + str(len(preprocessed)))
    all_words = sorted(set(preprocessed))
    print("去重后的词元数量:" + str(len(all_words)))
    vocab = {token: integer for integer, token in enumerate(all_words)}
    print("词汇表大小:" + str(len(vocab)))
    for i, item in enumerate(vocab.items()):
        print(item)
        if i >= preview_limit:
            break
    return vocab


if __name__ == "__main__":
    vocab = build_vocab_from_file("the-verdict.txt")
    tokenizer = SimpleTokenizerV1(vocab)
    text = """"It's the last he painted, you know,"
       Mrs. Gisburn said with pardonable pride."""
    print("text:" + str(text))
    ids = tokenizer.encode(text)
    print("ids:" + str(ids))
    decoded = tokenizer.decode(ids)
    print("decoded:" + str(decoded))

    #将分词器应用于训练集之外的新样本
    new_text = "Hello, do you like tea?"
    print("new_text:" + str(new_text))
    #执行报错：KeyError: 'Hello'，因为Hello这个单词并未在the-verdict.txt中出现，因此没有被收录到词汇表中
    # 这一现象凸显了在处理大语言模型时，使用规模更大且更多样化的训练集来扩展词汇表的必要性。
    new_ids = tokenizer.encode(new_text)
    print("new_ids:" + str(new_ids))