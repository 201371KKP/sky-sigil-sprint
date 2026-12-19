# Sky Sigil Sprint

A 45-second booth reaction mini game built for the Cloud9 x JetBrains Hackathon
(Category 3: Event Mini Game). Zero install, zero learning curve, one screen,
instant rounds — designed for a Cloud9 event booth where the line keeps moving.

**Play:** open `index.html` in any modern browser, or use the hosted demo link
on the Devpost submission. No account, install, or network access required.

## How to play

- **Solo Sprint (45 seconds):** Six original sigils (Sun, Moon, Star, Wave,
  Bolt, Gem) light up one at a time. Tap/click the glowing sigil as fast as
  you can. Correct taps build a combo (score = 10 + min(combo, 10) x 2);
  a wrong tap costs 2 seconds and resets the combo. The best score is saved
  locally, so booth visitors can chase the day's high score.
- **2P Versus:** Two players share one keyboard. When a sigil glows, Player 1
  hits **A** and Player 2 hits **L** — first reaction scores, first to 15
  points wins. Built for queue-side duels and staff-vs-fan matches.

Mouse and touch are supported for solo play. Sound is synthesized in-browser
(Web Audio); no audio files. All artwork is original canvas drawing — no
third-party IP, no Riot/Cloud9 assets, no external files or network calls.

## Methodology

Booth constraints drove every choice: rounds must end in under a minute
(45-second solo), instructions must fit in one line (tap the glowing sigil),
and versus play must work on a single shared keyboard with one key per player
(A vs L, far apart so hands don't collide). The combo/penalty pair rewards
speed but punishes random tapping, and the persistent local best score turns
a single play into a day-long booth leaderboard chase. A 350 ms round lock
plus key-repeat filtering keeps versus reactions honest (holding a key
cannot score).

## Built with JetBrains PyCharm

This project was set up and inspected with **JetBrains PyCharm** (free core
features; no trial activation, no payment). Concretely:

- PyCharm project initialization for this repository — the committed `.idea/`
  folder (module file, inspection profile, and a `SelfTest` run configuration
  for `selftest.py`) is the genuine project metadata PyCharm generated.
- PyCharm code inspection (`inspect.sh`, the IDE's headless inspection runner)
  analyzed `index.html` and `selftest.py`; the findings are committed under
  `inspection/` and were reviewed during development (e.g. unused-symbol and
  selector-efficiency warnings).
- The `SelfTest` run configuration runs `selftest.py`, a static check that the
  game's required hooks are present.

We state this exactly as it happened: PyCharm was used for project setup, run
configuration, and code inspection. No Junie/Air/JetBrains AI features were
used, and we do not claim otherwise.

## Run / test

```bash
python3 selftest.py   # static self-test
# then open index.html in a browser to play
```

## License

MIT — see [LICENSE](LICENSE).
