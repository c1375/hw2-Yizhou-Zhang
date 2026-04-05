# Report: E-Commerce Customer Support Auto-Reply System

## Business Use Case

This prototype automates the generation of customer support replies for an e-commerce platform called "ShopEasy." Customer service teams spend significant time drafting responses to common inquiries such as return requests, shipping complaints, and product questions. By using an LLM to generate first-draft replies, agents can reduce response time and maintain a consistent, professional tone across all interactions. The system takes a raw customer message as input and produces a ready-to-review reply.

## Model Selection

I used **Google Gemini 2.5 Flash** through the Google GenAI API. This model was chosen for three reasons: (1) it is available on the free tier, making it accessible without billing setup; (2) the Flash variant offers fast response times suitable for a customer support workflow where latency matters; and (3) Gemini 2.5 Flash produces output quality comparable to larger models for structured text generation tasks like this one. I initially attempted to use Gemini 2.0 Flash, but its free-tier quota was exhausted, so I switched to 2.5 Flash, which performed well.

## Baseline vs. Final Design

I iterated the system prompt three times (V1, V2, V3). The key improvements are summarized below:

| Aspect | V1 (Baseline) | V3 (Final) |
|--------|---------------|------------|
| Format consistency | Inconsistent greetings and sign-offs ("Dear Customer", "Hi there", "Hello") | Uniform format: "Hi there," opening + "Best regards, ShopEasy Support" closing |
| Response length | Some replies exceeded 150 words with filler phrases | Most replies within the 80-120 word target |
| Angry customer handling | Over-apologized with multiple "sorry" statements | Acknowledges frustration once, then moves directly to resolution |
| Redundant questions | Asked customers to repeat information they already provided | Recognizes info already given and avoids re-asking |
| Hallucination | V2 invented example product names in one case | V3 explicitly prohibits fabricating product names or placeholder details |
| Multi-issue messages | Addressed all issues but in inconsistent formats | Uses labeled sections or numbered lists consistently |

The most impactful change was adding the "Handling difficult situations" section in V3, which addressed three specific failure patterns observed in V2's outputs.

## Where the Prototype Still Fails

The system still has notable limitations. The model occasionally exceeds the word count target, particularly when it generates step-by-step return instructions (Case 1 in V3 listed 4 steps and exceeded 120 words). More critically, the model sometimes uses vague corporate language like "priority investigation" that sounds procedural rather than genuinely helpful. The system also cannot access real order data, so every response ultimately asks the customer for an order number — in a production system, this would be resolved by integrating with an order management database. Finally, for the vague/contradictory input case (Case 5), while the model correctly avoids fabricating details, it still cannot determine whether the customer's request is even eligible for a refund without human verification.

## Deployment Recommendation

I would recommend deploying this system as a **draft assistant** for human agents, not as a fully automated customer-facing tool. The generated replies are consistently professional and well-structured, which would save agents time on routine inquiries like return requests and shipping updates. However, human review remains essential for three reasons: (1) the system cannot verify order details or apply actual business policies; (2) edge cases involving angry customers or vague requests require judgment calls that the model handles adequately but not perfectly; and (3) any hallucinated details, even rare ones, could create legal or trust issues if sent directly to customers. With a human-in-the-loop approval step, this system could meaningfully reduce average response time while maintaining quality standards.
