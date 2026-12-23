'use strict';
const $ = id => document.getElementById(id);
const pct = n => (n*100).toFixed(1)+'%';
const meter = fraction => '<div class="meter"><i style="width:'+pct(Math.max(0,Math.min(1,fraction)))+'"></i></div>';
const pills = items => '<div class="chips">'+items.map(x=>'<span class="pill">'+x+'</span>').join('')+'</div>';
function presets(items, field, run) {
  items.forEach(([name,value]) => {
    const button = document.createElement('button');
    button.textContent = name;
    button.onclick = () => { $(field).value = value; run(); };
    $('presets').append(button);
  });
}
// Smoothed TF-IDF on word unigrams and adjacent pairs.
function terms(text, stop=null, single=false) {
  const words = (text.toLowerCase().match(/[\p{L}\p{N}_]+/gu)||[])
    .filter(w => (single || w.length>1) && !stop?.has(w));
  return words.concat(words.slice(1).map((w,i)=>words[i]+' '+w));
}
function vector(tokens,idf) {
  const out=new Map();
  for(const word of tokens) if(idf.has(word)) out.set(word,(out.get(word)||0)+idf.get(word));
  const norm = Math.sqrt([...out.values()].reduce((s,x)=>s+x*x,0))||1;
  out.forEach((v,k)=>out.set(k,v/norm));
  return out;
}
function fit(docs, tokenize) {
  const df = new Map();
  for(const doc of docs) for(const w of new Set(tokenize(doc))) df.set(w,(df.get(w)||0)+1);
  df.forEach((n,w)=>df.set(w,1+Math.log((1+docs.length)/(1+n))));
  return text=>vector(tokenize(text),df);
}
function dot(a,b) {
  let total=0;
  a.forEach((v,w)=>total+=v*(b.get(w)||0));
  return total;
}

function hasSkill(text,skill) {
  const escaped=skill.replace(/[.*+?^$()|[\]\\]/g,'\\$&');
  return new RegExp('(?<![\\p{L}\\p{N}_])'+escaped+'(?![\\p{L}\\p{N}_])','iu').test(text);
}
function rank() {
  const resume=$('resume').value.trim();
  if(!resume) { $('result').textContent='Type a few skills to compare roles.'; return; }
  const embed=fit([resume,...data.jobs.map(job=>job.description)],t=>terms(t,null,true));
  const profile=embed(resume);
  $('result').innerHTML=data.jobs.map(job=>({...job,score:dot(profile,embed(job.description))}))
    .sort((a,b)=>b.score-a.score).map(job=>{
      const found=job.skills.filter(s=>hasSkill(resume,s));
      const missing=job.skills.filter(s=>!found.includes(s));
      return '<article><div class="row"><h3>'+job.title+'</h3><b>'+pct(job.score)+'</b></div>'+meter(job.score)+
        '<p>'+job.description+'</p>'+pills(found.map(x=>'✓ '+x))+
        '<p>'+(missing.length?'Missing from text · '+missing.join(', '):'All listed skills mentioned')+'</p></article>';
    }).join('');
}
$('resume').value=data.resume;
presets([['Data',data.resume],['Frontend','I build React interfaces using JavaScript and CSS.'],['Systems','I develop systems software with C++ and Linux.']],'resume',rank);
$('resume').oninput=rank;
rank();
