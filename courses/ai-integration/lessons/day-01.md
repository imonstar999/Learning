# Day 1: Foundations and your first API call

**Module:** 1. Foundations
**Time:** about 1 hour
**Goal for today:** understand what you're sending and getting back when you call an LLM, then make your first real call.

---

## Part 1: Concepts (20 min)

### 1. What an LLM actually does
A large language model takes text in and predicts the text that should come next, one **token** at a time. A chat reply is that prediction repeated until the model decides it is done.

### 2. Tokens
- A token is a chunk of text: often a whole short word, or part of a longer one. In English, 1 token ≈ 4 characters ≈ ¾ of a word.
- **Everything is measured in tokens:** what you send (input tokens), what comes back (output tokens), limits and price.
- Input and output are priced separately, and output costs more.

### 3. Context window
- The most tokens the model can handle in one request: your instructions, the conversation so far, and its reply together.
- Current Claude models have a 1,000,000-token context window, roughly 750,000 words.

### 4. The API is stateless
The model remembers nothing between calls. A chat app "remembers" because it sends the **whole conversation** with every request. That's why long chats cost more per message. (You'll build this in Module 2.)

### 5. The shape of a request (Messages API)
```python
client.messages.create(
    model="claude-opus-5-5",       # which model
    max_tokens=16000,              # the most tokens the reply may use
    system="You are a tutor...",   # instructions: role, rules, tone
    messages=[                     # the conversation, oldest first
        {"role": "user", "content": "What is a token?"},
    ],
)
```

### 6. The shape of a response
- `content`: a list of **blocks**. `text` blocks hold the answer. `thinking` blocks hold the model's reasoning (empty by default). Later you'll meet `tool_use` blocks.
- `stop_reason`: why it stopped.
  - `end_turn`: finished normally
  - `max_tokens`: ran out of room, so the answer is cut off
  - `refusal`: declined for safety reasons
  - `tool_use`: wants to call a tool (Module 4)
- `usage`: `input_tokens` and `output_tokens`. This is what you pay for.

### 7. Thinking and effort
- Current models **think before answering**. Thinking tokens count as output tokens: you pay for them, and they use up `max_tokens`.
- On Claude Opus 5.5, thinking is always on. You control how much it thinks with **effort**: `low`, `medium` (the default), `high`, `xhigh` or `max`. Low effort is faster and cheaper; high effort is better for hard problems.

### 8. Models and pricing (USD per 1M tokens)
| Model | ID | Input | Output | Good for |
|---|---|---|---|---|
| Claude Fable 5.2 | `claude-fable-5-2` | $8 | $40 | The hardest, longest tasks |
| Claude Opus 5.5 | `claude-opus-5-5` | $4 | $20 | Strong default for most work |
| Claude Sonnet 5.5 | `claude-sonnet-5-5` | $2 | $10 | Fast everyday coding and agent work |
| Claude Haiku 5.5 | `claude-haiku-5-5` | $0.10 | $0.50 | High volume, simple tasks, speed |

Your first calls will each cost a fraction of a cent.

### ⚠️ Old tutorials
Many tutorials online use `temperature`, `top_p`, "prefill", or `thinking: {budget_tokens: ...}`. **Current Claude models reject these** with an error. Use effort and clear instructions instead.

---

## Part 2: Setup (15 min)

API usage is billed separately from a claude.ai chat subscription. You need a **Claude Console** account with credits.

1. Go to **https://platform.claude.com**, sign up or sign in, and add credits under **Billing**. $5 is plenty for this whole module.
2. Create an API key at **https://platform.claude.com/settings/keys**. Copy it (it starts with `sk-ant-`).
3. Save it as an environment variable. In PowerShell:
   ```powershell
   setx ANTHROPIC_API_KEY "sk-ant-...your key..."
   ```
   Then **close and reopen** your terminal (and VS Code), so the new variable loads.
4. 🔒 **Key rules:** never put the key in your code, never commit it, and never paste it into a chat (including this one). If it leaks, delete it in the Console and make a new one.

> Alternative: the `ant` CLI can sign you in through your browser (`ant auth login`) instead of using a key. On Windows it needs Go or a release zip from https://github.com/anthropics/anthropic-cli/releases. The API key is simpler for now.

---

## Part 3: First call (10 min)

From `courses/ai-integration/code`:
```powershell
.venv\Scripts\python day01_first_call.py
```
You should see Claude's answer, then the details: model, stop reason, tokens and cost.

Now ask your own question:
```powershell
.venv\Scripts\python day01_first_call.py "Explain a context window using a real-life analogy"
```

---

## Part 4: Exercises (15 min)

Edit the constants at the top of `day01_first_call.py`. For each one, write in your log what changed.

1. **Run out of room:** set `MAX_TOKENS = 50` and ask for something long. What `stop_reason` do you get? Is the answer cut off, or missing?
2. **Effort:** ask the same hard question with `EFFORT = "low"` and then `"high"`. Compare `output_tokens`, cost, speed and answer quality.
3. **System prompt:** change `SYSTEM` to something very different (e.g. "Answer only in rhyming couplets" or "Answer in one sentence"). How strongly does it change the reply?
4. **Token counting:** send a short sentence in English, then the same sentence in another language you know. Compare `input_tokens`.
5. **Price:** using the token counts you saw, estimate what 1,000 calls like this would cost.

---

## Check yourself
- [ ] I can explain what a token is, and why output costs more than input
- [ ] I know what `max_tokens`, `system` and `messages` do in a request
- [ ] I know what `content`, `stop_reason` and `usage` mean in a response
- [ ] I made a successful API call
- [ ] I finished the 5 exercises and wrote my findings in [log.md](../log.md)

**Next (Day 2):** multi-turn conversations: sending the history yourself, and building a tiny terminal chatbot.
