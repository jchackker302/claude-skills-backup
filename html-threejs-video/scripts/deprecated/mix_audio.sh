#!/bin/bash
# Usage: mix_audio.sh <video_silent.mp4> <typing.wav> <out.mp4> [send2_ms=10800] [typing_ms=4300]
# Layers: music (first 30 s, -13 dB, fade in 1.2 s / out 3 s) + Mixkit chat sounds + synced typing. No narration (Jayson adds his own).
A="$(cd "$(dirname "$0")/../assets/audio" && pwd)"; V="$1"; T="$2"; O="$3"; SEND2="${4:-10800}"; TY="${5:-4300}"
ffmpeg -v error -y -i "$V" -i "$A/music_its-a-good-day_sarah-the-illstrumentalist.mp3" -i "$A/mixkit-2354-message-pop-alert.mp3" -i "$A/mixkit-2356-dry-pop-up-notification-alert.mp3" -i "$A/mixkit-2358-long-pop.mp3" -i "$T" -f lavfi -t 30 -i "anullsrc=r=44100:cl=stereo" -filter_complex "
[1]atrim=0:30,afade=t=in:d=1.2,afade=t=out:st=27:d=3,volume=0.22,aformat=sample_rates=44100:channel_layouts=stereo[mus];
[2]asplit=4[i1][i2][i3][i4];[3]asplit=3[s1][s2][s3];
[i1]adelay=300|300[a1];[i2]adelay=13000|13000[a2];[i3]adelay=21000|21000[a3];[i4]adelay=25200|25200[a4];
[s1]adelay=3000|3000[b1];[s2]adelay=${SEND2}|${SEND2}[b2];[s3]adelay=24000|24000[b3];
[4]adelay=13600|13600,volume=0.9[c1];
[5]adelay=${TY}|${TY},volume=1.2,aformat=sample_rates=44100:channel_layouts=stereo[t1];
[6][mus][a1][a2][a3][a4][b1][b2][b3][c1][t1]amix=inputs=11:normalize=0:duration=first,alimiter=limit=0.95,aformat=sample_rates=44100:channel_layouts=stereo[aud]" -map 0:v -map "[aud]" -c:v copy -c:a aac -b:a 192k -shortest "$O"
