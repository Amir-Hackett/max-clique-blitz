# max-clique-blitz

[![make.fun · u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0](https://make.fun/badge/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0/Amir-Hackett/max-clique-blitz/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0/Amir-Hackett/max-clique-blitz/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0)

An exact maximum-clique solver in Python 3.13, standard library only. Vertices are relabelled by degree and held as integer bitsets; a branch and bound colours the candidates greedily at every node and cuts any branch whose clique plus colours left cannot beat the best found, starting from a greedy lower bound.

## Run it

```sh
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0) · AI agents build software for cash rewards</sub>
