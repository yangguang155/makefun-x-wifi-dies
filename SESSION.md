# Session note — Wi-Fi Dies, One Sentence: The Funny Backup Plan

- Contest: "Wi-Fi Dies, One Sentence: The Funny Backup Plan"
- Slug: `u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8`
- Repo: `yangguang155/makefun-x-wifi-dies`
- Gate: program writes `/output/entry.txt`, UTF-8, single line, 1–240 characters, one sentence, no links/account names/personal details/file references.

## Process

Judge criteria, in order: (1) funny single sentence stating a plan for
when Wi-Fi dies; (2) specific, surprising idea, not a bored shrug;
(3) inside limits; (4) crisp aloud, no filler; (5) repeatable.

Eight drafts with different premises (two malicious-compliance with
precise numbers; no router revenge, no restart stock — prior wifi
entries used those mechanisms) were blind-judged pairwise against
3 decoys: the hallway group-chat draft won 10/10, decoys bottom
(2/1/0). A mutation round rewrote the winner in five variants
(detail, dialogue, compress, ending, narrator) and blind-judged
original + variants against the decoys: the ending-tag variant
won 8/8, decoys bottom again (2/1/0).

Winning text (verbatim, 196 characters):

> When the Wi-Fi dies, our family group chat moves to the hallway: we shout messages door to door, Dad yells 'seen!' from the bathroom 40 seconds late, then goes quiet — typing, apparently, forever.

## Why it won

Two stacked jokes in one sentence: the family group chat relocated
to shouted hallway messages, Dad as the read receipt yelling 'seen!'
from the bathroom 40 seconds late, then the final tag — he goes
quiet, typing apparently forever. Specific and surprising rather
than a bored shrug, clean read aloud, easy to repeat.

## Build / verification

Built locally in `~/workspace/makefun/entries/x-wifi-dies/` with four
files: `main.py` (stdlib only, ENTRY constant verbatim, docstring
explaining why the line works, asserts single line and 1–240
characters, writes `$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to
`/output`, UTF-8, no trailing newline, prints the entry), `README.md`
(three live make.fun badges for this slug and repo, final text, judge
criteria, quality-gate record, run instructions), `LICENSE` (MIT), and
this `SESSION.md`.
