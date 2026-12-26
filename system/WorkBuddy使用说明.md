# WorkBuddy 使用说明

在 WorkBuddy 中选择本仓库目录作为工作目录，使用已开通的模型。日常自动生产由 Antigravity CLI 完成，WorkBuddy 可用于独立复核和临时研究。

复核时将下面这段话发给 WorkBuddy，并附上要检查的文章路径。

> 请作为独立编辑审查这篇文章。读取 system/prompts/review.md，打开文章引用的原始资料，逐项核实关键事实、数据、日期和链接。指出具体问题及修改建议。先只输出审稿意见，不修改文件，不发布，不推送 Git。无法联网核验的内容请明确标注。

临时选题时可以让 WorkBuddy 读取 system/prompts/cognition.md 或 system/prompts/llm.md，以及相应学习日志。不要让两个工具同时修改学习记录。
