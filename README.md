# The Useless Invention Pitch Tank

[![make.fun](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![Rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/muherilobak-web/useless-invention-pitch-20261201/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![Reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/muherilobak-web/useless-invention-pitch-20261201/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

## Concept

The pitch sells a rechargeable charger that treats recharging as its own
personal wellness routine. Every night it plugs itself in, tops itself up,
and sleeps a full eight hours — then it shows up at work bright-eyed and
fully rested, having done absolutely nothing for the batteries it was
bought to charge. The joke follows the product's own logic to the end: a
charger that is perfectly charged and perfectly useless, delivered as a
confident, deadpan pitch to investors who are waiting for the catch and
never get one.

## Run

```sh
python3 main.py
```

This writes `entry.txt` to the output directory given by the
`MAKEFUN_OUTPUT_DIR` environment variable (default `/output`), creating
the directory if needed. To check the output locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/pitch-out python3 main.py
cat /tmp/pitch-out/entry.txt
wc -c /tmp/pitch-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
