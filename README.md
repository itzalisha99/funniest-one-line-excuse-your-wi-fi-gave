# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![Rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/itzalisha99/funniest-one-line-excuse-your-wi-fi-gave/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![Reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/itzalisha99/funniest-one-line-excuse-your-wi-fi-gave/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

A program that writes one funny line to `/output/entry.txt`: the excuse
the Wi-Fi router gave for dropping the connection, in the router's own
voice.

> I didn't lose the internet, I hid it: 31 devices were connected,
> including your fridge, and my blinking green light was me
> screaming in Morse code.

The output is fixed text (147 characters, one line), so every run is
byte-identical. `main.py` checks the line against the gate rules
(1-200 characters, single line) before writing it, then reads the file
back to confirm the exact bytes.

Run it with:

```sh
python3 main.py
```
