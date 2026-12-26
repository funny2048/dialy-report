# Mac mini 每日知识工作流

[架构与实施指南](docs/架构与实施指南.md) 说明系统结构、执行流程、修改入口和后续实施路径。

知识保存在本 Git 仓库的 Markdown 文件中。Antigravity CLI 负责研究、写作和独立审稿。WorkBuddy 可打开本文件夹进行人工复核或使用已有模型辅助研究。定时执行使用 macOS 的 launchd，无需 Codex、Obsidian 或额外模型 API。

## 当前安排

- 06:00 认知学习，约 1500–2000 个汉字。
- 07:10 AI 技术学习，约 2000–2500 个汉字，附三道检验题和折叠答案。
- 08:40 检查两项归档，结果写入 .runtime/reports。
- 时区按本机日历安排，当前为 Asia/Shanghai。机器需开机并登录用户会话。为解决本机“文稿”目录的后台访问限制，定时任务通过终端启动脚本。已实测终端启动后的巡检和 Antigravity 调用成功。终端可能出现已完成的窗口。休眠可能导致延迟，关机期间不会补齐所有日期。

## 文件

认知学习与 AI 技术学习各有每日文章、learning-log.md 和 knowledge-map.md。文章保留来源和支持论点。日志记录已生成、待检验的内容。你可以手动补充学习反馈，修改后先提交 Git，供下次选题读取。系统不会自行判定已掌握。

system/config.json 设置模型和超时。当前选择本机 agy models 列出的 gemini-4-neon-high。账号额度、联网工具权限和服务可用性以 Antigravity 实际运行结果为准。system/prompts 中可修改写作和审稿要求。system/sources.json 保存认知资料组，system/learning-path.json 保存技术学习路线。程序实际下载网页摘录，写作与审稿仅使用这些资料。技术任务按前置知识和显式反馈选题，安排综合复习和间隔复习。部分学习日从 OpenAI 官方新闻源或 arXiv 计算语言学论文源选取近 30 天的技术内容，无法读取时回退到系统学习。反馈填写与维护方法见[学习反馈与提示词维护](docs/学习反馈与提示词维护.md)。

## 操作

在终端进入本目录后，手动运行以下命令。

    python3 system/run.py cognition
    python3 system/run.py llm
    python3 system/run.py audit

每天已有文章时不会覆盖。中断后可重用 .runtime/candidates 中保存的候选稿，失败稿和意见在 .runtime/rejected。失败信息在 .runtime/run.log。定时任务完整输出保存在 ~/Library/Application Support/DailyKnowledge 下的 cognition.log、llm.log 和 audit.log。launchd 的退出码只反映启动结果，任务结果以这些日志中的退出码为准。手动测试可用 --date YYYY-MM-DD 指定日期，默认会本地提交。使用 --no-commit 可跳过提交，此时再次运行新任务前须先将学习记录提交。

安装或刷新定时任务

    python3 system/install.py

检查任务

    launchctl print gui/$(id -u)/local.daily-knowledge.cognition
    launchctl print gui/$(id -u)/local.daily-knowledge.llm

停止并移除定时任务

    python3 system/install.py --remove

## 质量与边界

写作和审稿使用独立的 CLI 会话。脚本检查正文汉字数量、字段、来源链接可访问性和审稿结果，失败最多重试两次。资料摘录与模型审核无法证明事实完全正确，发布公众号前仍需人工核实关键事实。系统不会自动发布。

本地 Git 只提交自动生成的文章及对应学习记录，不会推送远程。若学习记录已有未提交修改，任务会停止以保护修改。已有 arc.md 不会被自动改写。更换机器时调整 config.json 中的 agy 路径并重新安装定时任务。
