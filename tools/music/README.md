# The music of the radio

The pieces are written here as text: melodies, chords and rhythms in `night.py`, `rock.py`, `lofi.py`, `retro.py`, `jazz.py`, `klass.py` and `ny.py`, the patterns of a rhythm section in `sty.py`, and the studio in `eng.py` (samples through FluidSynth, synthesisers, guitar amplifiers, effects, mix and master).

```bash
apt install fluidsynth lame musescore-general-soundfont
pip install numpy scipy numba soundfile pyloudnorm mido
cd tools/music
python3 rock.py levyi    # one piece, written to levyi.wav
python3 chk.py rock      # looks for notes that fight with each other
python3 pack.py          # encodes everything and makes the packs in radio/
```

`klass.py` plays scores of the [Mutopia Project](https://www.mutopiaproject.org) that were placed in the public domain; `score.sh` turns them into MIDI files first.
