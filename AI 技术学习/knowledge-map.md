# 知识地图

掌握状态根据显式反馈更新。

### 路线起点调整（2026-12-26 22:24）

- 主理人反馈直接从「大模型底层」起步坡度太陡，要求在进入底层机制前先学习发展历程、核心概念与基础。已在路线最前面新增「阶段 0：入门与全景」，含 intro-history（发展历程与范式演进）、intro-concepts（核心概念与能力边界）、intro-usage（应用形态与工程全景）三个节点，并将 token 的前置改为 intro-usage。
- 下一学习日从 intro-history 开始，按 intro-history → intro-concepts → intro-usage → token → embedding 顺序推进；所有节点无显式反馈，不更新掌握程度。

### 删除记录（2026-12-26 22:30）

- 按主理人明确要求删除《2026-12-26-缩放点积注意力.md》（已移入废纸篓），同步移除 learning-log.md 对应条目，路线表中 attention 状态回到「未生成」。knowledge/delivery-log.md 中既有投递记录作为历史事实保留；无到期间隔复习项（feedback.json 为空）。

### 新增文章记录（2026-12-26，入门起点）

- 已生成并归档《2026-12-26-大模型发展历程与范式演进.md》（入门与全景 / A / intro-history），质量状态 ready（自查 95 分），无前置节点；正文串起 n-gram → Word2Vec/LSTM → Transformer → BERT → 缩放与 GPT-3 → InstructGPT → ReAct/Agent 的五次工程换挡，并初步区分模型能力、Agent 行动组织与 Harness 执行保障三层。
- 需复习内容：暂无到期间隔复习项（feedback.json 为空，所有节点保持待检验，不更新掌握程度）。下一阶段建议：按路线推进 `intro-concepts`（核心概念与能力边界）。

### 新增文章记录（2026-12-27，入门核心概念）

- 已生成并归档《2026-12-27-大模型核心概念与能力边界.md》（入门与全景 / A / intro-concepts），质量状态 ready（自查 96 分），前置为 intro-history。以「售后助手编造不存在的订单退款状态」切入，建立参数与权重、训练/推理、上下文窗口、幻觉、确定性限制五项概念，并以「权威事实源 → 模型 → 确定性校验闸门」说明模型能力、Agent 行动组织与 Harness 执行保障的分工；核对 GPT-3、Chinchilla、GPT-4 技术报告、幻觉综述与 Anthropic 工程实践共 5 篇原始来源。
- 需复习内容：暂无到期间隔复习项（feedback.json 为空，所有节点保持待检验，不更新掌握程度）。下一阶段建议：按路线推进 `intro-usage`（大模型应用形态与工程全景）。

<!-- learning-path:start -->
## 学习路线与反馈

| 阶段 | 主题 | 前置节点 | 状态 |
| --- | --- | --- | --- |
| 入门与全景 | 大模型发展历程与范式演进（intro-history） | 无 | 已生成，待检验 |
| 入门与全景 | 大模型核心概念与能力边界（intro-concepts） | intro-history | 已生成，待检验 |
| 入门与全景 | 大模型应用形态与工程全景（intro-usage） | intro-concepts | 未生成 |
| 大模型底层 | Token 与分词（token） | intro-usage | 未生成 |
| 大模型底层 | 词元嵌入（embedding） | token | 未生成 |
| 大模型底层 | 缩放点积注意力（attention） | embedding | 未生成 |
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
