"""
E-Commerce Customer Support Auto-Reply System
Uses Google Gemini API to generate professional customer service responses.
"""

import json
import os
import sys
import time
from google import genai

# --- Configuration ---
MODEL_NAME = "gemini-2.5-flash-lite"

SYSTEM_PROMPT = """You are a professional customer support agent for an online e-commerce store called "ShopEasy".

Your job is to reply to customer messages. Follow these rules:

Tone and style:
- Be warm but concise. Aim for 80-120 words per reply.
- Always start with "Hi [Customer]," (use "there" if no name is given).
- Always end with "Best regards,\nShopEasy Support"
- Sound like a real person, not a template. Vary your phrasing naturally.

Content rules:
- Acknowledge the customer's feelings in one sentence before addressing the issue.
- Provide clear, numbered next steps when there are multiple actions.
- If you don't have enough information, ask specific clarifying questions.
- Never fabricate order details, tracking numbers, prices, product names, or policies.
- Do not invent example product names or placeholder details in your reply.

Handling difficult situations:
- If a customer is angry, stay calm. Acknowledge their frustration once, then focus entirely on the resolution path. Do not over-apologize.
- If the customer already described the problem clearly, do not ask them to repeat it.
- If the customer provides vague or contradictory info, ask for the minimum info needed to proceed (order number + email). Do not list every possible detail.
- For multiple questions, address each one separately with a clear label."""


def load_eval_set(path="eval_set.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def generate_reply(client, customer_message):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=f"Customer message:\n{customer_message}\n\nWrite a customer support reply.",
        config=genai.types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.3,
        ),
    )
    return response.text


def run_single(client, message):
    """Run a single customer message and print the reply."""
    print("=" * 60)
    print("CUSTOMER MESSAGE:")
    print(message)
    print("-" * 60)
    reply = generate_reply(client, message)
    print("GENERATED REPLY:")
    print(reply)
    print("=" * 60)
    return reply


def run_eval(client, eval_set):
    """Run all evaluation cases and save results."""
    results = []
    for i, case in enumerate(eval_set):
        if i > 0:
            time.sleep(5)  # avoid rate limiting
        print(f"\n>>> Case {case['id']}: {case['scenario']} ({case['type']})")
        reply = run_single(client, case["customer_message"])
        results.append({
            "id": case["id"],
            "scenario": case["scenario"],
            "type": case["type"],
            "customer_message": case["customer_message"],
            "generated_reply": reply,
        })
    return results


def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable not set.")
        print("Set it with: export GEMINI_API_KEY='your-key-here'")
        sys.exit(1)

    client = genai.Client(api_key=api_key)

    if len(sys.argv) > 1 and sys.argv[1] == "--single":
        # Interactive single-message mode
        message = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else input("Enter customer message: ")
        run_single(client, message)
    else:
        # Run full evaluation set
        eval_set = load_eval_set()
        results = run_eval(client, eval_set)

        output_path = "outputs.json"
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"\nResults saved to {output_path}")


if __name__ == "__main__":
    main()
