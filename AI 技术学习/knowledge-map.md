# 知识地图

掌握状态根据显式反馈更新。

<!-- 2026-12-26-缩放点积注意力.md -->
- 大模型底层 / 缩放点积注意力，已生成，待检验。概念 缩放点积注意力（Scaled Dot-Product Attention）, 自注意力（Self-Attention）, 多头注意力（Multi-Head Attention）, 位置编码（Positional Encoding）, 因果掩码（Causal Masking）。前置 向量点积与矩阵乘法, Softmax 概率归一化函数, 基础序列建模概念（RNN 与 Encoder-Decoder）。

## 下一阶段建议与质量核查（2026-12-26）

- 当日已有同方向文章《2026-12-26-缩放点积注意力.md》，按现行规范复用而不覆盖。经原论文与 TensorFlow 官方教程核对，公式、方差论证、多头维度、Table 1 复杂度、BLEU 与训练耗时等事实一致；但缺少质量状态元数据、30–60 分钟动手实验、知识点沉淀与文末编辑审查记录，质量状态记为 review（不标记 ready），未发送。
- 前置补缺：attention 的前置节点 token、embedding 尚未生成，下一学习日优先补齐 token，再依次 embedding、position，随后推进 rope / transformer。所有节点无显式反馈，保持待检验，不更新掌握程度。
- 需复习内容：暂无到期间隔复习项（feedback.json 为空，首篇生成日期为当日）。

### 复核记录（2026-12-26 22:12，现行提示词）

- 按现行提示词复核并复用当日同方向文章《2026-12-26-缩放点积注意力.md》，未覆盖旧文。核对《Attention Is All You Need》与 TensorFlow 官方教程：缩放公式、方差论证、h=8 与 d_k=d_v=64、Table 1 四类层复杂度、因果掩码、正余弦位置编码波长与相对位置假设等核心事实一致；正文二至五节约 2028 汉字，符合篇幅要求。
- 未通过项：文件元数据缺 node_id、review_kind、feedback_date、status、quality_score、sources_count；缺 3 至 5 个知识点沉淀与后续研究方向；缺文末编辑审查记录；英法 41.8 BLEU 与英德 28.4 BLEU 后“超越既有最佳集成模型超 2 分”的表述在原文仅对应英德，归属不严谨（英法 41.8 见摘要与 Table 2，6.1 正文另记 41.0）。
- 结论：质量状态维持 review，不作为可直接发布公众号版本；learning-log.md 已有同文件标记，无需重复追加，文章、日志与地图记录一致。无显式反馈，保持全部节点待检验；工作区存在未提交修改，未执行 Git 提交与推送。
- 流程修订（2026-12-26 22:18）：主理人明确飞书为通勤手机初筛通道，review 文章亦应投递全文供初筛，仅关键事实错误停发；已按此补发当日文章并在 delivery-log.md 记录成功。公众号发布与 Git 同步由主理人确认后在自己电脑完成。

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
