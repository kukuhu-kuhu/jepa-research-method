# src

Minimal, dependency-free helpers.

```bash
python3 src/validate_cards.py examples/city-renewal/cards.json
python3 src/render_mainline.py examples/city-renewal/cards.json examples/city-renewal/links.json
```

These are intentionally small: they validate the card structure and print a judgment-continuity view. They do not call an LLM. Use the prompts in `prompts/` with your own model and human review.
