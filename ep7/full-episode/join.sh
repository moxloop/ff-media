# mA/mB: near-lossless renders (render3.py 4770 7800, 7800 10968). The new part is encoded once, with the same H.264 header as the approved opening,
# whose video stream is then copied in front of it, not re-encoded.
set -e
O=/mnt/user-data/outputs/e07_full/E07_full_episode.mp4
printf "file mA.mp4\nfile mB.mp4\n" > lm.txt
ffmpeg -v error -y -f concat -safe 0 -i lm.txt -map 0:v -c:v libx264 -preset veryfast -crf 22.5 -x264-params "subme=7:me=umh:trellis=1:b-adapt=2:rc-lookahead=40:psy-rd=1.0,0.0:chroma-qp-offset=2:threads=3" -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -video_track_timescale 15360 new.mp4
ffmpeg -v error -y -i E07_first_3_minutes.mp4 -map 0:v -c copy old.mp4
printf "file old.mp4\nduration 159.0\nfile new.mp4\nduration 206.6\n" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -f f32le -ar 48000 -ac 2 -i final.f32 -map 0:v -map 1:a -c:v copy -video_track_timescale 15360 -c:a aac -b:a 192k -movflags +faststart $O
