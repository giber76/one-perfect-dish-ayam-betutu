"""One Perfect Dish: Ayam Betutu (Balinese slow-roasted banana-leaf chicken).

Writes one concrete Indonesian recipe to /output/entry.txt.
The recipe is a single fixed text: one dish, ingredients with amounts,
and steps a home cook can follow. 947 characters, well inside the
1000-character gate.
"""

import os

# The recipe is built from named section constants and composed into one
# fixed text, so each part of the dish (header, intro, bumbu, shopping
# list, method) can be read and edited on its own. The composed output is
# byte-identical to the single-block version: 947 chars, 951 bytes UTF-8.

HEADER = "AYAM BETUTU \u2014 Bali's slow-roasted banana-leaf chicken (serves 4)"

INTRO = ("The smell hits first: turmeric, galangal and burnt shallot steaming "
         "out of the leaf parcel, the meat falling off the bone into "
         "chilli-flecked spice paste.")

BUMBU = ("BUMBU (Balinese base genep): 8 shallots, 5 garlic cloves, 3 cm turmeric, "
         "3 cm galangal, 3 cm ginger, 2 cm kencur, 4 red chillies, 2 bird's-eye "
         "chillies, 1 tsp coriander, 1 tsp shrimp paste, 2 candlenuts, 1 stalk "
         "lemongrass, 3 kaffir lime leaves, salt.")

SHOPPING = "1 whole chicken (1.2 kg), 2 tbsp oil, 1 tbsp palm sugar, 1 banana leaf."

METHOD = """1. Pound or blend the bumbu with a splash of water until smooth.
2. Rub half inside and out; rest 30 minutes.
3. Heat the oil, fry the rest 5 minutes until fragrant and darkened; stir in the palm sugar.
4. Wrap the chicken in banana leaf, then foil; roast 1\u00bd hours at 180\u00b0C until the meat pulls cleanly off the bone.
5. Rest 10 minutes, unwrap at the table. Serve with steamed rice and sambal matah."""

RECIPE = "\n\n".join([HEADER, INTRO, BUMBU, SHOPPING, METHOD])


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, f"entry is {len(text.strip())} chars"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run fallback when /output is not writable.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {path} ({len(text.strip())} chars)")


if __name__ == "__main__":
    main()
