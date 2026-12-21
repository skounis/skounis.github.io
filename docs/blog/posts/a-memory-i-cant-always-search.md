---
date: 2026-12-21
slug: a-memory-i-cant-always-search
description: "I keep years of notes and forget the words I used. How I gave Claude a second way to search my Obsidian vault, by meaning, and what two small tests showed."
---

# A memory I can’t always search

*Agentic search meets RAG: teaching Claude to find notes by meaning*

I keep a journal. Every morning I open a new page and write down what I need to do. During the day I add what I actually did, a link worth keeping, a thought that has nothing to do with anything else. Some entries are careful. Most are a few words typed between two meetings.

<!-- more -->

I have done this for more than two years, in an Obsidian vault that also holds my notes, my drafts and my half-formed ideas. My information lives in other places too: Gmail, Google Docs, OneDrive. But the vault is the one I tend on purpose. Page by page, and without really planning it, I had built myself a memory.

The trouble starts when I want something back. I know I wrote it down. I don’t remember when, and I rarely remember the words I used. So I describe it, the way I would to a colleague: *what were my thoughts on using embeddings with my notes?* A keyword search for that returned 26 files, in no useful order. The page I wanted was a journal entry from 21 months earlier.

Claude, which searches files by trying one set of words after another, does better than I would. But it is still guessing at words that I have forgotten myself. The weak link is my recall, and no amount of clever keyword searching fully makes up for it. What I needed was a search that accepts a description.

I had been circling this problem for a while. In 2025 I connected an Obsidian plugin to a vector database and asked questions of my own notes. It was promising, but it kept overlooking the open tasks in my journal. I tried NotebookLM, then RAGFlow and AnythingLLM. Each taught me something. None became the second brain I had in mind: one that knows my notes and takes part in my day.

