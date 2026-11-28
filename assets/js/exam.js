// SP Exam — practice exam (client-side only, in-browser). No data leaves the device.
// Mobile menu toggle.
document.addEventListener('DOMContentLoaded', function(){
  var btn=document.getElementById('menuBtn'), sb=document.getElementById('sidebar');
  if(btn&&sb){btn.addEventListener('click',function(){sb.classList.toggle('open');});}
});

// 10 original practice questions (general HSC Chemistry, labelled practice/sample).
var QUESTIONS=[
 {q:"পানির রাসায়নিক সংকেত কোনটি?",o:["CO₂","H₂O","NaCl","H₂SO₄"],a:1,ex:"পানি একটি হাইড্রোজেনের দুটি পরমাণু ও একটি অক্সিজেন পরমাণু দিয়ে গঠিত: H₂O।"},
 {q:"কার্বনের পারমাণবিক সংখ্যা কত?",o:["4","6","8","12"],a:1,ex:"কার্বনের পারমাণবিক সংখ্যা 6, অর্থাৎ এর নিউক্লিয়াসে 6টি প্রোটন থাকে।"},
 {q:"নিরপেক্ষ দ্রবণের pH কত (25°C)?",o:["0","5","7","14"],a:2,ex:"25°C তাপমাত্রায় নিরপেক্ষ দ্রবণের pH 7; 7-এর কম অম্লীয়, বেশি ক্ষারীয়।"},
 {q:"সালফিউরিক অ্যাসিডের সংকেত কোনটি?",o:["HCl","HNO₃","H₂SO₄","CH₃COOH"],a:2,ex:"সালফিউরিক অ্যাসিডের সংকেত H₂SO₄।"},
 {q:"পর্যায় সারণির গ্রুপ 17-এর মৌলগুলোকে কী বলা হয়?",o:["ক্ষার ধাতু","হ্যালোজেন","নিষ্ক্রিয় গ্যাস","অন্তঃস্থান্তর মৌল"],a:1,ex:"গ্রুপ 17-এর মৌল (F, Cl, Br, I) হ্যালোজেন নামে পরিচিত।"},
 {q:"অ্যাভোগাড্রো সংখ্যার মান কত?",o:["6.022 × 10²³","3.00 × 10⁸","1.60 × 10⁻¹⁹","9.11 × 10⁻³¹"],a:0,ex:"1 মোল পদার্থে 6.022 × 10²³টি কণা থাকে — এটাই অ্যাভোগাড্রো সংখ্যা।"},
 {q:"সোডিয়াম ক্লোরাইড (NaCl) কোন ধরনের যৌগ?",o:["সমযোজী","আয়নিক","ধাতব","হাইড্রোজেন বন্ধনযুক্ত"],a:1,ex:"Na⁺ ও Cl⁻ আয়নের মধ্যে স্থিরবৈদ্যুতিক আকর্ষণে NaCl আয়নিক যৌগ গঠিত হয়।"},
 {q:"কোন গ্যাসটি চুনের পানিকে ঘোলা করে?",o:["অক্সিজেন","নাইট্রোজেন","কার্বন ডাই-অক্সাইড","হাইড্রোজেন"],a:2,ex:"CO₂ চুনের পানি (Ca(OH)₂) এর সঙ্গে বিক্রিয়া করে অদ্রবণীয় CaCO₃ তৈরি করে, তাই পানি ঘোলা হয়।"},
 {q:"জারণ সংখ্যা বৃদ্ধি পাওয়াকে কী বলে?",o:["বিজারণ","জারণ","প্রশমন","অধঃক্ষেপণ"],a:1,ex:"জারণে কোনো পরমাণুর জারণ সংখ্যা বাড়ে (ইলেকট্রন ত্যাগ করে); বিজারণে কমে।"},
 {q:"মিথেনের সংকেত কোনটি?",o:["CH₄","C₂H₆","CO","C₆H₁₂O₆"],a:0,ex:"মিথেনের সংকেত CH₄ — কার্বনের একটি পরমাণু ও হাইড্রোজেনের চারটি পরমাণু।"}
];
var answers={}, marked={}, current=0, totalTime=10*60, left=totalTime, timerId=null, submitted=false;
function renderPalette(){
  var p=document.getElementById('palette'); if(!p) return; p.innerHTML='';
  QUESTIONS.forEach(function(_,i){
    var b=document.createElement('button'); b.type='button'; b.textContent=i+1;
    if(answers[i]!==undefined) b.className='answered';
    if(marked[i]) b.className+=' marked';
    if(i===current) b.className+=' current';
    b.onclick=function(){current=i; renderQ();};
    p.appendChild(b);
  });
}
function renderQ(){
  var box=document.getElementById('qbox'); if(!box) return;
  var q=QUESTIONS[current];
  var html='<div class="qcard"><h3>প্রশ্ন '+(current+1)+' / '+QUESTIONS.length+'</h3><p><strong>'+q.q+'</strong></p><div class="opts">';
  q.o.forEach(function(opt,i){
    var checked=answers[current]===i?' checked':'';
    html+='<label><input type="radio" name="q'+current+'" value="'+i+'"'+checked+'> '+opt+'</label>';
  });
  html+='</div><p><label><input type="checkbox" id="markChk" '+(marked[current]?'checked':'')+'> পরে দেখার জন্য চিহ্নিত করুন (Mark for review)</label></p></div>';
  box.innerHTML=html; renderPalette();
  box.querySelectorAll('input[type=radio]').forEach(function(r){
    r.addEventListener('change',function(){answers[current]=parseInt(r.value,10); save(); renderPalette();});
  });
  var mc=document.getElementById('markChk');
  if(mc) mc.addEventListener('change',function(){marked[current]=mc.checked; save(); renderPalette();});
}
function fmt(s){var m=Math.floor(s/60), ss=s%60; return (m<10?'0':'')+m+':'+(ss<10?'0':'')+ss;}
function tick(){
  left--; var t=document.getElementById('timer'); if(t) t.textContent='বাকি সময়: '+fmt(Math.max(left,0));
  if(left<=0){ submitExam(true); }
}
function save(){ try{localStorage.setItem('sp-exam-practice', JSON.stringify({answers:answers,marked:marked,left:left}));}catch(e){} }
function loadSaved(){
  try{var s=JSON.parse(localStorage.getItem('sp-exam-practice')||'null'); if(s){answers=s.answers||{}; marked=s.marked||{}; left=s.left||totalTime;}}catch(e){}
}
function startExam(){
  var intro=document.getElementById('examIntro'), area=document.getElementById('examArea');
  if(intro) intro.style.display='none'; if(area) area.style.display='block';
  loadSaved(); renderQ();
  if(!timerId) timerId=setInterval(tick,1000);
  var t=document.getElementById('timer'); if(t) t.textContent='বাকি সময়: '+fmt(left);
}
function submitExam(auto){
  if(submitted) return; submitted=true; if(timerId) clearInterval(timerId);
  var correct=0, wrong=0, unanswered=0, html='<h2>ফলাফল — অনুশীলন পরীক্ষা</h2>';
  QUESTIONS.forEach(function(q,i){
    if(answers[i]===undefined) unanswered++;
    else if(answers[i]===q.a) correct++; else wrong++;
  });
  html+='<div class="cards"><div class="card"><div class="big">'+correct+' / '+QUESTIONS.length+'</div><div class="label">সঠিক উত্তর</div></div><div class="card"><div class="big">'+wrong+'</div><div class="label">ভুল উত্তর</div></div><div class="card"><div class="big">'+unanswered+'</div><div class="label">উত্তর দেওয়া হয়নি</div></div><div class="card"><div class="big">'+Math.round(correct/QUESTIONS.length*100)+'%</div><div class="label">স্কোর</div></div></div>';
  html+='<p>'+(auto?'সময় শেষ হওয়ায় পরীক্ষাটি স্বয়ংক্রিয়ভাবে জমা হয়েছে।':'পরীক্ষাটি জমা দেওয়া হয়েছে।')+' এটি একটি অনুশীলন পরীক্ষা — প্রতিটি প্রশ্নে ১ নম্বর, নেগেটিভ মার্কিং নেই। আসল পরীক্ষায় নেগেটিভ মার্কিং থাকতে পারে (0 বা 0.25), তা পরীক্ষার বিবরণে লেখা থাকবে।</p>';
  QUESTIONS.forEach(function(q,i){
    var mine=answers[i];
    html+='<div class="qcard"><p><strong>প্রশ্ন '+(i+1)+':</strong> '+q.q+'</p><p>আপনার উত্তর: '+(mine===undefined?'— উত্তর দেননি':q.o[mine])+' | সঠিক উত্তর: '+q.o[q.a]+'</p>';
    html+= mine===q.a ? '<div class="expl">✓ সঠিক। '+q.ex+'</div>' : '<div class="wrong">✗ '+(mine===undefined?'উত্তর দেওয়া হয়নি। ':'ভুল। ')+q.ex+'</div>';
    html+='</div>';
  });
  html+='<p><button class="btn" onclick="location.reload()">আবার পরীক্ষা দিন</button> <a class="btn orange" href="/exams/">সব পরীক্ষা দেখুন</a></p>';
  var area=document.getElementById('examArea'); if(area) area.innerHTML=html;
  try{localStorage.removeItem('sp-exam-practice');}catch(e){}
  window.scrollTo({top:0,behavior:'smooth'});
}
