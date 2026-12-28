import sys;sys.path.insert(0,'/home/claude');from tone import info;from narr import SEC
V='../voice-test/';print('B all',info(V+'B.mp3',132));print('B 1  ',info(V+'B.mp3',65,0,24.1));print('B 2  ',info(V+'B.mp3',67,24.1));print('C all',info(V+'C.mp3',148))
for f in sys.argv[1:] or [f'v{k}.mp3' for k in SEC]:print(f,info(f,len(SEC[int(f[1])].split())))
