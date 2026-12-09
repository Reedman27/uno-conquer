# UNO-CONQUER

[![License: UNO Reverse Public License](https://img.shields.io/badge/license-UNO%20Reverse%20v4.20-red.svg)](LICENSE)
![Python 3](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Quality: jank](https://img.shields.io/badge/quality-certified%20jank-orange)

**UNO-CONQUER is the bad old version of World Conqueror.** One file, 176 lines,
twelve countries, thirty turns, and an AI that does random stuff with no
strategy, no thinking, nothing. It's missing like 15 features from the real
game, and that's kind of the point.

| | |
|---|---|
| **Play it** | `python3 uno-conquer.py` |
| **Play the real one** | [World Conqueror](https://github.com/Reedman27/World-conquer) |
| **Read the license** | [UNO Reverse Public License v4.20](LICENSE) (you've been warned) |

---

## Features

- **12 countries:** USA, Canada, Mexico, China, Russia, France, Germany, Japan,
  Brazil, India, UK and Australia, each with an army and some money
- **Attack:** both sides roll their army ×0.7–1.3. Win and you take *everything*.
  Lose and you lose 20% of your army
- **Build:** 2 money per soldier
- **Ally:** they always say yes. It doesn't actually do anything yet
- **Merge:** combine with an ally into a brand-new hyphenated nation
- **Income:** everyone gets 10% + 5 money every turn. No upkeep, no nothing
- **AI:** 40% chance to attack someone random, 30% chance to build, otherwise
  it's lazy

## How to play

You need Python 3. Nothing else.

```bash
git clone https://github.com/Reedman27/uno-conquer.git
cd uno-conquer
python3 uno-conquer.py
```

Pick your country by name or short code (`usa` or `US`), then each turn type
one of:

| Command | What it does |
|---|---|
| `attack` | Pick a target and roll the dice |
| `build` | Buy soldiers at 2 money each |
| `ally` | Make a friend (who will not help you) |
| `merge` | Fuse with an ally into one country |
| `status` | Show everyone who's still alive |
| `exit` | Rage quit |

Typing anything else loses you the turn. Survive 30 turns to win, sort of.

---

## Contributing

Pull requests that make it *less* janky are welcome, but honestly the
[real game](https://github.com/Reedman27/World-conquer) is where the
improvements go.

## Bugs and support

- **Found a bug?** It's probably a feature. [Open an issue](https://github.com/Reedman27/uno-conquer/issues) anyway.
- UNO-CONQUER is a personal project kept around for fun. There is no support
  SLA, and there never will be.

## Project status

Finished, in the sense that it will never get better. Kept as a museum piece.

## License and credits

UNO-CONQUER is released under the **UNO Reverse Public License, version 4.20**.
See [LICENSE](LICENSE). The source file warns that this technically means your
terminal is now licensed under it too. Not my problem lol.

Made by Reedman27, © 2026.
