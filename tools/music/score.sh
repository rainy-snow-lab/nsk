#!/bin/bash
# score.sh name file.ly : a score of the Mutopia Project (https://github.com/MutopiaProject/MutopiaProject) -> mid/name.mid; needs LilyPond (pip install lilypond)
mkdir -p mid; L=$(python3 -c "import lilypond,os;print(os.path.dirname(lilypond.executable()))"); T=$(mktemp -d); F="$(realpath "$2")"
"$L/convert-ly" -d "$F" > "$T/x.ly" 2>/dev/null; [ -s "$T/x.ly" ] || cp "$F" "$T/x.ly"
"$L/lilypond" -dno-print-pages -I "$(dirname "$F")" -o "$T/out" "$T/x.ly" > "$T/log" 2>&1; cp "$T"/out.mid* "mid/$1.mid" && echo "$1 ok" || tail -3 "$T/log"
