# Fastest Run-Length Decoder

Chunked struct-pack run-length decoder for Python 3.13, built for the
make.fun bounty below. The input line itself becomes the pack format:
letters translate to `s`, the format rotates by one byte so each count
precedes its `s`, and prebuilt per-letter run strings are selected with
`itemgetter` and truncated to each count by one pack call per chunk.
Output chunks go out with a single `writev`.

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/hioraeriska/rledec7/rank.svg)](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/hioraeriska/rledec7/reward.svg)](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Bounty: https://make.fun/competitions/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8
