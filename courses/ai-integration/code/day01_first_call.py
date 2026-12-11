"""Day 1: your first Claude API call.

Run it (from the code folder):
    .venv\\Scripts\\python day01_first_call.py
    .venv\\Scripts\\python day01_first_call.py "your own question here"

It prints Claude's answer, then the details of the call: which model answered,
why it stopped, how many tokens were used, and what the call cost.
"""

import sys

import anthropic

# ---- Things to experiment with (see lessons/day-01.md, "Exercises") ----
MODEL = "claude-opus-5-5"
MAX_TOKENS = 16000  # the most tokens Claude may write in its reply (thinking included)
EFFORT = "medium"  # how hard Claude thinks: "low", "medium", "high", "xhigh", "max"
SYSTEM = "You are a patient tutor teaching a beginner how LLM APIs work. Keep answers short."

# Claude Opus 5.5 price in USD per 1 million tokens
INPUT_PRICE_PER_M = 4.00
OUTPUT_PRICE_PER_M = 20.00
# ------------------------------------------------------------------------

prompt = " ".join(sys.argv[1:]) or "In 3 short bullet points: what is a token in an LLM?"

# The client finds your credentials by itself: the ANTHROPIC_API_KEY environment
# variable (or an `ant auth login` sign-in). Never write the key in your code.
client = anthropic.Anthropic()

try:
    # client.beta.messages is the normal Messages API plus beta features.
    # The one beta feature used here is `fallbacks`: if the model declines the request
    # for safety reasons, the API retries it on a fallback model in the same call.
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=SYSTEM,
        messages=[{"role": "user", "content": prompt}],
        output_config={"effort": EFFORT},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    )
except anthropic.AuthenticationError:
    sys.exit("Your API key was rejected. Check ANTHROPIC_API_KEY (see lessons/day-01.md, Setup).")
except anthropic.BadRequestError as e:
    # e.g. "Your credit balance is too low" (add credits in the Console under Billing)
    sys.exit(f"Bad request: {e.message}")
except anthropic.RateLimitError:
    sys.exit("Rate limited, even after the SDK's automatic retries. Wait a minute and try again.")
except anthropic.APIStatusError as e:
    sys.exit(f"API error {e.status_code}: {e.message}")
except anthropic.APIConnectionError:
    sys.exit("Could not reach the API. Check your internet connection.")
except TypeError as e:
    # The SDK raises this when it finds no credentials at all
    sys.exit(f"No credentials found ({e}).\nSet ANTHROPIC_API_KEY first (see lessons/day-01.md, Setup).")

# The reply is a list of content blocks. Opus 5.5 always thinks first; its thinking
# blocks come back empty by default, so we print only the text blocks.
print("=== Claude's answer ===\n")
for block in response.content:
    if block.type == "text":
        print(block.text)

# Why did Claude stop? end_turn = finished, max_tokens = ran out of room, refusal = declined
print("\n=== Details ===")
print(f"Model:         {response.model}")
print(f"Stop reason:   {response.stop_reason}")
if response.stop_reason == "refusal" and response.stop_details:
    print(f"Refusal:       {response.stop_details.category}: {response.stop_details.explanation}")

usage = response.usage
cost = usage.input_tokens / 1e6 * INPUT_PRICE_PER_M + usage.output_tokens / 1e6 * OUTPUT_PRICE_PER_M
print(f"Input tokens:  {usage.input_tokens}  (your system prompt + message)")
print(f"Output tokens: {usage.output_tokens}  (Claude's thinking + answer)")
print(f"Cost:          ${cost:.5f}")
