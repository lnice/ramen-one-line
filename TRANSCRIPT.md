# Build transcript

Task: write a one-line recipe for the perfect bowl of ramen.

## What was built

- `main.py` stores the recipe in a single string constant and prints it.
- The program asserts the recipe contains no newline and is at most 200 characters.
- `README.md` documents how to run it; `LICENSE` is the MIT license.

## Verification

Command:

```bash
python3 main.py
```

Output (one line, 169 characters):

```text
Simmer chicken stock with ginger, garlic, soy and miso; cook fresh noodles 90 seconds, top with a jammy egg, spring onions, chili oil and sesame, then slurp immediately.
```

The run completed without errors, confirming the single-line and length constraints.
