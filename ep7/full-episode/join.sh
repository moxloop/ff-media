# mA/mB: near-lossless renders (render3.py 4770 7800, 7800 10968). The new part is encoded once, with the same H.264 header as the approved opening,
# whose video stream is then copied in front of it, not re-encoded.
set -e
O=/home/claude/e07/E07_full_episode.mp4
# mC: scenes "UK 18-month test" and "letters" rendered again after QA round 1 (render3.py 8328 9390 mC.mp4); it replaces those frames of mB.
ffmpeg -v error -y -i mA.mp4 -i mB.mp4 -i mC.mp4 -filter_complex "[1:v]split[p][q];[p]trim=end_frame=528,setpts=PTS-STARTPTS[a];[q]trim=start_frame=1590,setpts=PTS-STARTPTS[b];[0:v][a][2:v][b]concat=n=4:v=1[v]" -map "[v]" -r 30 -c:v libx264 -preset veryfast -crf 22.5 -x264-params "subme=7:me=umh:trellis=1:b-adapt=2:rc-lookahead=40:psy-rd=1.0,0.0:chroma-qp-offset=2:threads=3" -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -video_track_timescale 15360 new.mp4
ffmpeg -v error -y -i E07_first_3_minutes.mp4 -map 0:v -c copy old.mp4
printf "file old.mp4\nduration 159.0\nfile new.mp4\nduration 206.6\n" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -f f32le -ar 48000 -ac 2 -i final.f32 -map 0:v -map 1:a -c:v copy -video_track_timescale 15360 -c:a aac -b:a 192k -movflags +faststart $O
