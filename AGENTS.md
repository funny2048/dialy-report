# 本地知识仓库工作约定

知识以 Markdown 和 Git 保存。arc.md 是背景材料，实际执行要求以用户当前指令和本文件为准。

每日生产由 system/run.py 调用 Antigravity CLI。定时配置在 system/install.py。不要同时运行同一任务，不要覆盖已有文章或用户修改，不要自动推送远程或发布公众号。

需要人工研究时，先读取对应目录的 learning-log.md、knowledge-map.md 和最近三篇文章，再参考 system/prompts 下对应提示词。事实需核对原始来源。没有学习反馈时保持待检验。

WorkBuddy 可使用已开通的模型独立复核候选文章。审稿提示词见 system/prompts/review.md。人工修改学习记录后先提交 Git，再让定时任务继续。
