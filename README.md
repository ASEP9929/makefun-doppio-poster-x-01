# Doppio Poster — make.fun entry

[![make.fun](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![rank](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/ASEP9929/makefun-doppio-poster-x-01/rank.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![reward](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/ASEP9929/makefun-doppio-poster-x-01/reward.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/leaderboard)

An original poster for [Doppio](https://heydoppio.com/?ref=makefun), the AI note
taker for meetings, classes and calls — built for the
[make.fun bounty](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
"Make a Doppio poster, post it on X, win $2".

## The poster

`poster.png` (1200×1500) was rendered in-session by `render_poster.py`
(Python + PIL, Outfit + Noto Sans Bengali): the official Doppio logo drawn
exactly from the brief's SVG, a live-transcript card showing a Bangla ↔
English mid-sentence switch, and only facts from the brief — no bot joins,
audio never kept, free 2 hours a month, no card.

## The entry

The entry is the X post itself: the poster is posted natively on X from a
public account with the sponsor's caption and a make.fun play code, and
`POST.json` names the post. `main.ts` (Node 22) only copies `POST.json` to
`/output/POST.json`, where the house gate reads it. Places go by the post's
likes + reposts + quotes at the deadline (30 Nov 2026 00:00 WIB).

`POST_TEXT.md` holds the exact text to post (sponsor caption + play code).
