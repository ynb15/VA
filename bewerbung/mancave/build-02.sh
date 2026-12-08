#!/bin/bash
set -e
cd "$(dirname "$0")"
P=$(base64 -w0 portrait.png)
S=$(base64 -w0 signature.png)
cat > 02-anschreiben.html <<HTML
<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @page { size: A4; margin: 0; }
  * { margin:0; padding:0; box-sizing:border-box; }
  html,body { width:210mm; height:297mm; }
  body { font-family:'Figtree',Arial,sans-serif; background:#000; color:#ededed;
         padding:13mm 18mm 11mm 18mm; display:flex; flex-direction:column;
         font-size:9.4pt; line-height:1.5; }

  .meta { display:flex; justify-content:space-between; font-size:7.4pt;
          font-weight:600; letter-spacing:.06em; color:#6f6f6f; }

  .por { width:24mm; height:24mm; flex:none; border-radius:50%; overflow:hidden;
         margin:4mm auto 0 auto; box-shadow:0 0 0 2.5px #00904D; position:relative; }
  .por img { position:absolute; width:109%; height:109%; left:-4.5%; top:-4.5%;
             object-fit:cover; }

  .eyebrow { text-align:center; font-size:7.6pt; font-weight:800; letter-spacing:.18em;
             text-transform:uppercase; color:#00904D; margin:4mm 0 2.5mm 0; }
  h1 { text-align:center; font-size:15.4pt; font-weight:900; letter-spacing:-.025em;
       color:#fff; white-space:nowrap; margin-bottom:6mm; }

  p { margin-bottom:3mm; }
  .sal { font-weight:800; color:#fff; font-size:10pt; margin-bottom:3mm; }
  b, strong { color:#fff; font-weight:800; }
  a { color:#00904D; font-weight:700; text-decoration:none; }

  ul { list-style:none; margin:2mm 0 3mm 0; }
  ul li { position:relative; padding-left:5mm; margin-bottom:1.6mm; }
  ul li:before { content:""; position:absolute; left:0; top:1.7mm;
                 width:1.7mm; height:1.7mm; background:#00904D; border-radius:50%; }

  .close { border-top:1px solid #242424; margin-top:4.5mm; padding-top:4.5mm;
           font-size:12pt; font-weight:900; color:#00904D; letter-spacing:-.015em;
           line-height:1.3; }

  .sign { margin-top:auto; padding-top:5mm; display:flex; align-items:center; gap:5mm; }
  .sign i { font-style:normal; font-size:9.5pt; font-weight:700; color:#fff; }
  .sign img { height:12mm; width:auto; }
</style></head><body>

  <div class="meta"><span>ynb@yannick-noah.com</span><span>Cape Town, South Africa</span></div>

  <div class="por"><img src="data:image/png;base64,$P" alt=""></div>

  <div class="eyebrow">A Personal Letter From YNB</div>
  <h1>&ldquo;Boys don&rsquo;t need perfect role models. They need present ones.&rdquo;</h1>

  <p class="sal">Cheers Angela,</p>

  <p>Back in October 2025, I met Matt in Bali. We connected right away, he told me about The Man Cave
     &ndash; and it hasn&rsquo;t left my head since. <b>The Man Cave&rsquo;s been calling me to Australia
     for over a year now. And I&rsquo;m ready to pick up.</b> Here&rsquo;s why:</p>

  <p>I grew up without a father. Violent household. Kicked out of schools. No role models. No language
     for what I was feeling. The only place I ever belonged was on a football pitch &ndash; 15 years of
     it, all the way to a scholarship in the US.</p>

  <p><b>The Man Cave is giving teenage boys the place I wish I&rsquo;d had.</b></p>

  <p>My background: I spent 7 years in the personal development space &ndash; running a marketing agency,
     building brands, scaling businesses. At the same time, I deliberately moved deeper into the retreat
     and community-building space working as a facilitator, mentor and consultant&hellip; &hellip;collaborating
     with globally operating organizations like ManKindProject, AdventureYogi and Art of Mondays.</p>

  <p>And the further I went, the clearer it became: the work that actually matters happens in real life,
     in relationships with other humans. Not on the screen.</p>

  <p>That&rsquo;s the professional side. Here&rsquo;s the personal one: I&rsquo;ve sat 10 days of Vipassana
     in Thailand; I lived for 2 months in an Indian ashram; I spent extended time with the indigenous Khoi
     and San tribes in South Africa. I experienced life-changing initiations with Sacred Sons and
     ManKindProject. And I&rsquo;m actively involved in our own men&rsquo;s circle in Cape Town,
     Brothers Rising.</p>

  <p>Plus, I host <a href="https://youtube.com/playlist?list=PLVod_EadS51L-3NIOqw8dtrxodqy6ro2m">Man&rsquo;s
     Search for Meaning</a> &ndash; a podcast about humans who&rsquo;ve walked through the fire and came out
     different. People like&hellip;</p>
  <ul>
    <li>my mentor, former IronMan athlete and \$100M EdTech-founder
        <a href="https://youtu.be/ud5kr_LoqU4">Rob Paddock</a></li>
    <li>ex-NFL star <a href="https://youtu.be/RG-K0fIA2-w">Eben Britton</a></li>
    <li>Hollywood actor turned men&rsquo;s therapist
        <a href="https://youtu.be/frNOUgxE0IM">David Sutcliffe</a></li>
    <li>ex-UFC fighter <a href="https://youtu.be/JaOju2tb-CI">Kyle Kingsbury</a></li>
    <li>my 77 y/o therapist, apartheid activist and techno icon
        <a href="https://youtu.be/o9lM8i6XUWo">Rob Bennett</a></li>
  </ul>
  <p>&hellip;where I talk openly about the experiences that shaped us &ndash; the breakdowns, the
     breakthroughs and the kind of raw inner work most people in this industry only theorize about.</p>

  <p>I know the wound your boys carry. Because I carried it too. And I know how to tell that story
     &ndash; on camera, on stage, in a room full of teenagers who think nobody gets it.</p>

  <div class="close">I&rsquo;m not looking for a job.<br>I&rsquo;m looking for a mission.</div>

  <div class="sign">
    <i>Dreaming Big,</i><img src="data:image/png;base64,$S" alt="Yannick">
  </div>

</body></html>
HTML
echo geschrieben
