a (slightly idiosyncratic) collection of granular sampleloops, synths, audioplayers and noisegeneators
with midi- and parameter looping.

the initial idea in 2014 was to have a set of instruments to imediately start
improvising/playing live. "hit record, play, hit stop". this
is still possible with my current "studio 1", but things got
more complex, which usually means:
"set things up for some minutes (1...20), repeat rec/play/stop
until i am happy with the song ;-)"
the redux version is a bit a return to the original idea, more
tailored to improvisation-

a main patch with 4 diskstreaming loop-players,
3 granulators, 1 sample-chopper, 4 loopable multi fx,
3 other fx and a mono and a poly synth (sampleplayer). 

mostly taken from my instrument-collection, no real documentation yet...
since i started forgetting some details, i made some doc in this document.

wants command external. (for unique filenames)
and the sfz-soundplayer needs the else library.
the abstractions are only needed if the mnb-instruments-path (with all
my abstractions) is not available.

this "studio" was made for my own needs, and is maybe not
that usefull for others as it is. but can of course be 'ripped
apart' (license is lgpl if not stated otherwise) with some changes
concerning the global variables. (and file path in the sfz player)

most instruments can be easiely copy/pasted, if you want one more granultor for example.
unlike fx, where only 7 are possible.

there are a few not so obvious peculiarties though:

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
except the "modulation-patches".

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

-soundgenerators and loopers can be transposed using internal midi, the midi-id is for tp only, what
notes is concerned, thus no melodic stepsequencers in this studio!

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
or just to better distinguish the synths parameters.


works with pd current (version used is 0.56), uses vanilla only (except 'command' and 'else/sfz')
works (almost, adapt to your own samplepath/sfz lib) 'out of the box' on macos too (win still not tested)

8/2026 more fixes, a few additions and changes

