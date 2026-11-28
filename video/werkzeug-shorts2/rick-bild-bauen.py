import json, subprocess, imageio_ffmpeg, os
FF = imageio_ffmpeg.get_ffmpeg_exe()
# (von, bis, Einstellung, Beschnitt-Seite, x, y)  — x,y aus der YuNet-Messung,
# auf den Rahmen geklemmt. Ziel: Gesicht ~197 px im 980er Kasten, in jeder
# Einstellung gleich gross.
TEILE = [
 (5373.90, 5383.60, "A Rick",  1080,  540, 0),
 (5392.38, 5405.07, "B Totale", 560, 1360, 0),
 (5405.07, 5413.10, "C Rick",  1080,  539, 0),
 (5425.96, 5435.70, "E YNB",   1080,  546, 0),
 (5437.44, 5446.90, "E YNB",   1080,  546, 0),
 (5449.28, 5460.10, "E YNB",   1080,  546, 0),
 (5460.10, 5463.30, "F Rick",  1080,  533, 0),
]
roh = sum(b-a for a,b,*_ in TEILE)
print(f"{len(TEILE)} Teile, Rohzeit {roh:.2f} s -> bei Tempo 1,2: {roh/1.2:.2f} s")
namen=[]
for i,(a,b,wer,s,x,y) in enumerate(TEILE):
    f = f"t{i:02d}.mp4"
    vf = (f"crop={s}:{s}:{x}:{y},scale=1080:1080:flags=lanczos,"
          f"pad=1080:1920:0:0:black")
    subprocess.run([FF,"-v","error","-ss",f"{a:.3f}","-i","s1.mp4",
        "-t",f"{b-a:.3f}","-vf",vf,"-r","30",
        "-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p",
        "-c:a","aac","-b:a","256k","-ar","48000","-ac","2","-y",f],check=True)
    namen.append(f)
    print(f"  {f}  {b-a:5.2f}s  {wer:9s} Beschnitt {s}px bei x={x}")
open("liste.txt","w").write("".join(f"file '{n}'\n" for n in namen))
subprocess.run([FF,"-v","error","-f","concat","-safe","0","-i","liste.txt",
    "-c","copy","-y","roh.mp4"],check=True)
subprocess.run([FF,"-v","error","-i","roh.mp4",
    "-filter_complex","[0:v]setpts=PTS/1.2[v];[0:a]atempo=1.2[a]",
    "-map","[v]","-map","[a]","-r","30",
    "-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p",
    "-c:a","aac","-b:a","256k","-y","bild.mp4"],check=True)
p = subprocess.run([FF.replace("ffmpeg","ffprobe"),"-v","error","-show_entries",
    "format=duration","-of","csv=p=0","bild.mp4"],capture_output=True,text=True)
print("bild.mp4:", p.stdout.strip() or "(ffprobe fehlt)",
      f"{os.path.getsize('bild.mp4')/1e6:.1f} MB")
