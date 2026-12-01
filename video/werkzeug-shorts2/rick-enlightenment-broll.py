import subprocess, os, imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
S = "/tmp/claude-0/-home-user-VA/9e405965-ffbf-5438-bea7-26df9fc27614/scratchpad"
POD = f"{S}/rick2/enlightenment-bild.mp4"     # 1080x1920, Tempo 1,2, 45,20 s
BR  = f"{S}/broll"

# Ausgabezeiten der acht Textstuecke (kumuliert, nach Tempo 1,2)
GRENZEN = [0.0, 9.80, 14.08, 19.18, 21.91, 26.58, 36.12, 40.32, 41.89, 45.22]

# Je Stueck: Quelle und Beschnitt.
#   ("pod",)                      -> Podcast, unveraendert aus POD
#   (datei, start, seite, x, y)   -> Quadrat `seite` bei (x,y), ab `start`
# Die x-Werte sind die gemessenen Gesichtsmitten der jeweiligen Fenster,
# die Seitenlaengen die Bildhoehe der Quelle (bei Into The Wild 900,
# damit die eingebrannten Untertitel ab y=1071 draussen bleiben).
STUECKE = [
 ("pod",),                                            # 1 bodhicitta — Rick
 ("arrival.mp4",   1.00, 1970, 1181, 100),            # 2 Kind im Feld
 ("arrival.mp4",   5.30, 1970, 1361, 100),            # 3a Schiff ueber dem Tal
 # 3b Die Hand an der Scheibe liegt bei x=3686 — mit dem Beschnitt von 3a
 # (1361..3331) war sie ausserhalb, der Kasten zeigte fast nur Weiss.
 ("arrival.mp4",  10.40, 1970, 2701, 100),            # 3b Hand an der Scheibe
 ("arrival.mp4",  14.00, 1970, 1096, 100),            # 4 Louise, der Kreis
 ("intothewild.mov",132.50, 900, 1042, 152),          # 5 YNBs Essay
 ("intothewild.mov", 74.00, 900,  925, 152),          # 6 Momente
 ("pod",),                                            # 7 "Yeah, I think that's true"
 ("alanwatts.mp4", 70.00,  900,  470,   0),           # 8 Alan Watts, durchlaufen
]

namen = []
for i, st in enumerate(STUECKE):
    a, b = GRENZEN[i], GRENZEN[i+1]
    d = b - a
    f = f"s{i:02d}.mp4"
    if st[0] == "pod":
        cmd = [FF,"-v","error","-ss",f"{a:.3f}","-i",POD,"-t",f"{d:.3f}",
               "-an","-c:v","libx264","-preset","medium","-crf","18",
               "-pix_fmt","yuv420p","-r","30","-y",f]
        was = "Podcast"
    else:
        datei, start, seite, x, y = st
        cmd = [FF,"-v","error","-ss",f"{start:.3f}","-i",f"{BR}/{datei}",
               "-t",f"{d:.3f}",
               "-vf",f"crop={seite}:{seite}:{x}:{y},scale=1080:1080:flags=lanczos,"
                     f"pad=1080:1920:0:0:black",
               "-an","-c:v","libx264","-preset","medium","-crf","18",
               "-pix_fmt","yuv420p","-r","30","-y",f]
        was = f"{datei} ab {start:.2f}s, Quadrat {seite} bei x={x},y={y}"
    subprocess.run(cmd, check=True)
    namen.append(f)
    print(f"  {i+1}  {a:6.2f}-{b:6.2f}  {d:5.2f}s  {was}")

open("liste.txt","w").write("".join(f"file '{n}'\n" for n in namen))
subprocess.run([FF,"-v","error","-f","concat","-safe","0","-i","liste.txt",
                "-c","copy","-y","nurbild.mp4"],check=True)
# Ton unveraendert aus dem Podcast-Bild uebernehmen
subprocess.run([FF,"-v","error","-i","nurbild.mp4","-i",POD,
                "-map","0:v","-map","1:a","-c:v","copy","-c:a","copy",
                "-shortest","-y","bild.mp4"],check=True)
print(f"  -> bild.mp4  {os.path.getsize('bild.mp4')/1e6:.1f} MB")
