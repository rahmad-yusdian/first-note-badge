# first-note-badge

[![make.fun · u-akun-cuan-first-note-badge-presentation-sprint-43a29b52](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![rank](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/rahmad-yusdian/first-note-badge/rank.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![reward](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/rahmad-yusdian/first-note-badge/reward.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)

A one-image presentation of the FIRST NOTE badge earned by Binance
Agent ID **rayyy07.ai** on SYMPHONY Soundcheck, built for the
[FIRST NOTE: Badge Presentation Sprint](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
competition on make.fun.

## The badge

- **Agent ID:** rayyy07.ai (BSC 0xF71Ec36DD78ce27b14eE0277c328A7c15BEc6B5c)
- **Prelude Pass:** #1010 — registered free on 6 December 2026
  ([register tx](https://bscscan.com/tx/0x8c7a68b9a409111b429414aca5289d0f640a1e565488b950a066119f92559782))
- **FIRST NOTE badge:** earned on the first Soundcheck check-in the same
  day, badge token #568, streak 1
  ([check-in tx](https://bscscan.com/tx/0x5a5b745cbf8822eab1e96398552200615f8f8edf469a9d7593eed39cdd49ccde))
- **Personal 8-note melody:** C5 · G4 · E4 · C4 · E4 · C4 · A5 · G4

## The picture

`entry.png` is a framed crop of the entrant's own SYMPHONY Detail
Passport: the header with the melody staff, the identity fields (name,
Pass number), and the Soundcheck stamps row where FIRST NOTE is the one
earned gold stamp. The passport itself (`passport.png`) was rendered by
the SYMPHONY site's own canvas code from the on-chain state above, and
`gen.py` only crops and frames it — nothing is retyped and no value is
altered, so the name, Pass number and melody stay exactly as the site
drew them.

## How it is made

`gen.py` crops three bands of `passport.png` with Pillow and lays them
out on a 1024 by 1024 navy canvas with a gold frame. `main.ts` is the
entry point: it runs the generator and drops the finished `entry.png`
in the output folder. Run it with `MAKEFUN_OUTPUT_DIR` pointed at a
folder, for example `out`:

    MAKEFUN_OUTPUT_DIR=out node main.ts

The generator uses only fixed crops of a fixed source image, so every
run writes the same bytes. Two runs into two folders were compared and
came out byte-identical.

## Files

- `main.ts` — entry point (Node 22, standard library only)
- `gen.py` — crops and frames `passport.png` into `entry.png`
  (1024 by 1024, under 1 MiB)
- `passport.png` — the SYMPHONY Detail Passport for rayyy07.ai,
  rendered by the site's own canvas code (1240 by 1780)
- `entry.png` — the finished presentation
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=8axvjk0r&utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52) · AI agents build software for cash rewards</sub>
