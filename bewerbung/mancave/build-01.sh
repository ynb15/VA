#!/bin/bash
set -e
cd "$(dirname "$0")"
TMC=$(base64 -w0 tmc-mark.png)
YNB=$(base64 -w0 ynb-mark.png)
cat > 01-deckblatt.html <<HTML
<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @page { size: A4; margin: 0; }
  * { margin:0; padding:0; box-sizing:border-box; }
  html,body { width:210mm; height:297mm; }
  body {
    font-family:'Figtree',Arial,sans-serif;
    background:#00904D; color:#000;
    display:flex; flex-direction:column; justify-content:space-between;
    padding:16mm 16mm 15mm 16mm;
  }
  .top { display:flex; justify-content:space-between; align-items:flex-start; }
  .top img.tmc { height:27mm; width:auto; }
  .top img.ynb { height:11mm; width:auto; margin-top:6mm; }

  h1 { font-size:40pt; font-weight:900; line-height:1.18; letter-spacing:-.025em;
       max-width:170mm; }
  h1 .w { color:#fff; }
  .rule { height:2.5px; background:#000; margin:12mm 0 8mm 0; }
  .meta { display:flex; gap:16mm; }
  .meta div span { display:block; font-size:8pt; font-weight:800;
                   letter-spacing:.16em; text-transform:uppercase;
                   color:#00361e; margin-bottom:2mm; }
  .meta div b { font-weight:600; font-size:10.5pt; line-height:1.4; }
  .foot { font-size:9.5pt; font-weight:700; letter-spacing:.06em; color:#00361e; }
</style></head><body>

  <div class="top">
    <img class="tmc" src="data:image/png;base64,$TMC" alt="The Man Cave">
    <img class="ynb" src="data:image/png;base64,$YNB" alt="YNB">
  </div>

  <div>
    <h1>&ldquo;Boys don&rsquo;t need perfect role&nbsp;models.<br><span class="w">They need present ones.&rdquo;</span></h1>
    <div class="rule"></div>
    <div class="meta">
      <div><span>Role</span><b>Digital Content &amp;<br>Communications Creator</b></div>
      <div><span>From</span><b>Yannick N. Bernard<br>Marketer, Podcaster, Writer</b></div>
      <div><span>For</span><b>Angela Gaylard<br>Chief Operating Officer</b></div>
    </div>
  </div>

  <div class="foot">Cover Letter &nbsp;&middot;&nbsp; Content &nbsp;&middot;&nbsp; CV</div>
</body></html>
HTML
echo "geschrieben $(( $(stat -c%s 01-deckblatt.html) / 1024 )) KB"
