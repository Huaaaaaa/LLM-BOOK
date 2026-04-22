import re

#输入1
text1 = "Hello, world. This, is a test."
#用空格进行分割
#这种简单的分词方法能够将文本分割为单独的单词。但问题在于，一些单词仍然与标点符号相连，而我们希望这些标点符号作为单独的列表项
result1 = re.split(r'(\s)', text1)
#输出：'Hello,', ' ', 'world.', ' ', 'This,', ' ', 'is', ' ', 'a', ' ', 'test.']
print("result1:"+str(result1))
#空白字符(\s)、逗号和句号([,.])作为分隔符
#这种方法将标点符号与单词分开，但列表中仍然包含空白字符
result2 = re.split(r'([,.]|\s)', text1)
#输出：['Hello', ',', '', ' ', 'world', '.', '', ' ', 'This', ',', '', ' ', 'is', ' ', 'a', ' ', 'test', '.', '']
print("result2:"+str(result2))
#通过以下方法安全地删除这些冗余字符：
#在开发简易分词器时，是将空白字符单独编码还是直接移除，取决于具体的应用场景和需求。移除空白字符可以减轻内存和计算的负担。然而，如果训练的模型需要对文本的精确结构保持敏感，那么保留空白字符就显得尤为重要
result3 = [item for item in result2 if item.strip()]
#输出：['Hello', ',', 'world', '.', 'This', ',', 'is', 'a', 'test', '.']
print("result3:"+str(result3))

#输入2
text2 = "Hello, world. Is this-- a test?"
t2_result1 = re.split(r'([,.:;?_!"()\']|--|\s)', text2)
t2_result2 = [item.strip() for item in t2_result1 if item.strip()]
#输出：['Hello', ',', 'world', '.', 'Is', 'this', '--', 'a', 'test', '?']
print("t2_result2:"+str(t2_result2))


#输入3：将分词方式应用于短篇小说the-verdict.txt
with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()
preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
preprocessed = [item.strip() for item in preprocessed if item.strip()]
#输出该小说的词元数量：4690
print("该小说的词元数量:"+str(len(preprocessed)))
#输出该小说的前30个词元：
#['I', 'HAD', 'always', 'thought', 'Jack', 'Gisburn', 'rather', 'a', 'cheap', 'genius', '--', 'though', 'a', 'good', 'fellow', 'enough', '--', 'so', 'it', 'was', 'no', 'great', 'surprise', 'to', 'me', 'to', 'hear', 'that', ',', 'in']
print("该小说的前30个词元:"+str(preprocessed[:30]))
#输出该小说的后30个词元：
#['since', 'Grindle', "'", 's', 'doing', 'it', 'for', 'me', '!', 'The', 'Strouds', 'stand', 'alone', ',', 'and', 'happen', 'once', '--', 'but', 'there', "'", 's', 'no', 'exterminating', 'our', 'kind', 'of', 'art', '.', '"']
print("该小说的后30个词元:"+str(preprocessed[-30:]))