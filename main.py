"""Write one concrete Indonesian recipe to /output/entry.txt."""

import os

TEXT = (
    "Soto Ayam Lamongan (Serves 4): Simmer 500 g bone-in chicken thighs in "
    "1.5 L water with 2 stalks bruised lemongrass, 3 cm galangal, 2 bay leaves "
    "and 1 tsp turmeric for 35 minutes until tender; shred the meat and keep "
    "the golden broth. Fry a paste of 6 shallots, 4 garlic cloves, 3 "
    "candlenuts, 2 cm ginger and 1 tsp coriander in 2 tbsp oil for 3 minutes, "
    "then stir it into the broth with 1 tbsp fish sauce and salt to taste. "
    "Serve over 200 g rice vermicelli with the shredded chicken, bean sprouts, "
    "a halved boiled egg, celery and fried shallots; finish with lime, sambal "
    "and a spoonful of koya - crushed prawn crackers pounded with fried "
    "garlic. The broth is clear, fragrant and peppery; the koya melts in and "
    "turns every spoonful rich, savoury and deeply comforting."
)


def main():
    data = TEXT.rstrip("\n")
    if not data.strip():
        return
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    targets.append(os.path.join(here, "entry.txt"))
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(data)
            try:
                os.chmod(path, 0o644)
            except OSError:
                pass
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
