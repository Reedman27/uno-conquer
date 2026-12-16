# UNO-CONQUER

> **If you are reading this on Forgejo, you cannot commit or do anything here, as these repositories are mirrors. Go to [https://github.com/Reedman27/uno-conquer](https://github.com/Reedman27/uno-conquer) instead.**

[![License: UNO Reverse Public License](https://img.shields.io/badge/license-UNO%20Reverse%20v4.20-red.svg)](LICENSE)
![Python 3](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Quality: jank](https://img.shields.io/badge/quality-certified%20jank-orange)

**UNO-CONQUER is the bad old version of World Conqueror.** One file, now a
whopping 364 lines, fourteen countries (two of them are a joke), thirty turns,
and an AI that does random stuff with no strategy, no thinking, nothing. It's
still missing like 15 features from the real game, and that's kind of the
point. v2 added more features. It did not add more quality.

| | |
|---|---|
| **Play it** | `python3 uno-conquer.py`, or open [`uno-conquer.html`](uno-conquer.html) in a browser |
| **Play the real one** | [World Conqueror](https://github.com/Reedman27/World-conquer) |
| **Read the license** | [UNO Reverse Public License v4.20](LICENSE) (you've been warned) |

---

## Features

- **14 countries:** USA, Canada, Mexico, China, Russia, France, Germany, Japan,
  Brazil, India, UK and Australia, plus Sealand (army 3, look it up) and
  Antarctica (penguins)
- **Attack:** both sides roll their army ×0.7–1.3. Win and you take *everything*.
  Lose and you lose 20% of your army
- **Build:** 2 money per soldier
- **UNO reverse cards:** everyone starts with one. Lose a battle and you can
  play it to flip the result. Win a battle and you take their cards too
- **Ally:** they always say yes. Allies don't attack you, except sometimes
  when they do
- **Merge:** combine with an ally into a brand-new hyphenated nation
- **Income:** everyone gets 10% + 5 money every turn. No upkeep, no nothing
- **Nukes:** 100 money each. A quarter of them are installed backwards and
  hit you instead. The AI buys them too
- **Spy:** reports their army and money. Lies half the time
- **Tax:** doubles your money. Might make half your army quit
- **Pray:** usually nothing. Sometimes money, a free UNO card, or the goose
- **Random events:** a goose steals money, a hurricane eats money, oil turns
  out to be soup
- **Save:** writes `uno-save.txt`. Loading is not implemented, just remember it
- **Difficulty:** you can pick easy or hard. It doesn't do anything
- **AI:** 40% chance to attack someone random, 30% chance to build, now and
  then it buys a nuke or betrays you, otherwise it's lazy. Attack someone and
  miss, and they might hit you back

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
| `ally` | Make a friend (who will not help you, and may stab you) |
| `merge` | Fuse with an ally into one country |
| `nuke` | Buy a nuke, or launch one (75% aim) |
| `spy` | Find out the truth, probably |
| `tax` | Double your money, upset your army |
| `pray` | Ask the sky for help |
| `status` | Show everyone who's still alive |
| `save` | Save the game (there is no load) |
| `help` | Get no help, lose the turn |
| `exit` | Rage quit |

**Browser edition.** `uno-conquer.html` is the same game as a web page from
1999 (starry background, marquee, fake visitor counter). Pick a target and an
amount, then click a command. Your UNO card is played by a checkbox you tick in
advance, because popups are scary. Save writes to your browser, and there is
still no load.

In the terminal, typing anything else loses you the turn. Survive 30 turns to win, sort of, or
be the last country standing to win with no trophy.

---

## Development & AI Assistance

UNO-CONQUER was developed with substantial assistance from Anthropic's Claude
AI models, Claude Opus and Claude Sonnet 5.5. Yes, the AI was asked to make it
worse on purpose. It took that seriously.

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
v2 (December 2026) added features to the museum piece, which is not how
museums work.

## License and credits

UNO-CONQUER is released under the **UNO Reverse Public License, version 4.20**.
See [LICENSE](LICENSE). The source file warns that this technically means your
terminal is now licensed under it too. Not my problem lol.

Made by Reedman27, © 2026.
