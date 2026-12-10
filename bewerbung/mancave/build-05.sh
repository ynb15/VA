#!/bin/bash
set -e
cd "$(dirname "$0")"
B=$(base64 -w0 trustpilot-badge.png)
cat > 05-testimonials.html <<HTML
<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
  @page { size: A4; margin: 0; }
  * { margin:0; padding:0; box-sizing:border-box; }
  html,body { width:210mm; height:297mm; }
  body { font-family:'Figtree',Arial,sans-serif; background:#000; color:#fff;
         padding:15mm 18mm 13mm 18mm; display:flex; flex-direction:column; }

  h1 { font-size:24pt; font-weight:900; letter-spacing:-.025em; color:#00904D;
       line-height:1.05; }
  .src { margin-top:4mm; display:flex; align-items:center; gap:6mm;
         padding-bottom:6mm; border-bottom:2.5px solid #00904D; }
  .src img { height:14mm; width:auto; flex:none; border-radius:1mm; }
  .src a { font-size:8.4pt; font-weight:700; color:#8a8a8a; text-decoration:none;
           letter-spacing:.02em; line-height:1.45; }

  .r { padding:6mm 0; border-bottom:1px solid #1d1d1d; }
  .r:last-of-type { border-bottom:none; }
  .meta { display:flex; justify-content:space-between; align-items:baseline;
          font-size:8pt; color:#7a7a7a; font-weight:600; margin-bottom:2.5mm; }
  .meta b { color:#fff; font-weight:800; font-size:9.4pt; }
  .meta b span { color:#7a7a7a; font-weight:600; font-size:8pt; }

  .stars { display:flex; gap:1px; margin-bottom:2.5mm; }
  .stars i { width:3.2mm; height:3.2mm; background:#00B67A; display:block;
             position:relative; }
  .stars i:after { content:""; position:absolute; inset:0.5mm; background:#fff;
    -webkit-mask:var(--s) center/contain no-repeat; mask:var(--s) center/contain no-repeat; }

  h3 { font-size:11pt; font-weight:800; margin-bottom:2mm; }
  p { font-size:9.3pt; line-height:1.5; color:#dcdcdc; }
  p + p { margin-top:2mm; }

  .two { display:grid; grid-template-columns:1fr 1fr; gap:0 10mm; }
  .two .r { border-bottom:none; }

  .foot { margin-top:auto; padding-top:6mm; border-top:1px solid #1d1d1d;
          font-size:8pt; font-weight:700; letter-spacing:.08em;
          text-transform:uppercase; color:#4a4a4a;
          display:flex; justify-content:space-between; }
</style></head><body>

  <h1>What other people say</h1>
  <div class="src">
    <img src="data:image/png;base64,$B" alt="Trustpilot">
    <a href="https://de.trustpilot.com/review/yannickbernard.com?languages=all">All reviews, unedited and verifiable:<br>trustpilot.com/review/yannickbernard.com</a>
  </div>

  <div class="two">
    <div class="r">
      <div class="meta"><b>Chris Abbott <span>&middot; KR &middot; 1 review</span></b><span>15 Oct 2025</span></div>
      <div class="stars"><i></i><i></i><i></i><i></i><i></i></div>
      <h3>A transformative and powerful experience</h3>
      <p>&ldquo;I met Yannick during a men&rsquo;s retreat in Bali, where he led a &lsquo;Men&rsquo;s
         Circle&rsquo; discussion around a fire pit. He guided the session with real mastery &mdash;
         creating a safe, open and supportive space for everyone to share personal challenges without
         judgment. Yannick&rsquo;s ability to foster trust, connection and honest conversation among men
         was truly inspiring.&rdquo;</p>
    </div>
    <div class="r">
      <div class="meta"><b>Simon <span>&middot; ZA &middot; 4 reviews</span></b><span>4 Mar 2025</span></div>
      <div class="stars"><i></i><i></i><i></i><i></i><i></i></div>
      <h3>Yannick&rsquo;s work is excellent</h3>
      <p>&ldquo;He created content for 3 different audiences in Dubai, the US and South Africa. I really
         appreciated that he understood the strategy, and worked as a thought partner, pushing back on
         things that I had said &mdash; it really helped us to get a better end-result.&rdquo;</p>
    </div>
  </div>

  <div class="r">
    <div class="meta"><b>Kara <span>&middot; ZA &middot; 2 reviews</span></b><span>2 July 2025</span></div>
    <div class="stars"><i></i><i></i><i></i><i></i><i></i></div>
    <h3>An Empathetic Guide</h3>
    <p>&ldquo;I did not encounter Yannick as a copywriter, but as a fellow traveller on this journey of
       life. A simple &lsquo;hello&rsquo; to a stranger passing through a garden became the first word in a
       dialogue that would span weeks and ultimately upend long-held views. I asked him why he did not
       become a psychologist, and to that end I am writing this review to whoever might consider
       approaching him for guidance. I have never known anyone with such a gift for connecting with
       people; Yannick seems to hear what remains unsaid, and patiently waits for the truth, should you
       be courageous enough to share it. Here you may set down your burdens and secret sorrows, be seen
       and heard and acknowledged with quiet understanding. I am grateful for the compassion of his
       silence and presence, but equally grateful for the wisdom of his words.</p>
    <p>Irrespective of the context in which you encounter Yannick, you may be certain of walking away
       with a lighter heart, and gratitude for the meaningful work you have done together.&rdquo;</p>
  </div>

  <div class="two">
    <div class="r">
      <div class="meta"><b>Wouter van de Velde <span>&middot; PT</span></b><span>24 Feb 2025</span></div>
      <div class="stars"><i></i><i></i><i></i><i></i><i></i></div>
      <h3>Great collaboration</h3>
      <p>&ldquo;His writing flows so naturally that you forget you&rsquo;re reading marketing copy. Our
         newsletter numbers have shot up since he came on board, and we keep getting comments about how
         engaging our content is.&rdquo;</p>
    </div>
    <div class="r">
      <div class="meta"><b>Patrick Farsch <span>&middot; ES &middot; 2 reviews</span></b><span>3 Dec 2025</span></div>
      <div class="stars"><i></i><i></i><i></i><i></i><i></i></div>
      <h3>Just&hellip;wow</h3>
      <p>&ldquo;He doesn&rsquo;t just write pretty words &mdash; he thinks in full marketing systems:
         audience, positioning, psychology, customer journey&hellip; everything is connected and everything
         has a purpose. That&rsquo;s how modern copy should be done.&rdquo;</p>
    </div>
  </div>

  <div class="foot">
    <span>Yannick N. Bernard</span>
    <span>Digital Content &amp; Communications Creator</span>
  </div>

<script>
document.documentElement.style.setProperty('--s',
  "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path d='M12 1.6l3.1 6.9 7.5.8-5.6 5 1.6 7.4-6.6-3.8-6.6 3.8 1.6-7.4-5.6-5 7.5-.8z'/></svg>\")");
</script>
</body></html>
HTML
echo geschrieben
