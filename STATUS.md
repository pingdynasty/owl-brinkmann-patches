# Status

Builds: OwlProgram, `PLATFORM=OWL1` and `OWL3`, with hvcc 0.17.3 (Heavy) and with pdlang (999bda27, not yet
released, `-fcompat=pdlang`). Sizes are the patch binaries in bytes. None of these is tried on a device yet.

## OWL patches

The defaults are the controls' saved values, unless a row gives one.

| Patch | Original | A | B | C | D |
|---|---|---|---|---|---|
| MbReverb | `pd/mnb_instruments_wip/instruments/reverb3s.pd`, Pd's `rev3~` with a size control | Size 0..1 | Damping 0..1 | Liveness 0..1 | Crossover 0..1 |
| MbPhaser | `.../phaser1m.pd`, the Pd documentation's phaser (mono; input added) | Rate 0.05..5 Hz | | | |
| MbAutoPan | `.../autopan1.pd` | Rate 0.1..30 Hz | Depth 0..0.5 | | |
| MbNoiseFilter | `.../noisefilter1.pd`, filtered noise pulses | Rate 150..15 ms between pulses | Resonance 0..1 | Envelope (filter) 0..-10000 | Modulation 1..3 |
| MbHihat | `.../ahihat2v.pd`, a sum of square waves; MIDI notes | Decay 1.27..5000 ms | Tune 0..2 | | |
| MbKick | `.../akick2.pd`, 909-ish kick; MIDI notes | Pitch 0..64 (MIDI note) | Decay 10..800 ms | Sweep 0..127 (start pitch, MIDI note) | Drive 1..5 |
| MbElectroPerc | `.../electroperc1.pd`; MIDI notes; the second voice's controls | Pitch 0..8000 | Decay 2..999 ms | Modulation 0..8000 | Noise 0..99 |
| MbSprayLoops | `genmusic/sprayloops/sprayloops.pd`, a generative piece through two beat delays | Feedback (first delay) 0..0.95 | Mix (first delay) | Feedback2 (second delay) 0..0.95 | Mix2 (second delay) |

## Builds

| Patch | hvcc OWL1 | hvcc OWL3 | pdlang OWL1 | pdlang OWL3 |
|---|---|---|---|---|
| MbReverb | too large (8.2 KB over) | 74,012 | 41,188 | 37,204 |
| MbPhaser | fails (1) | fails (1) | 20,724 | 18,676 |
| MbAutoPan | 23,004 | 20,284 | 28,916 | 27,124 |
| MbNoiseFilter | 31,348 | 28,228 | 31,476 | 29,044 |
| MbHihat | 41,076 | 38,196 | 24,964 | 22,108 |
| MbKick | 31,524 | 28,468 | 33,292 | 30,380 |
| MbElectroPerc | 61,820 | 58,316 | 35,332 | 33,316 |
| MbSprayLoops | refused (2) | refused (2) | too large (13.6 KB over) | 69,108 |

1. hvcc generates C that does not compile: `'__hv_var_k_i' was not declared in this scope`.
2. hvcc: `There is a missing required argument named "delay"` (a `delread~` without a delay time).

Notes:

- **MIDI**: MbHihat, MbKick and MbElectroPerc play from `[notein]`. Their pdlang builds need OwlProgram's MIDI input
  for pdlang (`feature/pdlang-midi-in`), which is not yet tested on a device.
- **Not yet checked by ear**: the knob ranges are the controls' own; listen to each patch before publishing.
- **Next**: more of the instruments and generative pieces that compile (below), a Push mapping for the drum
  synths' trigger buttons, and the device runs.

## The originals

`compile.tsv`: each playable main patch (202 of the 312 main patches have a `dac~`) compiled with pdlang 999bda27
for the Cortex-M4 (`-c --target=thumbv7em-none-eabihf -O2`) in its two modes, with the first error of each refusal.

- 51 compile in at least one mode: 49 in pdlang mode, 13 in hvcc mode. Of the 49, 42 are in `pd/` (most of them instruments
  in `mnb_instruments_wip/instruments/`), 7 are generative pieces in `genmusic/`.
- The commonest refusals in pdlang mode: `playlist` (34), an abstraction or external none of the archives
  contains; `block~` reblocking or resampling (21) or a `block~ 1` canvas (12); `rev2~` (7, also missing); a
  reblocking `switch~` (6); `soundfiler` (6).