One attempt took on a life of its own. [Briefmark](https://briefmark.ai), which I help build, began as part of this same search. It has since become a separate app with a purpose of its own: it saves the articles I read and answers questions about them. I still use it, and I have started building a way for assistants like Claude to connect to it, so that what I read can sit next to what I write.

For the second brain itself, I turned to Claude. It is now my assistant, with access to my notes, my mail and my calendar.

> How I set up Claude as an assistant is a story of its own, and I will tell it in a separate article. This one is about a single piece of it: how Claude finds things in my vault.

That piece is retrieval-augmented generation, or RAG: a search that works on meaning rather than exact words. I added it alongside the search Claude already had, because each finds things the other misses. To see why, it helps to know how Claude looks for a file in the first place.

## How Claude looks for a file

Out of the box, Claude Code keeps no index of my notes. It works the way I would at a terminal. I ask which embedding tool I chose, and it turns the question into words worth trying: “embedding”, “vector”, perhaps “decision”. It searches file names and text for them, opens the notes that look promising, and reads. If the answer isn’t there, it picks other words and goes round again.

<figure markdown="span">
  ![Claude chooses search words, searches names and text, and reads the promising files. If that is not enough it tries other words. Otherwise it answers.](a-memory-i-cant-always-search/how-claude-searches.svg?v=1be5691c)
  <figcaption>How Claude looks for a file</figcaption>
</figure>

This is called agentic search, because the model decides each next step.

I was surprised at first that a tool this capable relies on something as plain as keyword search. The more I looked, the more sense it made. There is nothing to set up. There is no index to fall out of date, because Claude reads the files as they are at that moment. I can see which words it tried and which files it opened. And it suits code, the job Claude Code was built for, where a function has one name and keeps it.

Anthropic [gives the same advice](https://www.anthropic.com/engineering/building-agents-with-the-claude-agent-sdk) to people who build their own agents: start with agentic search, and add semantic search only if you need faster results or more variations. It describes semantic search as less accurate, harder to maintain and less transparent.

So I needed a good reason to add it. My reason is that a journal is not code.

## Where it falls short for me

In code, names stay put. In my journal, they drift. I describe the same idea one way in spring and another way in autumn, and nothing forces me to be consistent. When I ask about it a year later, I use a third set of words.

Claude can try synonyms, and often it gets there. But it is guessing, and when it guesses a common word it gets a long list of files with nothing to say which one matters.

It can also miss a note without saying so. Some of the search tools Claude uses skip any file that Git has been told to ignore. In my vault that included a folder with more than a thousand old notes, and I only found out when a note I knew existed didn’t come up.

## Searching by meaning

RAG starts from the other end. Before I ask anything, a small program reads all my notes and cuts them into passages, mostly at the headings. Each passage goes to an embedding model, which turns it into a long list of numbers that stands for its meaning. Passages about similar things get similar numbers, even when they share no words.

When I ask a question, the question becomes numbers too, and the program returns the passages that sit closest to it, best match first. Claude reads those and writes the answer. That is the whole trick: retrieve first, then generate.

What makes it fit with Claude is that I didn’t build a separate chatbot. I gave Claude one more tool. It connects through the [Model Context Protocol](https://modelcontextprotocol.io), or MCP, a standard way for an AI app to use outside programs. Claude decides when to search by meaning, when to search by word, and when to do both.

<figure markdown="span">
  ![Claude sends exact words and names to keyword search, which reads the Markdown notes. It sends meaning and topics to semantic search, which reads a local index built from the same notes. Both return results to Claude, which answers and cites the notes.](a-memory-i-cant-always-search/two-ways-to-search.svg?v=c3bf288d)
  <figcaption>Two ways to search, and Claude chooses</figcaption>
</figure>

The two are good at different things:

| | Keyword search | Semantic search |
| --- | --- | --- |
| Finds | Exact words | Meaning, even in other words |
| Best for | Names, codes, exact terms | Topics, “what did I think about…” |
| Order of results | None | Closest match first |
| Freshness | Always current | As fresh as the last indexing |
| Needs | Nothing | An index and an embedding model |

## What I set up

I didn’t write a search engine. [obsidian-notes-rag](https://github.com/proofgeist/obsidian-notes-rag), an open source project, does the indexing and gives Claude the search tool. The embeddings come from OpenAI’s `text-embedding-3-small`, and the index is a single file on my own computer.

I tried it on a laptop first. When it proved useful, I moved it to the small desktop computer at home that stays on during the day, so I can ask from my phone and the search still runs next to my notes. About 1,800 notes became 4,560 passages. The first full indexing took a little under half an hour and cost a few cents at most.

My own contribution is modest: one folder that holds everything, a fixed version of the tool, and a few scripts. It is [on GitHub](https://github.com/skounis/obsidian-rag-for-claude), and the steps are at the end of this article. I am an architect by trade, and I sleep better when I can point at a folder and say “that’s the application”.

## Did it help?

I wanted an honest answer, so I tested it. I took five questions I might really ask, ran each one both ways, and gave each result up to two points.

Semantic search scored nine out of ten. Keyword search scored nine out of ten.

I had hoped for a clearer win. But the tie hides the interesting part, because the two lost their points in different places. Semantic search was better on the question about embeddings, where it put the forgotten journal page first while keyword search handed me 26 files. Keyword search was better when the question depended on a person’s name. A name carries little meaning for an embedding model, but it is a perfect search word.

That settled how I use them. Topics and half-remembered ideas go to semantic search, names and exact terms go to keyword search, and when in doubt Claude runs both.

Something bothered me about that test, though. Most of my questions used the same words as the notes, and my real problem is that I forget the words. So we ran a second one. Claude drew notes at random and described five of them in different words. Then both searches had to find the original.

| What I asked about | Semantic: position in the list | Keyword: first try | Keyword: with synonyms |
| --- | --- | --- | --- |
| When work is ready to hand to someone | 1st | missed | found, among 39 files |
| A practical task I had planned | 2nd | missed | missed |
| Why enjoyment isn’t a true good | 3rd | missed | found, among 4 files |
| A bike ride to see the lights | 5th | missed | found, among 10 files |
| A family moment | 9th | missed | missed, until it tried Greek |

This time there was a difference. Semantic search had every note in its first ten results, three of them in the first three. Keyword search found none at the first try and three after trying synonyms.

Two of the notes explain why. In one, I had mistyped the very word that mattered, so no search for the correct spelling could ever match it. The other was written in Greek, while the question was in English. Semantic search coped with both, although the Greek note only just made the list.

Ten questions are still a small test, and Claude both wrote the second set and ran it. I take the result as a direction, not as proof. But the direction is clear enough for me: when I remember the words, plain search does the job, and when I don’t, searching by meaning finds the page.

## What I didn’t expect

**My first choice didn’t work.** I started with a tool that read an index created by another plugin. The plugin had changed its format, and the tool could no longer read it. I now prefer tools that own the data they depend on.

**Finding a note is only half the job.** I asked about someone by first name. The search put the right note at the top, although with a weak score. Claude also looked through my email, found a more recent person with the same first name, and presented that one as the likely answer. The search had worked and the answer was still wrong. I had to add a rule: a match in my notes comes first, and the others are listed beside it.

**The index needs care.** Three days after the first full indexing, 28 notes had already changed and the search didn’t know. I still refresh it by hand. Automating that is my next step.

## Before you try it

Think about privacy first. My index stays on my computer, but the text of my notes goes to OpenAI to be turned into numbers, and so does every search. I accepted that for my personal vault. For client or work notes, check what you are allowed to share, or use an embedding model that runs on your own machine.

It also needs a computer that is awake, with the Claude app open.

If you have a few dozen notes, or you mostly look things up by name, Claude’s own search is probably enough. If you have years of notes written in whatever words came to mind that day, it is worth an afternoon.

## How to set it up

These are the steps I would give a friend. They are for a Mac, because that is where I run it. You need the Claude desktop app, an OpenAI API key with a low monthly budget limit, and [uv](https://docs.astral.sh/uv/), which installs with `brew install uv`.

**1. Get the app.** In the terminal:

```bash
mkdir -p ~/Apps && cd ~/Apps
git clone https://github.com/skounis/obsidian-rag-for-claude.git
cd obsidian-rag-for-claude
./install.sh
```

It downloads what it needs, all inside this folder. When it works, it ends with these two lines:

```text
Created vault-search.env: edit it to set the vault path and API key.
Installed: obsidian-notes-rag 1.4.3
```

**2. Tell it where your notes are.** Stay in the same folder and open the settings file the installer just made:

```bash
open -e vault-search.env
```

This is the whole file. You only change the two highlighted lines:

```bash title="vault-search.env" hl_lines="8 14"
# Copy to vault-search.env (install.sh does this) and fill in.
# vault-search.env is git-ignored and readable only by you (chmod 600).

# Embedding provider: openai (default), ollama or lmstudio
OBSIDIAN_RAG_PROVIDER=openai

# Absolute path to the vault (quotes needed if it has spaces)
OBSIDIAN_RAG_VAULT="/path/to/your/Obsidian Vault"

# Index location. Leave unset to use ./index inside this folder.
# OBSIDIAN_RAG_DATA=

# OpenAI API key (create one with a low monthly budget limit)
OPENAI_API_KEY=
```

Put the path to your vault between the quotes, and your key right after the equals sign, without a space. The two lines then look like this:

```bash
OBSIDIAN_RAG_VAULT="/Users/YOUR_USER/Documents/My Vault"
OPENAI_API_KEY=your-key-goes-here
```

Save and close the file.

**3. Choose what to leave out.** Do this before you build the index, because indexing sends the text of your notes to OpenAI. The folders to skip are in a second file:

```bash
open -e config.toml
```

The highlighted lines are the list. The `copilot` folder is only an example:

```toml title="config.toml" hl_lines="12-16"
# obsidian-notes-rag settings that can't be set with environment variables.
# No secrets here: the vault path, provider and API key live in vault-search.env.
# The tool reads this file from its platform config dir; on macOS:
#   ~/Library/Application Support/obsidian-notes-rag/config.toml -> symlink to this file

[indexer]
# Folders to leave out of the index (in addition to .obsidian, .trash, attachments).
# "copilot/" is an example: replace it with your own folders, then run
# ./run.sh index --clear
# Python 3.12 path matching is not recursive, so list one pattern per depth.
extra_exclude_patterns = [
    "copilot/*",
    "copilot/*/*",
    "copilot/*/*/*",
    "copilot/*/*/*/*",
    "copilot/*/*/*/*/*",
]
```

Each line covers one more level of subfolders. To leave out a folder called `Private` with two levels of subfolders inside it, the list becomes:

```toml
extra_exclude_patterns = [
    "Private/*",
    "Private/*/*",
    "Private/*/*/*",
]
```

If there is nothing to leave out, keep the file as it is.

**4. Build the index and try it.** For my 1,800 notes this took half an hour. Search for something you remember only vaguely:

```bash
./run.sh index
./run.sh search "what did I think about learning to draw"
```

**5. Connect Claude.** Quit the Claude app completely, because it rewrites its settings while it runs. Then open its settings file:

```text
~/Library/Application Support/Claude/claude_desktop_config.json
```

Add this, with your own user name in the highlighted line. If the file already has an `mcpServers` part, add only the `vault-search` entry to it.

```json title="claude_desktop_config.json" hl_lines="4"
{
  "mcpServers": {
    "vault-search": {
      "command": "/Users/YOUR_USER/Apps/obsidian-rag-for-claude/run.sh",
      "args": ["serve"]
    }
  }
}
```

**6. Tell Claude when to use it.** Open Claude again and add this to your project instructions:

> Use `search_notes` for topics and ideas. Use keyword search for names and exact terms. When unsure, use both, and cite the note.

**7. Ask.** Describe a note without using its words. If the right page comes back, it works.

After you change notes, run `./run.sh index` again. The [README](https://github.com/skounis/obsidian-rag-for-claude#readme) covers updates, removal and what to do when something goes wrong.

## What changed for me

I still don’t remember what I wrote, or when, or how I put it. The difference is that I no longer have to. I describe it, and most of the time the page comes back.
