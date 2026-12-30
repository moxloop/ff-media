# QA round 1: only frames 2487-2986, 3737-4736, 4987-6117 and 8868-9367 are new; the rest is copied from the first cut (commit 3b6838f)
printf "file %s\n" o0.mp4 x1.mp4 o2.mp4 x2.mp4 o4.mp4 x3.mp4 o6.mp4 x4.mp4 o8.mp4 > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -f f32le -ar 48000 -ac 2 -i final.f32 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart E09_full_episode.mp4
