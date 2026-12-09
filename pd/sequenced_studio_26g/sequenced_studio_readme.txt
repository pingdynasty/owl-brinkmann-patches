a kind of song-template.
derived from my studio1, but more focused on midi/synths.
not so much for directly start playing, but setting up a studio, "groovebox".

save, close and reload to properly init all synths after c/p.

works with pd >=0.56, uses vanilla only (except 'command' and 'else/sfz')
works (almost, samplelib...) 'out of the box' on macos too (win still not tested)




// copied from my "studio1"-readme
-------------------------------
-there is no explicit mixer!: every soundgenerator has a volume fader with midi-learn
and a (colorcoded) destination aka channel or bus (0..7).
-------------------------------

-a few global variables are used (global to the patch, except "transpose"),
most global variables are 'documented' in the global-subpatch.

-a global metro is used for screenupdates of midi ctls etc.
usefull for non accelerated graphicscards (works at a slower rate and saves cpu,
was essential for my old amd card, where the acceleration for drawing rectangles did not work,
probably not longer needed...)

-midi channels for "remote" (midi faders) are set in the global subpatch.
xy-pad and kb-input is set there too (default ch 3).

-all eventrecorders are local to the synth/sampler/... which they are controling.
makes starting a recording more iemmediate (no routing setup).
except the "modsequencers".

-the midilooprecorders do not follow the global tempo. (have a fixed absolute time based tempo,
never used tempo changes in my impro-sets)

-dac channels are set in the "out0rec" "adcin" and "pfl" subpatches

-resampling (of the whole patch) is set in adc patch (with a simple hi/lo filer)
(re)sampling of the filebrowsers output is always on by default.

-default audio file locations are set in the samplebrowser subpatch.
(these need to be changed for any individual 'installation'!)

-the get bpm from length function (orange button in pulse) uses the last soundfilelength,
or the last used focus (claim filebroser, or claim midi keyboard) if it works...

-should work out if the box with nanokontrol2 and nanopad (set up the cc for the pad first)

- bug: all "midi loopers" need a 'start-message' (red button in pulse subpatch) if loaded from a saved patch(state).
(my "impro-patch" was never meant to save states)
if eventloop length is changed, it needs resyncing.

-there is a global clock, but no "songposition". after changing seq length or divs it might be
necessary to (locally) resync (the "s" button), or press the red pulse button (and light red to update tempo)
syncing is a little special and might change in the future...

-many instruments have a uniqe id for internal midi, top left position, light green number.
some have 2 ids, one for transposing only

-paramters for internal midi-modulation are 'documented' in the respective patches. (usually starting from 2..n, have nothing to do with 'real midi')).
1 is reserved for modwheel, for historical reasons.
much fewer than the synths paramters, but growing, i hope


colorcoding:
bright green toggle enables or disables a subpatch.

light green refers to everything to do with sync. (and sometimes midi)
and small light green toggles (with an L) enable midi-learn.
bug(ish): midi learn buttons save their (init)state, workaround: do not save the patch while learning.

bright dark red means recording, whether it is audio or midi/events.
in general,the redder, the more destructive.

the radios for audiorouting change their color according to the channel.
there are 8 audio/fx routes (colorcoded and with numbers 0..7)

light grey faders ar often used as progress-bars, or for displaying values,
not as controls. (can set static values for the xyfx though)

light violet bangs connect the samplebrowser, to load audio into the respective player,sampler,whatever.

light blue toggle has to do with "pre listening" on headphones, sec. audio out.

individual synths may have different colorcoding, specific to the synth,
or just to better distinguish the synths parameters
//

the main difference to my "studio1" are the local loopers vs internal midi here.
it is more flexible, but takes longer to set up.

work in progress.
10/26 replaced broken mono-line with new one, other fixes hopefully fixed the sync problem
