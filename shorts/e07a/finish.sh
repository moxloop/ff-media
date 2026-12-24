# joins the picture and the sound: about -16 LUFS, peaks under -1.5 dBTP
set -e
python3 audio.py
L="aresample=192000,alimiter=limit=0.70:attack=2:release=60:level=0,aresample=48000"
I=$(ffmpeg -hide_banner -f f32le -ar 48000 -ac 1 -i mix.f32 -af "$L,ebur128" -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}')
G=$(python3 -c "print(min(1.2,round(-16-($I),2)))"); echo "measured $I, gain $G"
printf "file p1.mp4\nfile p2.mp4\nfile p3.mp4\n" > list.txt
ffmpeg -v error -y -f concat -i list.txt -f f32le -ar 48000 -ac 1 -i mix.f32 -af "volume=${G}dB,$L" -c:v copy -c:a aac -b:a 192k -ac 2 -ar 48000 -movflags +faststart -shortest E07_Short_A.mp4
