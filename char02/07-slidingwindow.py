from importlib.metadata import version
from multiprocessing import context
import tiktoken

with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

#第一步：使用BPE进行分词
tokenizer = tiktoken.get_encoding("gpt2")
enc_text = tokenizer.encode(raw_text)
print(len(enc_text))

#第二步：打印前50个词元（为了移除看是什么）
print(enc_text[:50])
first_50_tokens_text = tokenizer.decode(enc_text[:50])
print("前50个词元为："+first_50_tokens_text)

#第三步：移除前50个词元
enc_sample = enc_text[50:]

#第四步：创建下一个单词预测任务的输入——目标对：定义变量x和y，变量x用于存储输入的词元，变量y则用于存储由x的每个输入词元右移一个位置所得的目标词元：
context_size = 4
# 打印第51~54个词元
print(enc_text[50:54])
tokens_51_54 = tokenizer.decode(enc_text[50:54])
# and established himself in
print("第51~54个词元为："+tokens_51_54)

#x存储输入的词元
x = enc_sample[:context_size]
#y存储由x的每个输入词元右移一个位置所得的目标词元
y = enc_sample[1:context_size+1]
print(f"x: {x}")
print(f"y:      {y}")

#输出如下：
#x: [290, 4920, 2241, 287]
#y:      [4920, 2241, 287, 257]

#第五步：创建文本的下一个单词预测任务（创建用于大语言模型训练的输入——输出对）
for i in range(1, context_size+1):
    context = enc_sample[:i]
    desired = enc_sample[i]
    print(context, "---->", desired)
    # 输出如下：
    # [290] ----> 4920
    # [290, 4920] ----> 2241
    # [290, 4920, 2241] ----> 287
    # [290, 4920, 2241, 287] ----> 257
    # 箭头(---->)左侧的内容表示大语言模型接收的输入，箭头右侧的词元ID则代表大语言模型应该预测的目标词元ID。


#第六步：将词元转换回文本
for i in range(1, context_size+1):
    context = enc_sample[:i]
    desired = enc_sample[i]
    print(tokenizer.decode(context), "---->", tokenizer.decode([desired]))
    #输出如下（与第四步打印的51~54个词元一致）
    # and ---->  established
    # and established ---->  himself
    # and established himself ---->  in
    # and established himself in ---->  a