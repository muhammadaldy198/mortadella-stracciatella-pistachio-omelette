import os

# One-pan omelette recipe written as plain text.
TEXT = """Mortadella, Stracciatella & Pistachio Omelette
Use: 3 large eggs (150g), 15ml milk, 1/4tsp salt, 1/8tsp pepper, 10g butter, 40g mortadella strips, 60g stracciatella/burrata, 1tsp lemon zest, 1tsp chilli honey, 1tbsp chopped pistachios.
1. Whisk eggs/milk/salt/pepper 30s till streak-free.
2. Medium heat, 20cm nonstick pan: foam butter 30s, not brown; crisp mortadella 60-90s, remove, keep fat.
3. Low-medium: add eggs, wait 10s, stir circles 45-60s, tilt to fill gaps; stop at soft curds, glossy top, pale-gold base.
4. Off heat: add meat/cheese/zest, cover 30s; fold to plate, rest 30s; top honey/nuts.
Variations: A) Swap filling: 70g drained chickpeas fried 2min in 1tsp harissa, 30g feta, 40g yogurt +1tsp mint. B) 60g pear slices fried 1min in butter, 40g ricotta, 1tbsp walnuts, 1/2tsp thyme; keep honey.
Tips: 1) Whisk 30s only: no foam to collapse. 2) Fold glossy, off heat; high heat/dry top = rubber. 3) Warm filling + room-temp cheese melt covered, no overcooking: fluffy, golden."""


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
