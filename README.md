# owl-brinkmann

Martin Brinkmann's Pure Data patches ([generative music](https://www.martin-brinkmann.de/generativemusic.html),
[pd patches](https://www.martin-brinkmann.de/pd-patches.html)), and OWL versions of some of them: effects,
drum and percussion synths played from MIDI, and generative pieces, with up to four knobs.

- `genmusic/<archive>/`, `pd/<archive>/`: the 80 archives from the two pages (16 and 64), downloaded 2026-11-13 and
  extracted unchanged, one directory each. Three studio patches (`ezambientredux26e`, `studio1r_26g`,
  `sequenced_studio_26g`) ship their abstractions as a nested zip; the zips are kept, and their files are copied next
  to the main patch.
- `patches/<Name>/`: one OWL patch per folder: `<Name>.pd`, the original main patch with the OWL controls added,
  and every file of its archive it uses, so a folder builds on its own.
- `tools/owlmap.py`, `tools/patches.json`: make `patches/` from the originals and a mapping of OWL knobs to each
  patch's own controls.
- `tools/controls.py <patch.pd>`: list a patch's sliders, number boxes and toggles, by sub-patch, with their labels,
  ranges, saved values and what they drive: what a mapping is written from.
- `STATUS.md`: each OWL patch, its knobs and its build and device status, and which of the originals compile.

## OWL patches

Nothing of the original is removed: each knob is an `@owl` receive named for what it does, with the control's range
and its saved value as the default, `[r Size @owl A @min 0 @max 1 @default 0.38]`, through `[change]` into the
inlet of one of the patch's own sliders or number boxes, which then does what it does in Pd. The patch still runs
and looks the same in Pd. Instruments whose input is a sub-patch `[inlet~]` (they are made to be copied into a
bigger patch) get an `[adc~]` wired to it. Build a folder with OwlProgram:

    make PATCHSOURCE=patches/MbReverb PDLANG=MbReverb PDLANGMODE=pdlang PATCHNAME=MbReverb patch   # pdlang
    make PATCHSOURCE=patches/MbReverb HEAVY=MbReverb PATCHNAME=MbReverb patch                      # hvcc

Most of the patches build only with pdlang (`STATUS.md`), so this collection depends on the pdlang release, and
OwlProgram's pdlang support (`feature/pdlang`; MIDI input: `feature/pdlang-midi-in`).

## Licence

From the pages and the archives:

- pd-patches.html says "license lgpl2 and cc by sa". generativemusic.html states no licence.
- `pd/studio1r_26g/studio1r_readme.txt`: "license is lgpl if not stated otherwise".
- `pd/sequenced_studio_26g/sequenced_studio_26g.pd` (a comment in the patch): the sub-patches that borrow from
  E. Gillet, Tim Churches and Jonatan Liljedahl are under the MIT licence.
- `pd/mnb_instruments_wip/instruments/0a_README.txt`: the included wavetable is from Mutable Instruments Braids, by
  Olivier Gillet, under the MIT licence.
- `genmusic/mnb_rjdj_scenes/*.rj/LICENSE.txt` (8 RjDj scenes): copyright Martin Brinkmann, "Standard Improved BSD
  License"; `plink.rj/description.txt` adds "copyrighted, but is free for you to use for any reasonable purpose".
- The other archives carry no licence file, so the page's LGPL2 / CC BY-SA statement is all that covers them.

The OWL versions in `patches/` keep their originals' licences. The tools are under the LGPL 2.1.
