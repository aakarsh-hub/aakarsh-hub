from prep6b import *
c="clips/"
def cat(out,*parts):
    a=[]; [a.extend(["-i",p]) for p in parts]
    ff(*a,"-filter_complex","".join(f"[{i}:v]setsar=1[v{i}];" for i in range(len(parts)))+"".join(f"[v{i}]" for i in range(len(parts)))+f"concat=n={len(parts)}:v=1[v]","-map","[v]","-c:v","libx264","-crf","17","-preset","veryfast","-pix_fmt","yuv420p",out)
def trim(p,T): ff("-i",p,"-t",str(T),"-c:v","libx264","-crf","16","-preset","veryfast",p[:-4]+"_t.mp4"); os.replace(p[:-4]+"_t.mp4",p)
import shutil
shutil.copy(c+"fl_start_d.mp4",c+"fl_l00.mp4")
seg(c+"fl2_laugh.mp4",c+"fl_l01.mp4",0,2.9,3.99)
seg(c+"fl2_laugh.mp4",c+"fl_l02.mp4",2.9,5.1,1.91,(250,330,500))
seg(c+"fl10_end.mp4","/tmp/a.mp4",0,1.6,2.75,(272,300,496)); trim("/tmp/a.mp4",2.75)
seg(c+"fl9_cut_tight.mp4","/tmp/b.mp4",0,0.6,1.9,(40,300,690)); cat(c+"fl_l03.mp4","/tmp/a.mp4","/tmp/b.mp4")
seg(c+"fl4_winter.mp4",c+"fl_l04.mp4",0,5.1,4.7)
seg(c+"fl5_summer.mp4",c+"fl_l05.mp4",0,1.7,2.73)
seg(c+"fl5_summer.mp4",c+"fl_l06.mp4",1.7,4.6,2.91,(60,250,600))
seg(c+"fl6_hill.mp4",c+"fl_l07.mp4",0,2.6,3.29)
seg(c+"fl6_hill.mp4",c+"fl_l08.mp4",2.6,5.1,2.65,(120,60,640))
seg(c+"fl7_door.mp4",c+"fl_l09.mp4",0.6,5.0,3.36)
seg(c+"fl8_cut_gap.mp4",c+"fl_l10.mp4",0.3,3.3,5.33,(0,170,640))
seg(c+"fl8_cut_gap.mp4",c+"fl_l11.mp4",1.6,4.3,5.21,(230,330,530))
seg(c+"fl8_cut_gap.mp4",c+"fl_l12.mp4",2.9,5.1,2.79)
seg(c+"fl9_cut_tight.mp4",c+"fl_l13.mp4",0.3,4.7,3.88)
seg(c+"fl10_end.mp4","/tmp/a.mp4",0.8,4.4,2.35); trim("/tmp/a.mp4",2.35)
seg(c+"fl8_cut_gap.mp4","/tmp/b.mp4",0,0.9,2.7,(150,230,618),extra=",selectivecolor=reds=0 .42 .30 .38:yellows=0 .42 .30 .38"); cat(c+"fl_l15.mp4","/tmp/a.mp4","/tmp/b.mp4")
for i in range(16):
    if i!=14 and i: ff("-i",c+f"fl_l{i:02d}.mp4","-frames:v","1","-q:v","2",f"img/fl_p{i:02d}.jpg")
shutil.copy("img/fl_p13.jpg","img/fl_p14.jpg")
spin(c+"pm_engine_spin.mp4",4.1,.3,2.6,1,150); spin(c+"pm_engine_spin2.mp4",4.8,2.6,3.2,150,220); spin(c+"pm_engine_spin3.mp4",4.6,3.2,4.2,220,420)
def seg2(src,out,a,b,rev=False): ff("-i",src,"-vf",f"trim={a}:{b},setpts=PTS-STARTPTS"+(",reverse" if rev else ""),"-an","-c:v","libx264","-crf","16","-preset","veryfast",out)
seg2(c+"br_cloud_d.mp4",c+"br_cloud_dragon.mp4",1.3,5.1); seg2(c+"br_cloud_d.mp4",c+"br_cloud_end.mp4",0,3.6,True)
seg2(c+"bt_thermostat_d.mp4",c+"bt_thermo2.mp4",2.2,5.1); seg2(c+"bt_thermostat_d.mp4",c+"bt_thermo3.mp4",1.5,5.1,True)
