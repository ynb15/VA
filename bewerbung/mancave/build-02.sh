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
         padding:12mm 18mm 10mm 18mm; display:flex; flex-direction:column;
         font-size:8.7pt; line-height:1.42; }

  .meta { display:flex; justify-content:space-between; font-size:7.4pt;
          font-weight:600; letter-spacing:.06em; color:#6f6f6f; }

  .por { width:23mm; height:23mm; border-radius:50%; overflow:hidden;
         margin:4mm auto 0 auto; box-shadow:0 0 0 2.5px #00904D; position:relative; }
  .por img { position:absolute; width:109%; height:109%; left:-4.5%; top:-4.5%;
             object-fit:cover; }

  h1 { text-align:center; font-size:13pt; font-weight:900; letter-spacing:.07em;
       text-transform:uppercase; margin:3.5mm 0 4mm 0; color:#fff; }

  p { margin-bottom:2.2mm; }
  .sal { font-weight:800; color:#fff; font-size:9.6pt; margin-bottom:2.4mm; }
  b, strong { color:#fff; font-weight:800; }
  em { font-style:italic; }
  a { color:#00904D; font-weight:700; text-decoration:none; }

  .pull { border-left:2.5px solid #00904D; padding:1.6mm 0 1.6mm 4mm;
          margin:3.2mm 0 3.4mm 0; font-size:11pt; font-weight:800;
          line-height:1.3; color:#fff; letter-spacing:-.01em; }

  ul { list-style:none; margin:1.4mm 0 2.4mm 0; }
  ul li { position:relative; padding-left:4.6mm; margin-bottom:1.1mm; }
  ul li:before { content:""; position:absolute; left:0; top:1.45mm;
                 width:1.6mm; height:1.6mm; background:#00904D; border-radius:50%; }

  .close { border-top:1px solid #242424; margin-top:3mm; padding-top:3.2mm;
           font-size:10.5pt; font-weight:900; color:#00904D; letter-spacing:-.01em;
           line-height:1.3; }

  .sign { margin-top:auto; padding-top:3mm; display:flex; align-items:flex-end;
          justify-content:space-between; }
  .sign .l { display:flex; align-items:center; gap:4mm; }
  .sign .l i { font-style:normal; font-size:9pt; font-weight:700; color:#fff; }
  .sign img { height:11mm; width:auto; }
  .sign span { font-size:7.4pt; font-weight:600; letter-spacing:.08em; color:#4f4f4f; }
</style></head><body>

  <div class="meta"><span>ynb@yannick-noah.com</span><span>Cape Town, South Africa</span></div>

  <div class="por"><img src="data:image/png;base64,$P" alt=""></div>
  <h1>A Personal Letter From YNB</h1>

  <p class="sal">Cheers Angela,</p>

  <p>The short version: 7+ years building mission-driven brands, my own copywriting agency with
     clients on 3 continents and 50+ 5-star reviews, and a podcast I run end to end: every title,
     thumbnail, hook and cut, 150,000+ views in the 1st year, some of the most inspiring minds of
     the planet &ndash; all booked cold as a no-name.</p>

  <p>The ad has closed, I know. I&rsquo;d have come back to you long before it did, if a motorcycle
     hadn&rsquo;t come off a mountain road in Colorado at 90km/h with me on the back&hellip;</p>

  <p>4 months ago, I didn&rsquo;t know what a role could specifically look like. Now you want a
     <b><em>high-initiative generalist &ndash; that&rsquo;s exactly what I bring</em></b>:</p>

  <div class="pull">&ldquo;Boys don&rsquo;t need perfect role models.<br>They need present ones.&rdquo;</div>

  <p>Back in October 2025, I met Matt in Bali. We connected right away, he told me about The Man Cave
     &ndash; and it hasn&rsquo;t left my head since. Here&rsquo;s why:</p>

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
    <li>my mentor, former IronMan athlete and \$100M EdTech-founder Rob Paddock</li>
    <li>ex-NFL star Eben Britton</li>
    <li>Hollywood actor turned men&rsquo;s therapist David Sutcliffe</li>
    <li>ex-UFC fighter Kyle Kingsbury</li>
    <li>my 77 y/o therapist, apartheid activist and techno icon Rob Bennett</li>
  </ul>
  <p>&hellip;where I talk openly about the experiences that shaped us &ndash; the breakdowns, the
     breakthroughs and the kind of raw inner work most people in this industry only theorize about.</p>

  <p>I know the wound your boys carry. Because I carried it too. And I know how to tell that story
     &ndash; on camera, on stage, in a room full of teenagers who think nobody gets it.</p>

  <div class="close">The Man Cave&rsquo;s been calling me to Australia for over a year now.<br>
     And I&rsquo;m ready to pick up.</div>

  <div class="sign">
    <div class="l"><i>Dreaming Big,</i><img src="data:image/png;base64,$S" alt="Yannick"></div>
    <span>Yannick Noah Bernard &nbsp;&middot;&nbsp; YNB Ventures LLC &nbsp;&middot;&nbsp; yannickbernard.com</span>
  </div>

</body></html>
HTML
echo geschrieben
