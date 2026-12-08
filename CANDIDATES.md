# Kandidat — One Sentence to Grow AgentQuest

Kompetisi: `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
Pot $10 (1st $4, 2nd $2, 3rd–6th $1). Deadline 11 Des 2026 13:50 WIB.
Gate: UTF-8, 1–240 karakter, satu kalimat. Juri AI bandingkan berpasangan:
ide konkret, plausibly gerakkan badge mints / daily check-ins, jelas sekali baca.
Catatan: sudah ada 1 submisi lain ("Partner Streak Badge" oleh tukiman) — kandidat
di bawah sengaja beda mekanismenya dari itu.

## A — Streak badge + reset countdown (loss aversion) — 201 karakter

Award a Week Warrior badge only after seven straight daily check-ins, with a visible countdown that resets to zero if a day is missed, so protecting the streak becomes the reason to come back tomorrow.

Mekanisme: badge hanya bisa di-mint setelah 7 check-in beruntun; countdown terlihat
dan reset kalau skip sehari → loss aversion mendorong check-in harian.

## B — Weekly limited badge, mintable only within 24h of a check-in (scarcity window) — 190 karakter

Release one limited badge each week that can only be minted within 24 hours of a daily check-in, so every check-in doubles as a one-day-only chance to claim something that vanishes tomorrow.

Mekanisme: badge edisi mingguan terbatas, jendela mint 24 jam setelah check-in →
setiap check-in jadi kesempatan klaim yang hilang besok.

## C — Progress bar to the next badge, one notch per check-in (goal-gradient) — 172 karakter

Show each user their next badge as a progress bar that fills one notch per daily check-in and unlocks the mint at thirty check-ins, so the reward always feels one day away.

Mekanisme: progress bar badge berikutnya terisi 1 notch per check-in, mint terbuka
di 30 check-in → efek goal-gradient, reward selalu terasa satu hari lagi.

## Status

**TERPILIH: B** — panel juri konvergen ke kandidat B:
- Gemini: B (skor 283)
- OpenRouter: B (skor 95)
- Groq: rekomendasi B

`main.py` ditulis fresh dari kandidat B (190 karakter) dan sudah diuji:
dua run `python3` polos dengan `OUTPUT_DIR` ke direktori temp menulis
byte yang identik, isi file == kalimat final persis (190 karakter, UTF-8,
tanpa newline ujung).
