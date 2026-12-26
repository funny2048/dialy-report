# 知识地图

掌握状态根据显式反馈更新。

<!-- 2026-12-26-缩放点积注意力.md -->
- 大模型底层 / 缩放点积注意力，已生成，待检验。概念 缩放点积注意力（Scaled Dot-Product Attention）, 自注意力（Self-Attention）, 多头注意力（Multi-Head Attention）, 位置编码（Positional Encoding）, 因果掩码（Causal Masking）。前置 向量点积与矩阵乘法, Softmax 概率归一化函数, 基础序列建模概念（RNN 与 Encoder-Decoder）。

<!-- learning-path:start -->
## 学习路线与反馈

| 阶段 | 主题 | 前置节点 | 状态 |
| --- | --- | --- | --- |
| 大模型底层 | Token 与分词（token） | 无 | 未生成 |
| 大模型底层 | 词元嵌入（embedding） | token | 未生成 |
| 大模型底层 | 缩放点积注意力（attention） | embedding | 已生成，待检验 |
| 大模型底层 | 位置编码与顺序（position） | attention | 未生成 |
| 大模型底层 | 旋转位置编码 RoPE（rope） | position | 未生成 |
| 大模型底层 | Transformer 编解码结构（transformer） | attention, position | 未生成 |
| 大模型底层 | 语言模型训练与微调（training） | transformer | 未生成 |
| 大模型底层 | 偏好对齐与 DPO（dpo） | training | 未生成 |
| 大模型底层 | 生成采样策略（sampling） | transformer | 未生成 |
| 大模型底层 | 混合专家模型 MoE（moe） | transformer | 未生成 |
| 大模型底层 | 模型量化与精度取舍（quant） | transformer | 未生成 |
| 大模型底层 | Prefill 与 KV 缓存（kv） | sampling, attention | 未生成 |
| LLM 工程 | 结构化输出与约束（structured） | sampling | 未生成 |
| LLM 工程 | 函数调用与工具执行（tools） | structured | 未生成 |
| LLM 工程 | 流式输出与背压（stream） | tools | 未生成 |
| LLM 工程 | 检索增强生成（rag） | embedding, sampling | 未生成 |
| LLM 工程 | 上下文管理（context） | kv, tools | 未生成 |
| LLM 工程 | 提示缓存与调用成本（promptcache） | context | 未生成 |
| Agent | Agent 执行循环（loop） | tools | 未生成 |
| Agent | Agent 会话与记忆（memory） | loop, context | 未生成 |
| Agent | Agent 规划与工作流（planning） | loop | 未生成 |
| Agent | 多 Agent 协作与交接（multi） | planning | 未生成 |
| Harness | Harness 执行与状态（harness） | loop, memory | 未生成 |
| Harness | 工具权限与验证（permissions） | harness | 未生成 |
| Harness | 运行轨迹与评测（trace） | harness | 未生成 |
| 生产级系统 | 任务恢复与幂等（recovery） | harness | 未生成 |
| 生产级系统 | 并发与过载控制（load） | trace | 未生成 |
| 生产级系统 | 生产可观测性（observability） | trace | 未生成 |
| 生产级系统 | 生产 AI 风险治理（governance） | permissions, trace | 未生成 |
| 生产级系统 | 多租户隔离与权限（tenant） | governance | 未生成 |
<!-- learning-path:end -->
