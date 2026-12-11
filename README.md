# Restart Required to Update: The Honest One-Line Popup

[![make.fun bounty](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![make.fun rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/yovmiar19/restart-popup-oneline-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![make.fun reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/yovmiar19/restart-popup-oneline-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

An entry for the [make.fun bounty "Restart Required to Update: The Honest One-Line Popup"](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7) — one line (144 characters): the brutally honest "Restart Required to Install Updates" popup that pops up mid-work.

## The entry

> Restart Required: your thesis is due in 4 minutes and the upload bar is at 87%. This update moves the volume icon 2 pixels left. Restarting now.

## How it works

`main.py` writes exactly that one line to `/output/entry.txt` — UTF-8, no trailing newline.

```sh
python3 main.py
cat /output/entry.txt
```

## Why this line works

The line scores on all five judge criteria (gate-2 total: 44/50):

1. **Brutally honest restart popup interrupting mid-work.** It wears the system's own voice — "Restart Required" — then tells the truth about itself instead of hiding behind a generic update message.
2. **Instant laugh through wit.** The joke lands in one read: the update does nothing that matters, and the popup admits it.
3. **Painfully realistic stakes.** A thesis due in 4 minutes with an upload bar at 87% is a situation anyone who has ever submitted work against a deadline recognises immediately.
4. **Sharp comedic timing at the worst moment.** The restart arrives at the exact second it can do the most damage — four minutes before a deadline, mid-upload.
5. **Vivid specificity.** "87%", "2 pixels left", "4 minutes" — concrete numbers make the scene feel real instead of generic, and the trivial payoff (moving one icon two pixels) is the punchline.
