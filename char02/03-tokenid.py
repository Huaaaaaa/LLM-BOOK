#生成the-verdict.txt的词元ID
import re
#第一步：分割，对文本进行分词
with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()
preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
preprocessed = [item.strip() for item in preprocessed if item.strip()]
print("该小说的词元数量:"+str(len(preprocessed)))

#第二步：去重，将唯一的词元聚合到一张汇总表中
all_words = sorted(set(preprocessed))
vocab_size = len(all_words)
print("词汇表大小:"+str(vocab_size))

#第三步：创建词汇表，并打印该词汇表的前51个条目作为示例
vocab = {token:integer for integer,token in enumerate(all_words)}
for i, item in enumerate(vocab.items()):
    print(item)
    if i >= 50:
        break


#第四步：使用这张词汇表，将新文本转换为词元ID
text = "I HAD always thought Jack Gisburn rather a cheap genius--though a good fellow enough--so it was no great surprise to me to hear that, in the height of his glory, he had dropped his painting, married a rich widow, and established himself in a villa on the Riviera."
tokens = re.split(r'([,.:;?_!"()\']|--|\s)', text)
tokens = [item.strip() for item in tokens if item.strip()]
token_ids = [vocab[token] for token in tokens if token in vocab]
print("token_ids:"+str(token_ids))


#第五步：将词元ID转换为词元，为此需要创建一张逆向词汇表
inv_vocab = {integer:token for token,integer in vocab.items()}  
tokens = [inv_vocab[id] for id in token_ids]
print("tokens:"+str(tokens))