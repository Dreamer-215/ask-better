# Ask Better

> **For anyone who feels there's a gap between what they ask and what they really mean.**

Ask Better is a skill for AI assistants like Codex and Claude Code. Start with a rough idea. The assistant adapts its response to where you're stuck.

[简体中文](README.zh-CN.md) · [Install](#install) · [Try it in a chat](#try-it-in-a-chat) · [Questions We Almost Asked](#questions-we-almost-asked) · [Read the skill](skills/ask-better/SKILL.md)

## When should I use Ask Better?

| Where I'm stuck | What the assistant should do |
| --- | --- |
| **I know what I want, but I can't put it into words.** | Offer concrete examples so I can recognize what fits and explain what I mean. |
| **I don't know what I don't know.** | Fill in the background that could change my decision and raise questions I haven't thought to ask. |
| **I think I know how to solve it.** | Check what has to be true for my plan to work and look for a better approach. |
| **I've learned a lot, but I still can't choose.** | Weigh the trade-offs against my priorities, recommend an option and give me a way to test it. |

## Install

One skill folder works across clients. Pick the install method your client supports. For a quick preview, [try the short prompt](#try-it-in-a-chat).

### Install with the Skills CLI

For Codex or Claude Code, run the following command and choose your client. The [Skills CLI](https://github.com/vercel-labs/skills) uses Node.js and npx.

```sh
npx skills@latest add Dreamer-215/ask-better --skill ask-better --global
```

### Install from a folder

For a manual install, copy the entire [`skills/ask-better`](skills/ask-better/) folder to the destination below. Check for a previous copy before replacing your own changes.

| Client | Personal installation | Try in a new chat |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/ask-better/` | `$ask-better What question should I be asking that I haven't thought to ask?` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/ask-better/` | `/ask-better What question should I be asking that I haven't thought to ask?` |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md) | `~/.dsh/skills/ask-better/` or the shared `~/.agents/skills/ask-better/` | `Use ask-better. What question should I be asking that I haven't thought to ask?` |

With DeepSeek Harness's filesystem skill provider enabled and default paths in use, an existing Codex copy in `~/.agents/skills/` is enough. Keep just one copy there or in `~/.dsh/skills/`.

### Upload a ZIP

[Download ask-better-skill.zip](https://github.com/Dreamer-215/ask-better/releases/latest/download/ask-better-skill.zip). The upload package contains `ask-better/SKILL.md` one level down. GitHub's source ZIP includes the entire repository and has extra directory levels.

- **[Claude.ai](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** requires code execution for custom skills. Use **Plugins → Add → Upload plugin** or **Customize → Skills → + → Create skill → Upload a skill**, depending on your interface.
- **[WorkBuddy](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)** offers local imports under **Skills → Add skill → Upload skill**. Check that `ask-better` is enabled under Installed.

<details>
<summary>Build the upload ZIP from a Git checkout</summary>

From the repository root, package the committed skill and its MIT license.

```sh
git -c core.autocrlf=false archive --format=zip --output=ask-better-skill.zip --prefix=ask-better/ --add-file=LICENSE HEAD:skills/ask-better
```

</details>

The core conversation runs from Markdown. It needs no additional API key, Python runtime or companion skill. Search, delegation and persistent storage depend on the host. A cloud sandbox may only keep profile data for the current session.

## Try it in a chat

You can start with a rough thought. Paste this shorter version into a regular chat and replace the last line with whatever is on your mind.

```text
Find one thing I may have missed that could change my next move.
If my idea worked exactly as planned, why might I still be disappointed?
Give me a small test using what I have and tell me how to read the result.
Start with what you can do now. Only ask a question if the answer matters.
If I don't know, give me something to try.

Our meetings run long. How can I use AI to automate meeting notes?
```

### Three useful follow-ups

| When the answer… | Try saying… |
| --- | --- |
| Agrees with you a little too easily | “What evidence would change your recommendation?” |
| Asks for an answer you don't have | “I don't know. Give me a ten-minute comparison I can run.” |
| Keeps exploring after you've decided | “We've settled the scope. Write the first draft now.” |

## Questions We Almost Asked

Before you open one, imagine a friend asked you the question. What would you ask them back?

<details>
<summary><strong>How do I write better prompts?</strong></summary>

**If I don't know what's missing, how am I supposed to put it in the prompt?**

That's the question that started Ask Better. Find a prompt that got you a perfectly correct answer you couldn't use. Keep the original wording and add one line.

> If I followed this advice perfectly and still ended up disappointed, what might I have missed? Give me a way to check today.

Now read your original question again. Would you still ask it the same way?

</details>

<details>
<summary><strong>How can I get AI to take meeting notes?</strong></summary>

**If last week's notes were perfect, why would we still be discussing the same thing today?**

Find the recurring item in last week's notes. If it says “follow up” and nobody knows who will do it or when you'll check back, settle those two points before the meeting ends.

If the owner and date are already clear and polishing the notes takes an hour each week, automation is worth trying.

</details>

**Have a story like this?** Open a GitHub issue and choose **Questions We Almost Asked**. Share the original question, the clue that changed it, and what you did next. Please remove private details first. [Preview the submission template](.github/ISSUE_TEMPLATE/almost-asked.md)

## Did it help?

Pick a past question that got a perfectly plausible answer and still left you stuck. Write down what you were going to do. Ask the same question with the same context in two fresh chats, one with the skill and one without.

**Did it uncover something you could verify that actually changed your next move?** If you only got more questions, skip the skill next time. When you've settled the decision, just ask for the translation, edit or implementation.

## Optional capabilities and privacy

- **Evidence.** When a decision depends on external facts, the assistant can use available research tools and cite sources. Ask it to use only your material if you prefer.
- **Independent review.** Ask for separate assessments of feasibility and failure conditions. This requires a client that supports and permits delegation. A single assistant should label its own counterargument as a self-check. [Review instructions](skills/ask-better/references/review.md)
- **Local profile.** Off by default. Try “Enable my manual Ask Better profile and remember that I like to try a problem before seeing the answer.” The optional helper needs Python 3.9+ and stores plaintext in `~/.ask-better/profile.json`. Using the profile puts entries into the current model context. Clients on the same operating system account can share the file. [View, pause or delete notes](skills/ask-better/references/profile.md)

## Bring a failure case

What did the assistant ask that it could have answered itself? What clue did it overlook? Please replace real names, organizations and private details with fictional examples before opening an issue. See the [conversation checks](tests/scenarios.md). To test the optional profile helper locally, run the following command.

```sh
python -m unittest discover -s tests
```

[MIT License](LICENSE)
