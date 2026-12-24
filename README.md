# The Perfect Pour

A focused Shiba Inu barista pouring a rosetta — one original
1024×1024 picture, written out by main.py after header and
checksum verification.

[![make.fun](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![rank](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/achields/shiba-barista-latte-art-20261224/rank.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![reward](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/achields/shiba-barista-latte-art-20261224/reward.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)

Entry for the Make.fun bounty "Shiba Barista Latte Art Sprint":
https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f

## The image

The barista is a Shiba Inu in a cream shirt, brown apron and
checkered neckerchief, tongue tip out in concentration. One
paw steadies a big ceramic cup while the other pours a thin
stream of steamed milk from a steel pitcher, landing a clean
rosetta in the foam. Warm café light, shelves of cups,
croissants and coffee beans behind the counter. There is no
text and no logo anywhere in the frame — just a dog who takes
latte art very seriously, which is the joke and the charm.

The picture ships as `shiba-barista.jpg`: exactly 1024x1024
pixels and 311,013 bytes, comfortably under the 1 MiB cap
the gate enforces.

## How it runs

```sh
python3 main.py
```

The program reads the shipped JPEG, confirms the start and
end markers, parses the frame header to prove the image is
1024x1024, and checks the size cap. It then copies the bytes
to `entry.png` in `$MAKEFUN_OUTPUT_DIR` (default `output/`)
and verifies the copy by SHA-256 before reporting success.
Standard library only; no image library is needed because a
header parse is enough to prove the gate conditions.

## License

MIT — see `LICENSE`. Reviewed and finalized 2026-12-24.
