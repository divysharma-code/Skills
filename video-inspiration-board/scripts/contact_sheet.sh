#!/usr/bin/env bash
# Build contact sheets + facts for every video in a folder. Needs ffmpeg and ffprobe only.
# Usage: contact_sheet.sh <inspirations-dir> [cells=16] [scene-threshold=0.3]
set -euo pipefail

DIR="${1:?usage: contact_sheet.sh <inspirations-dir> [cells] [scene-threshold]}"
CELLS="${2:-16}"
THRESH="${3:-0.3}"

for bin in ffmpeg ffprobe; do
  command -v "$bin" >/dev/null || { echo "missing: $bin (brew install ffmpeg)"; exit 1; }
done

OUT="$DIR/_sheets"
mkdir -p "$OUT"
COLS=4
ROWS=$(( (CELLS + COLS - 1) / COLS ))

shopt -s nullglob nocaseglob
found=0
for f in "$DIR"/*.mp4 "$DIR"/*.mov "$DIR"/*.m4v "$DIR"/*.webm "$DIR"/*.mkv; do
  found=1
  name="$(basename "${f%.*}")"
  dur="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")"
  # Streamed WebM files can report N/A; decode once to measure instead.
  if ! [[ "$dur" =~ ^[0-9.]+$ ]]; then
    dur="$(ffmpeg -v info -i "$f" -map 0:v:0 -f null - 2>&1 | grep -o 'time=[0-9:.]*' | tail -1 | cut -d= -f2 \
      | awk -F: '{print $1*3600 + $2*60 + $3}')"
  fi
  [[ "$dur" =~ ^[0-9.]+$ ]] && awk -v d="$dur" 'BEGIN{exit !(d>0)}' || { echo "skip $name: cannot read duration"; continue; }
  res="$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$f")"
  audio="no"
  [ -n "$(ffprobe -v error -select_streams a -show_entries stream=codec_type -of csv=p=0 "$f")" ] && audio="yes"

  # Even sample: CELLS frames spread across the whole video, read left to right, top to bottom.
  ffmpeg -v error -y -i "$f" \
    -vf "fps=${CELLS}/${dur},scale=320:-2,tile=${COLS}x${ROWS}:padding=4:margin=4:color=black" \
    -frames:v 1 "$OUT/$name.sheet.png"

  # Cut detection: one frame per scene change, plus the timestamps.
  times="$(ffmpeg -v info -i "$f" -an -vf "select='gt(scene,${THRESH})',showinfo" -f null - 2>&1 \
    | grep -o 'pts_time:[0-9.]*' | cut -d: -f2 | tr '\n' ' ' || true)"
  cuts=$(echo "$times" | wc -w | tr -d ' ')
  if [ "$cuts" -gt 0 ]; then
    ffmpeg -v error -y -i "$f" -an \
      -vf "select='gt(scene,${THRESH})',scale=320:-2,tile=5x4:padding=4:margin=4:color=black" \
      -frames:v 1 "$OUT/$name.cuts.png"
  fi
  avg="$(awk -v d="$dur" -v c="$cuts" 'BEGIN{printf "%.1f", d/(c+1)}')"

  {
    echo "file: $(basename "$f")"
    echo "duration_s: $dur"
    echo "width,height,fps: $res"
    echo "has_audio: $audio   (audio itself is NOT analysed)"
    echo "cuts_detected: $cuts at scene-threshold $THRESH"
    echo "avg_shot_length_s: $avg"
    echo "cut_times_s: ${times:-none}"
    [ "$cuts" -gt 19 ] && echo "note: more than 19 cuts, cuts.png shows only the first 20 frames"
    echo "sheet: ${CELLS} frames, evenly spaced, cell 1 = start, last cell = end"
  } > "$OUT/$name.facts.txt"
  echo "ok  $name  ${dur}s  cuts=$cuts  avg_shot=${avg}s"
done

[ "$found" -eq 1 ] || { echo "no videos found in $DIR"; exit 2; }
