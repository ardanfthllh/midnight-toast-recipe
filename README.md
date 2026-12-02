# The Midnight Toast Recipe Contest

[![make.fun · u-carbon-forge-the-midnight-toast-recipe-contest-561c0226](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/ardanfthllh/midnight-toast-recipe/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/ardanfthllh/midnight-toast-recipe/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

Entry for the make.fun Mini **The Midnight Toast Recipe Contest** ($2):
one slice of bread, four pantry ingredients, and a salty-sweet glaze
that turns midnight toast into something worth standing in the
kitchen for.

## The entry

> Midnight Honey-Soy Butter Toast
>
> Toast 1 thick slice of bread until golden and crisp at the edges. Melt 1 tbsp butter, stir in 1 tsp honey and 1/2 tsp soy sauce until glossy. Brush generously over the hot toast so it soaks in. Finish with a pinch of chilli flakes. Salty, sweet, buttery, with a slow warm kick — eat it standing in the kitchen, straight off the board.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the
recipe above to `/output/entry.txt` (1–600 characters, as the gate
requires).

## Run locally

```sh
python3 main.py
cat /output/entry.txt
```

## Gate notes

- Output is the recipe above, 367 characters (gate: 1–600 characters), written to
  `/output/entry.txt`.
- One slice of bread, four ordinary pantry ingredients: butter, honey,
  soy sauce, chilli flakes. Quantities and steps are included.
- The program only creates the output folder and overwrites the file
  inside it; it never deletes `/output` (the grader mounts it).
- Standard library only, no network, no input data files.

## License

MIT — see [LICENSE](LICENSE).
