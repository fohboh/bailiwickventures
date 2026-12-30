"""Native, accessible video cards for the founder film and operating-model film."""
from html import escape

def film(kind):
    founder = kind == 'founder'
    title = 'Built to Make a Difference' if founder else 'The Bailiwick Model'
    section = 'founder-film' if founder else 'intro-video'
    eyebrow = 'A message from our founder' if founder else 'Introduction'
    description = (
        'Michael L. Atkinson reflects on a lifetime of operating, investing and building, and the work still ahead.'
        if founder else
        'See how Advisory, Venture Studio and Vibe work together across the five turns of the Bailiwick operating model.'
    )
    duration = '1:11' if founder else '8:30'
    caption = 'English (draft)' if founder else 'English'
    asset = f'assets/bailiwick-{kind}-film'
    id_ = f'bv-{kind}-video'
    return f'''
<section class="tight bord {'on-warm' if founder else ''}" id="{section}" aria-labelledby="{section}-h">
  <div class="shell">
    <p class="eyebrow">{eyebrow}</p>
    <h2 id="{section}-h" style="margin-bottom:clamp(20px,3vw,32px)">{title}</h2>
    <div style="border:1px solid var(--line);border-radius:3px;background:var(--navy-deep);overflow:hidden">
      <video id="{id_}" controls preload="none" playsinline poster="{asset}-poster.jpg" aria-label="{title}" style="display:block;width:100%;height:auto;aspect-ratio:16/9;background:var(--navy-deep)">
        <source src="{asset}.mp4" type="video/mp4">
        <track kind="captions" src="{asset}-en.vtt" srclang="en" label="{caption}">
        <a href="{asset}.mp4">Download the video</a>
      </video>
    </div>
    <div style="position:relative;margin:clamp(14px,2vw,22px) 0 0 auto;max-width:820px;padding:clamp(20px,3vw,36px);border:1px solid var(--line);background:var(--warm);box-shadow:0 10px 34px rgba(12,33,56,.08)">
      <p class="eyebrow" style="display:flex;align-items:center;gap:10px;margin-bottom:12px"><img src="brand/svg/mark-navy.svg" alt="Bailiwick Ventures logo" width="28" height="28" style="display:block;flex:none"> {eyebrow}</p>
      <p class="body" style="margin-bottom:20px">{description}</p>
      <div class="btns" style="margin:0;align-items:center;gap:14px;flex-wrap:wrap">
        <button type="button" class="btn btn-p" id="{id_}-play" aria-controls="{id_}" aria-label="Play {title}" hidden style="display:none;cursor:pointer;max-width:100%;white-space:normal"><span aria-hidden="true">▶</span> <span data-play-label>Play Video · {duration}</span></button>
        <a class="btn btn-s" href="contact.html">Let&rsquo;s start a conversation <span class="arrow" aria-hidden="true">→</span></a>
      </div>
      <p class="small" style="margin:14px 0 0"><a class="tlink" href="{asset}.mp4" download>Download video <span class="arrow" aria-hidden="true">↓</span></a> &nbsp;·&nbsp; English captions available</p>
      <p id="{id_}-status" class="small" role="status" style="margin:8px 0 0" hidden></p>
    </div>
  </div>
</section>
<script>
(function(){{
  var v=document.getElementById('{id_}'), b=document.getElementById('{id_}-play'), s=document.getElementById('{id_}-status');
  if(!v||!b||!s)return;
  var l=b.querySelector('[data-play-label]');
  b.hidden=false;b.style.display="";
  function update(){{var paused=v.paused||v.ended;l.textContent=paused?'Play Video · {duration}':'Pause Video';b.setAttribute('aria-label',(paused?'Play ':'Pause ')+'{title}');b.firstElementChild.textContent=paused?'▶':'Ⅱ';}}
  b.addEventListener('click',function(){{if(!v.paused){{v.pause();return;}}s.hidden=true;v.play().catch(function(){{s.textContent='Unable to play here. Please use the video controls or download the video.';s.hidden=false;}});}});
  v.addEventListener('play',update);v.addEventListener('pause',update);v.addEventListener('ended',update);
}})();
</script>
'''
