# 对话记忆本（Cursor）

## BPE 与本书 tokenizer 对比（2026-04-23）

- **BPE（Byte Pair Encoding）**：从最小符号（字符或 UTF-8 字节）出发，在语料上反复合并**出现次数最多的相邻符号对**，直到达到目标词表规模；高频片段合并为一个 token，低频词被拆成多个子词。
- **推理时**：`encode` 只做查表/按已学到的 merge 规则切分，不再现场训练 BPE；`decode` 将 id 序列还原为文本。
- **字节级 BPE（GPT-2 / tiktoken）**：基础单元为字节（256 种），再在其上做 BPE，任意 Unicode 都可编码，罕见字符通常占更多 token。`tiktoken` 用 Rust 实现，性能好。
- **GPT-2 词表**：总量 **50257**；`<|endoftext|>` 对应较大 id（书中示例为 **50256**，即「最大」那一档 special）。`tiktoken.get_encoding("gpt2")` 获取编码器。
- **与 `SimpleTokenizerV2` 区别**（见 `char02/05-SimpleTokenizerV2.py`）：正则切词 + **整段必须在词表**，否则 `<|unk|>`；词表来自语料去重片段（书中约千级），**不是** BPE；生词会整段丢失为 unk。
- **与 `tiktoken` 区别**（见 `char02/06-tiktoken.py`）：生词（如 `someunknownPlace`）拆成**已学过的子词**，一般**不需要** `<|unk|>`；特殊串需在 `encode(..., allowed_special={...})` 中声明才按词元处理。
