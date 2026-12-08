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
         font-size:9.1pt; line-height:1.46; }

  .meta { display:flex; justify-content:space-between; font-size:7.6pt;
          font-weight:600; letter-spacing:.06em; color:#6f6f6f; }

  .por { width:25mm; height:25mm; border-radius:50%; overflow:hidden;
         margin:5mm auto 0 auto; box-shadow:0 0 0 2.5px #00904D; position:relative; }
  .por img { position:absolute; width:134%; height:134%; left:-17%; top:-14%;
             object-fit:cover; }

  h1 { text-align:center; font-size:14pt; font-weight:900; letter-spacing:.07em;
       text-transform:uppercase; margin:4.5mm 0 5mm 0; color:#fff; }

  p { margin-bottom:2.6mm; }
  .sal { font-weight:800; color:#fff; font-size:10pt; margin-bottom:3mm; }
  b, strong { color:#fff; font-weight:800; }

  .pull { border-left:2.5px solid #00904D; padding:2mm 0 2mm 4mm;
          margin:4mm 0 4.5mm 0; font-size:11.5pt; font-weight:800;
          line-height:1.3; color:#fff; letter-spacing:-.01em; }

  ul { list-style:none; margin:1mm 0 3.5mm 0; }
  ul li { position:relative; padding-left:5mm; margin-bottom:1.9mm; }
  ul li:before { content:""; position:absolute; left:0; top:1.55mm;
                 width:1.8mm; height:1.8mm; background:#00904D; border-radius:50%; }

  .kicker { font-size:7.6pt; font-weight:800; letter-spacing:.16em;
            text-transform:uppercase; color:#00904D; margin:3.5mm 0 2mm 0; }

  .close { border-top:1px solid #242424; margin-top:4mm; padding-top:4mm;
           font-size:11pt; font-weight:900; color:#00904D; letter-spacing:-.01em;
           line-height:1.3; }

  .sign { margin-top:auto; padding-top:4mm; display:flex; align-items:flex-end;
          justify-content:space-between; }
  .sign img { height:13mm; width:auto; }
  .sign span { font-size:7.6pt; font-weight:600; letter-spacing:.08em; color:#4f4f4f; }
</style></head><body>

  <div class="meta"><span>ynb@yannick-noah.com</span><span>Cape Town, South Africa</span></div>

  <div class="por"><img src="data:image/png;base64,$P" alt=""></div>
  <h1>A Personal Letter From YNB</h1>

  <p class="sal">Cheers Angela,</p>

  <p>Back in August I sent Ben an application for a role that didn&rsquo;t exist yet. Four months later
     you&rsquo;re advertising a <b>high-initiative generalist</b> who can carry content, campaigns and
     communications for an organisation that works with teenage boys. That&rsquo;s not a role I&rsquo;m
     stretching to fit. That&rsquo;s the one I described.</p>

  <div class="pull">&ldquo;Boys don&rsquo;t need perfect role models.<br>They need present ones.&rdquo;</div>

  <p>I grew up without a father. Violent household. Kicked out of schools. No role models. No language
     for what I was feeling. The only place I ever belonged was on a football pitch &ndash; 15 years of
     it, all the way to a scholarship in the US. <b>The Man Cave is giving teenage boys the place I wish
     I&rsquo;d had.</b></p>

  <p>I met Matt in Bali in October 2025. He told me what you&rsquo;d built in Melbourne and it hasn&rsquo;t
     left my head since. I know the wound your boys carry, because I carried it too &ndash; and I know how
     to tell that story on camera, on stage, and in a room full of teenagers who think nobody gets it.</p>

  <div class="kicker">What I bring to the role</div>
  <ul>
    <li>7+ years building mission-driven brands into industry leaders &ndash; among them Germany&rsquo;s
        #1 psychedelic therapy company.</li>
    <li>My own copywriting agency, clients across three continents, 50+ five-star Trustpilot reviews.</li>
    <li>A podcast I run end to end &ndash; every title, thumbnail, hook and cut. 150,000+ views in the
        first year, every guest booked cold as a no-name: NFL stars, UFC fighters, Hollywood actors,
        White House politicians.</li>
    <li>Launches, storytelling, CRO, paid acquisition, content systems &ndash; you name it, I&rsquo;ve
        done it. Turning an audience into a community is the craft I&rsquo;ve spent seven years on.</li>
    <li>5+ years in men&rsquo;s work as a facilitator, mentor and consultant &ndash; ManKindProject,
        Art of Mondays, AdventureYogi, Founder Sports Club &ndash; and our own men&rsquo;s circle here
        in Cape Town, Brothers Rising.</li>
  </ul>

  <p>That&rsquo;s the professional side. The personal one: ten days of Vipassana in Thailand, two months
     in an Indian ashram, extended time with the indigenous Khoi and San here in South Africa, and
     initiations with Sacred Sons and ManKindProject. The work that actually matters happens in real
     life, in relationships with other humans. Not on the screen.</p>

  <p>The Man Cave has been calling me to Australia for over a year now. And I&rsquo;m ready to pick up.</p>

  <div class="close">I&rsquo;m not looking for a job. I&rsquo;m looking for a mission.<br>
     Tell me how I can prove that I&rsquo;m the one you&rsquo;re looking for.</div>

  <div class="sign">
    <img src="data:image/png;base64,$S" alt="Yannick">
    <span>Yannick Noah Bernard &nbsp;&middot;&nbsp; YNB Ventures LLC &nbsp;&middot;&nbsp; yannickbernard.com</span>
  </div>

</body></html>
HTML
echo "geschrieben"
