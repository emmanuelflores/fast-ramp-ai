# Learning WebMCP

## The business question

Imagine you lead e-commerce at a fictional retailer. Customers may increasingly use AI assistants to discover and compare products, but the current online store was built for people. Your technology team proposes investigating WebMCP, an emerging browser approach for making structured website actions available to compatible agents.

Should the business test it, defer investment, or reject it for now? There is no measured AI-originated revenue or conversion evidence in the case.

You already bring an invented background in digital commerce and customer experience. Establish what you understand about browser interactions, agent-connected tools and commerce trade-offs before the assistant explains the new concepts. Ask to skip only what you can demonstrate. Distinguish what a technology promises from what has actually been verified.

## Learn through a practical task

Open the local `store-lab.html` file after answering the initial knowledge questions.

A shopper wants a waterproof commuter backpack under £70, with room for a 15-inch laptop, delivered within three days.

1. Predict the information needed to make a valid recommendation.
2. Use the ordinary product-search interface and then the structured-call panel with the same constraints.
3. Change the maximum price to strictly under £60. Predict what should happen before testing it. Do not silently relax the requirements.
4. Explain the trade-offs between ordinary navigation and explicit structured actions. What does the local simulation not demonstrate?
5. Design one further read-only tool in plain business terms: purpose, inputs, outputs, supported business need and a boundary on what it must not do.

The store is fully fictional. The structured panel calls an ordinary local JavaScript function. This is not a native WebMCP invocation, a real agent integration or evidence of increased conversion. It does not place orders or process payments.

## Independent decision

Write your own recommendation in five lines: pilot, defer or reject; commercial rationale; suitable alternative; material unknown or risk; and the smallest useful next test. Explain your reasoning in a fresh scenario without asking the coach to write the recommendation.

## Primary reading

- [Chrome WebMCP introduction](https://developer.chrome.com/docs/ai/webmcp)
- [Chrome comparison of WebMCP and MCP](https://developer.chrome.com/docs/ai/webmcp/compare-mcp)
- [Chrome WebMCP updates](https://developer.chrome.com/docs/ai/webmcp/updates)

Check the current documentation for availability and version-specific behaviour. A specification, a supported browser, a live integration and a measured commercial outcome are four different things. This case provides no live adoption or financial evidence.
