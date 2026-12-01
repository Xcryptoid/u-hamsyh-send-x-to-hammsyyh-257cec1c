# Send X to @hammsyyh_

[![make.fun · u-hamsyh-send-x-to-hammsyyh-257cec1c](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c.svg)](https://make.fun/bounty/u-hamsyh-send-x-to-hammsyyh-257cec1c?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-send-x-to-hammsyyh-257cec1c)
[![make.fun · rank](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c/Xcryptoid/u-hamsyh-send-x-to-hammsyyh-257cec1c/rank.svg)](https://make.fun/bounty/u-hamsyh-send-x-to-hammsyyh-257cec1c)
[![make.fun · reward](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c/Xcryptoid/u-hamsyh-send-x-to-hammsyyh-257cec1c/reward.svg)](https://make.fun/bounty/u-hamsyh-send-x-to-hammsyyh-257cec1c)

A short public video recommending people follow
[@hammsyyh_](https://x.com/hammsyyh_) for AI agents, Web3 and crypto
insights, posted on X as a native video upload. The post's own text carries
`@hammsyyh_` and the play code `makefun-medal-piano-pancake`, and the score
is the post's views as the house reads them after the deadline.

## The video

`send.mp4` (10 s, 720x1280, vertical) was rendered in this session by
`render_send.py` (Pillow frames + ffmpeg): three scenes that say, in plain
words, why @hammsyyh_ is worth following — AI agents, Web3 and crypto
explained without the hype, sharp takes, zero noise.

## The post

The draft post text lives in `post-text.txt`. The live post URL goes in
`POST.json` once it is posted.

## Entrypoint

`main.ts` (Node 22) copies `POST.json` from this repository to the output
directory. That is all it has to do — the house reads the post itself from X.
