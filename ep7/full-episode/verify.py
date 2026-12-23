import subprocess as S,sys
O=sys.argv[1];r=lambda c:S.run(c,shell=True,capture_output=True,text=True)
print(r(f'ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,avg_frame_rate,duration,nb_frames,bit_rate -show_entries format=duration,size -of compact {O}').stdout)
p=sorted(float(x.strip().strip(',')) for x in r(f'ffprobe -v error -select_streams v -show_entries packet=pts_time -of csv=p=0 {O}').stdout.split() if x.strip(','));d=[b-a for a,b in zip(p,p[1:])];print(len(p),'frames, first',p[0],'last',p[-1],'frame gap min/max',round(min(d),5),round(max(d),5))
m=[r(f'ffmpeg -v error -i {f} -map 0:v -frames:v 4770 -fps_mode passthrough -f md5 -').stdout.strip() for f in('E07_first_3_minutes.mp4',O)];print('opening picture identical, frame for frame:',m[0]==m[1])
e=r(f'ffmpeg -v error -i {O} -f null -').stderr;print('decode errors:',e or 'none')
print(r(f'ffmpeg -hide_banner -i {O} -af ebur128=peak=true -f null - 2>&1 | tail -13').stdout)
