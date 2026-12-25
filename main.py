"""One-Line Recipe for the Perfect Bowl of Ramen."""

RECIPE = (
    "Simmer chicken stock with ginger, garlic, soy and miso; "
    "cook fresh noodles 90 seconds, top with a jammy egg, "
    "spring onions, chili oil and sesame, then slurp immediately."
)


def main() -> None:
    assert "\n" not in RECIPE
    assert len(RECIPE) <= 200, len(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
