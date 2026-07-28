# 注意力机制发展综述（测试文档）

## 2.1 传统注意力机制

注意力机制最早由 Bahdanau et al. (2014) 在 Seq2Seq 模型中提出，用于解决编码器-解码器结构中的长距离依赖问题。Luong et al. (2015) 进一步改进了注意力机制，提出了全局注意力和局部注意力两种变体。这些工作为后续的注意力机制发展奠定了基础。

## 2.2 Transformer架构

Transformer 架构由 Vaswani et al. (2017) 提出，完全基于注意力机制，摒弃了传统的循环和卷积结构。Transformer 通过多头注意力和位置编码实现了并行计算，大大提高了训练效率。该架构在机器翻译任务上取得了优异效果，并在后续的研究中被广泛应用于各种NLP任务。

## 2.3 BERT预训练模型

BERT (Bidirectional Encoder Representations from Transformers) 由 Devlin et al. (2018) 提出，是基于Transformer架构的预训练模型。BERT 使用掩码语言模型和下一句预测两种预训练任务，在大规模文本上预训练后可以应用于各种下游任务。BERT 在多项NLP任务上取得了state-of-the-art的效果。

BERT 的预训练方法包括两种主要的预训练任务：掩码语言模型（Masked Language Model, MLM）和下一句预测（Next Sentence Prediction, NSP）。MLM 随机掩盖输入文本中的部分token，要求模型预测这些被掩盖的token；NSP 则要求模型判断两个句子是否是连续的。

通过预训练-微调的范式，BERT在各种NLP任务上取得了显著的效果提升，包括文本分类、命名实体识别、问答系统等。

## 参考文献

- Bahdanau, D., Cho, K., & Bengio, Y. (2014). Neural machine translation by jointly learning to align and translate. arXiv preprint arXiv:1409.0473.
- Luong, M. T., Pham, H., & Manning, C. D. (2015). Effective approaches to attention-based neural machine translation. arXiv preprint arXiv:1508.04025.
- Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., ... & Polosukhin, I. (2017). Attention is all you need. Advances in neural information processing systems, 30.
- Devlin, J., Chang, M. W., Lee, K., & Toutanova, K. (2018). Bert: Pre-training of deep bidirectional transformers for language understanding. arXiv preprint arXiv:1810.04805.
