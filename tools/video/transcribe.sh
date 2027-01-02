#!/usr/bin/env bash
# Transcribe a video and sample frames from it, for writing up a page.
#
#   tools/video/transcribe.sh VIDEO [OUTDIR]
#
# Needs: brew install ffmpeg whisper.cpp, plus the two models in $MODEL_DIR:
#   ggml-large-v3-turbo.bin  https://huggingface.co/ggerganov/whisper.cpp
#   ggml-silero-v5.1.2.bin   https://huggingface.co/ggml-org/whisper-vad
# Native rather than Docker: a container on macOS cannot use the Apple GPU.
#
# Output goes outside the repo by default (the repo is public and the video is
# someone else's work): transcript.{txt,srt}, frames/, sheets/.
#
# Environment: EVERY (seconds between frames, 10), PROMPT (vocabulary hint),
# LANGUAGE (en), MODEL_DIR.
set -euo pipefail

video=${1:?usage: transcribe.sh VIDEO [OUTDIR]}
name=$(basename "${video%.*}")
out=${2:-$HOME/Documents/video-notes/$name}
every=${EVERY:-10}
models=${MODEL_DIR:-$HOME/.cache/whisper.cpp}
prompt=${PROMPT:-"Split-cane bamboo fly rod building. Graphite ferrules, male, female, mandrel, prepreg, carbon fiber, epoxy, thousandths of an inch, sixty-fourths, taper, nickel silver."}
whisper="$(brew --prefix whisper.cpp)/bin/whisper-cli"

for f in "$models/ggml-large-v3-turbo.bin" "$models/ggml-silero-v5.1.2.bin" "$video"; do
  [[ -f $f ]] || { echo "missing: $f" >&2; exit 1; }
done
mkdir -p "$out/frames" "$out/sheets"

echo "== audio"
ffmpeg -v error -y -i "$video" -vn -ac 1 -ar 16000 -c:a pcm_s16le "$out/audio.wav"

echo "== transcript"
"$whisper" -m "$models/ggml-large-v3-turbo.bin" -f "$out/audio.wav" \
  -l "${LANGUAGE:-en}" --vad --vad-model "$models/ggml-silero-v5.1.2.bin" \
  --prompt "$prompt" -otxt -osrt -of "$out/transcript"

# Frame files are named by their time in the video (h-mm-ss), at full size so
# that rulers, calipers and on-screen text stay readable.
echo "== frames every ${every}s"
duration=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$video")
rm -f "$out"/frames/*.jpg "$out"/sheets/*.jpg
for ((t = 0; t < ${duration%.*}; t += every)); do
  stamp=$(printf '%d-%02d-%02d' $((t / 3600)) $((t % 3600 / 60)) $((t % 60)))
  ffmpeg -v error -nostdin -ss "$t" -i "$video" -frames:v 1 -q:v 3 "$out/frames/$stamp.jpg"
done

# Contact sheets, 4 x 4 in time order, for skimming: sheet N starts at
# (N - 1) * 16 * EVERY seconds.
echo "== contact sheets"
ffmpeg -v error -y -pattern_type glob -i "$out/frames/*.jpg" \
  -vf 'scale=480:-2,tile=4x4:padding=4' -fps_mode passthrough -q:v 4 "$out/sheets/%03d.jpg"

echo "done: $out"
