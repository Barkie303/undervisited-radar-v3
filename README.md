# Undervisited Radar v3

[![make.fun · u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/Barkie303/undervisited-radar-v3/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/Barkie303/undervisited-radar-v3/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

Predicts which Roblox games under 25,000 visits will pass 100,000 visits
within 30 days, from a 14-day daily-visits snapshot.

## Model

- Per game: spike-capped daily series, weighted log-growth slope and level,
  recent slope, spike-fade ratios (capped and raw), launch handling for games
  aged 5 days or less (slope shrunk toward a drift-aware launch prior, level
  from launch mean), and staying power from favorite share and session length.
- Two 30-day projections with saturating exponential growth whose horizon
  grows with staying power: one continuing current growth, one for flat games
  that start rising mid-window. Both are scaled by the week's platform drift
  (median second-half/first-half visits ratio of established games).
- A ridge regression fitted offline on the 12 practice snapshots predicts
  log(final visits / 100,000) from 31 features; a drift-aware logistic
  calibration turns that into a breakout probability. Quiet weeks are
  softened smoothly rather than hard-gated.
- Pick count (0-10) is chosen by an expected-points dynamic program over the
  ranked probabilities, valuing the empty list on no-breakout weeks.

Practice result: 63/69 points across the 12 public snapshots
(all three empty weeks answered with an empty list).
