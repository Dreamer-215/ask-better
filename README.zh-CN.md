# Ask Better · 问到点上

> **写给那些总觉得，问出口的和心里想的，还差了那么一点的人。**

Ask Better 是一个给 Codex、Claude Code 等 AI 助手用的 Skill。你可以先说个大概，AI 会根据你遇到的困难调整回答方式。

[English](README.md) · [安装](#安装) · [直接试用](#直接试用) · [那些我们差点就问出口的问题](#cases) · [看完整技能](skills/ask-better/SKILL.md)

## 什么时候用 Ask Better？

| 遇到的问题 | AI 应该主动做什么 |
| --- | --- |
| **我知道自己想要什么，但表达不清** | 用具体场景和例子，引导我把心里的想法说清楚。 |
| **我不知道自己不知道什么** | 补充可能影响判断的关键知识，指出我还没想到的问题。 |
| **我以为自己知道该怎么解决** | 检查我的方案依赖哪些前提，看看有没有更合适的做法。 |
| **我了解了很多，却不知道怎么选** | 按我看重的条件分析取舍，给出建议，并告诉我下一步怎么验证。 |

## 安装

各客户端共用一份技能，按客户端选择安装方式即可。想先看效果，可以[直接试用精简提示词](#直接试用)。

### 用 Skills CLI 安装

使用 Codex 或 Claude Code 时，运行下列命令，按提示选择客户端。使用 [Skills CLI](https://github.com/vercel-labs/skills) 需要 Node.js 和 npx。

```sh
npx skills@latest add Dreamer-215/ask-better --skill ask-better --global
```

### 从文件夹安装

手动安装时，将整个 [`skills/ask-better`](skills/ask-better/) 文件夹复制到下表的对应目录。已有同名技能时先检查原有内容，避免覆盖自己的修改。

| 客户端 | 个人安装目录 | 在新对话里试试 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/ask-better/` | `$ask-better 有什么问题是我本应该问，却根本没想到要问的？` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/ask-better/` | `/ask-better 有什么问题是我本应该问，却根本没想到要问的？` |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.zh.md) | `~/.dsh/skills/ask-better/` 或共享目录 `~/.agents/skills/ask-better/` | `用 ask-better 帮我想想，有什么问题是我本应该问，却根本没想到要问的？` |

DeepSeek Harness 启用文件系统技能加载组件并使用默认路径时，可以直接读取 Codex 在 `~/.agents/skills/` 下安装的副本。两个目录选一个即可。

### 上传 ZIP

[下载技能包 ask-better-skill.zip](https://github.com/Dreamer-215/ask-better/releases/latest/download/ask-better-skill.zip)。打开 ZIP 后应能看到 `ask-better/SKILL.md`。GitHub 下载的源码 ZIP 包含整个仓库，目录层级更深，不能直接当作技能包上传。

- **[Claude.ai](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** 使用自定义技能需要启用代码执行。根据界面选择 **Plugins → Add → Upload plugin**，或 **Customize → Skills → + → Create skill → Upload a skill**。
- **[WorkBuddy](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)** 在 **技能 → 添加技能 → 上传技能** 中选择本地技能包，导入后到「已安装」确认 `ask-better` 已启用。

<details>
<summary>从本地 Git 仓库生成上传包</summary>

在仓库根目录执行以下命令，将已提交的技能和 MIT 许可证打包。

```sh
git -c core.autocrlf=false archive --format=zip --output=ask-better-skill.zip --prefix=ask-better/ --add-file=LICENSE HEAD:skills/ask-better
```

</details>

核心对话只用 Markdown，无需单独的 API Key、Python 或其他 Skill。检索、独立评审和档案持久化取决于客户端能力。云端沙盒中的档案可能只在当前会话有效。

## 直接试用

你不必先把问题想清楚，才能让 AI 帮你想清楚。**不装 Skill 也能先试。** 把下面几行复制进普通聊天，最后一句换成你正在纠结的事。

```text
请从我这句话里找出一个最可能改变下一步的遗漏。
如果我的办法做得很成功，目标却仍然落空，可能是为什么？
告诉我怎么用手头的东西验证，结果不同分别怎么做。
能直接帮忙的部分先做。真有必要再问我一件凭经历能回答的事。
如果我说「不知道」，换个小实验。

团队每周开会都很久，我想用 AI 自动生成会议纪要。怎么开始？
```

### 三句值得试的追问

| 如果你发现…… | 直接这样说 |
| --- | --- |
| AI 很快赞成了你的方案 | 「什么证据会让你放弃刚才的建议？」 |
| AI 问了一个你也答不上的问题 | 「我不知道。给我一个十分钟内能做的对比。」 |
| AI 一直引导，迟迟没动手 | 「范围已经定了。按刚才的选择，直接给我初稿。」 |

<a name="cases"></a>

## Questions We Almost Asked（那些我们差点就问出口的问题）

先别展开。假如朋友这样问你，你最想多问他哪一句？

<details>
<summary><strong>怎样才能写出更好的提示词？</strong></summary>

**如果我根本不知道自己漏了什么，怎么把它写进提示词？**

Ask Better 就是从这个疑问开始的。下次碰到一个「回答完全正确，我却用不上」的问题，保留原来的问法，只加一句。

> 如果我照这个办法做得很好，最后却还是失望了，最可能漏掉了什么？给我一个现在就能验证的办法。

看完回答再回头读原来的问题。你还会问同一句话吗？

</details>

<details>
<summary><strong>怎么用 AI 自动生成会议纪要？</strong></summary>

**如果上周的纪要已经写得很清楚，为什么今天还在讨论同一件事？**

翻出上周那一条。要是写着「继续跟进」，却找不到谁来做、哪天回来确认，今天散会前就把这两件事定下来。

如果责任人和日期一目了然，只是每次整理都要花一小时，那就值得试试自动生成纪要了。

</details>

**你也有这样的经历吗？** 在 GitHub 新建 Issue 时选择 **Questions We Almost Asked**，分享你最初想问什么、哪条线索让你换了问法，以及后来做了什么。请先隐去私人信息。[预览投稿模板](.github/ISSUE_TEMPLATE/almost-asked.md)

## 怎么判断它有没有帮上忙？

找一个你觉得「AI 说得都对，但我还是不知道怎么办」的提问。先记下自己原本打算做什么，再开两个新对话，用同样的背景各问一次，一次明确启用技能，另一次明确要求不用。

**有没有一条你原本没想到、核实后真的会改变行动的信息？** 如果只是多了三轮追问，或者原来的回答就够用，这次完全可以跳过它。

已经想清楚时，直接要求翻译、改写或执行即可。你不需要先参加一场访谈。

## 可选能力与隐私

- **外部查证**　关键判断依赖外部事实时，可以用客户端提供的检索工具查证并附来源。可以明确说「这次只用我给的材料」。
- **独立审视**　可要求两方分开评估可行性和失败条件。需要客户端支持并允许委派。只有一个助手时，它会说明这是单次回答中的多角度检查。[查看规则](skills/ask-better/references/review.md)
- **本机档案**　默认关闭。需要时可说「启用 Ask Better 手动档案，记住我希望先做题再看答案」。可选脚本需要 Python 3.9+，数据以明文保存在 `~/.ask-better/profile.json`。使用档案会把记录带入当前模型上下文。同一系统账号下的客户端可以共用这份文件。[查看、暂停和删除](skills/ask-better/references/profile.md)

## 欢迎带着失败案例来

它问了什么多余的问题？又错过了哪条关键线索？欢迎把这样的例子写进 Issue。请把人名、公司名和私人材料换成虚构内容。可以先看[这些测试对话](tests/scenarios.md)。本地可用下面的命令测试可选的档案脚本。

```sh
python -m unittest discover -s tests
```

[MIT License](LICENSE)
