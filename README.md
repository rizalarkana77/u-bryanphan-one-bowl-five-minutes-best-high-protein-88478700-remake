# One Bowl, Five Minutes: Best High-Protein Snack (remake)

![make.fun badge](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.svg)
![rank](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/rizalarkana77/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700-remake/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/rizalarkana77/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700-remake/reward.svg)

Remake entry for the make.fun competition
[One Bowl, Five Minutes: Best High-Protein Snack](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700).

The one-line recipe:

> 45g protein, 5 min: crisp 120g cooked beef mince, melt 40g
> cheddar over it; pile on lettuce, pickles, tomato & onion,
> drench in 80g yogurt burger sauce. Cheeseburger, spoonable.

The first entry went cold and fresh (cottage cheese and chicken)
and ranked outside the winners, so this remake changes lane
completely: warm, melty, and built on the flavour people
actually crave — a cheeseburger. Leftover cooked beef mince
crisps in a pan in about two minutes, cheddar melts over it,
and the bowl is finished like a burger: lettuce, pickles,
tomato, onion and a yogurt burger sauce (Greek yogurt,
ketchup, mustard, pickle brine). No bun and no raw-meat
cooking time, so five minutes is honest. Protein math: 120g
cooked lean beef mince is about 31g, 40g cheddar about 10g
and 80g Greek yogurt about 8g — roughly 49g, so the 45g
claim is conservative.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the entry —
exactly one line, the whole file within 180 characters, the
protein and time claims and both protein sources named — then
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output`). Deterministic: identical bytes every run.

## License

MIT — see [LICENSE](LICENSE).
