from flask import Flask, render_template_string, request, jsonify
import os
import requests

app = Flask(__name__)

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-flash-lite-latest"

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>NAVIX AI</title>
<style>
:root{--bg:#050817;--panel:#0b1428;--line:#183c68;--cyan:#29dcff;--purple:#9b65ff;--text:#e8f7ff;--muted:#8ca8c4}
*{box-sizing:border-box}
body{margin:0;background:radial-gradient(ellipse at 55% 15%,#101c43 0%,var(--bg) 58%);color:var(--text);font-family:Arial,sans-serif;height:100dvh;overflow:hidden}
button,input{font:inherit}
.app{height:100dvh;display:flex}
.sidebar{width:265px;background:#070e1feF;border-right:1px solid #18365c;padding:16px;display:flex;flex-direction:column;gap:12px;z-index:5;transition:transform .25s}
.brand{font-size:25px;letter-spacing:7px;color:var(--cyan);text-shadow:0 0 16px #00bfff;padding:12px 8px}
.sidebtn{border:1px solid #1c4770;background:#0c1a31;color:var(--text);padding:13px;border-radius:12px;text-align:left}
.sidebtn:active,.send:active,.mic:active{transform:scale(.98)}
.historyTitle{font-size:11px;color:var(--muted);letter-spacing:2px;margin:15px 5px 4px}
.history{overflow:auto;display:flex;flex-direction:column;gap:6px}
.history button{background:transparent;border:0;color:#bfd5e9;text-align:left;padding:10px;border-radius:9px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.history button.active,.history button:hover{background:#122747}
.sidefoot{margin-top:auto;color:#6485a8;font-size:12px;padding:8px}
.main{min-width:0;flex:1;display:flex;flex-direction:column;position:relative}
.topbar{height:62px;display:flex;align-items:center;gap:13px;padding:0 17px;border-bottom:1px solid #142c4c;background:#070d1bbd}
.menu{border:1px solid #20486e;color:var(--cyan);background:#0b1a30;border-radius:10px;padding:9px 12px}
.topname{font-weight:bold;letter-spacing:4px;color:#c9f5ff}
.status{margin-left:auto;color:#61e9bb;font-size:12px;letter-spacing:1px}
.workspace{flex:1;min-height:0;display:flex;flex-direction:column;align-items:center}
.mascotArea{height:clamp(190px,33vh,285px);width:100%;display:flex;align-items:center;justify-content:center;position:relative;flex-shrink:0;overflow:hidden}
.mascotArea:before,.mascotArea:after{content:"";position:absolute;width:245px;height:70px;border:1px solid #26cfff88;border-radius:50%;transform:rotate(-12deg);box-shadow:0 0 18px #00bfff55;animation:orbit 7s linear infinite}
.mascotArea:after{width:285px;height:88px;border-color:#a16aff88;transform:rotate(18deg);animation-direction:reverse}
.platform{position:absolute;bottom:18px;width:230px;height:28px;border:2px solid #25cfff88;border-radius:50%;box-shadow:0 0 22px #00bfff, inset 0 0 15px #765bff66}
.slime{width:132px;height:125px;position:relative;z-index:1;border-radius:48% 52% 43% 57%/57% 48% 52% 43%;background:radial-gradient(circle at 32% 25%,#c4ffff 0%,#45dfff 15%,#087dff 48%,#6d39d7 78%,#a45dff 100%);box-shadow:0 0 22px #19dfff,0 0 60px #335cffaa,inset -12px -15px 30px #5b2acb,inset 8px 8px 22px #d1ffff;animation:float 3s ease-in-out infinite,morph 6s ease-in-out infinite}
.slime:before{content:"";position:absolute;left:24px;top:17px;width:42px;height:18px;border-radius:50%;background:#e8ffffaa;filter:blur(5px);transform:rotate(-25deg)}
.slime:after{content:"";position:absolute;right:17px;bottom:22px;width:28px;height:13px;border-radius:50%;background:#b3a2ff99;filter:blur(7px)}
.particle{position:absolute;width:5px;height:5px;border-radius:50%;background:#80f4ff;box-shadow:0 0 12px #38dfff;animation:rise 3s ease-in-out infinite}
.p1{left:25%;top:45%}.p2{right:25%;top:35%;animation-delay:1s}.p3{left:36%;top:75%;animation-delay:1.7s}
.state-listening .slime{animation:listen .65s ease-in-out infinite alternate,morph 2s ease-in-out infinite;box-shadow:0 0 35px #28eaff,0 0 90px #377dff}
.state-thinking .slime{animation:think 1.2s ease-in-out infinite,morph 4s ease-in-out infinite;filter:hue-rotate(15deg)}
.state-speaking .slime{animation:speak .38s ease-in-out infinite alternate,morph 2.5s ease-in-out infinite;box-shadow:0 0 35px #ad75ff,0 0 95px #7350ff}
.state-listening .mascotArea:before,.state-speaking .mascotArea:before{animation-duration:1.4s;box-shadow:0 0 30px #00dfff}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-13px)}}
@keyframes morph{0%,100%{border-radius:48% 52% 43% 57%/57% 48% 52% 43%}50%{border-radius:57% 43% 55% 45%/45% 57% 43% 55%}}
@keyframes orbit{to{transform:rotate(348deg)}}
@keyframes rise{0%,100%{opacity:.2;transform:translateY(10px)}50%{opacity:1;transform:translateY(-12px)}}
@keyframes listen{from{transform:scale(1)}to{transform:scale(1.13,.91)}}
@keyframes think{0%,100%{transform:translate(0,0) rotate(0)}30%{transform:translate(8px,-7px) rotate(5deg)}70%{transform:translate(-7px,5px) rotate(-5deg)}}
@keyframes speak{from{transform:scale(1,.94)}to{transform:scale(1.08,1.08)}}
.greeting{font-size:18px;color:#c9efff;margin:0 12px 12px;text-align:center}
.chat{width:min(850px,94%);flex:1;min-height:0;overflow:auto;padding:10px 4px 18px}
.msg{padding:14px 16px;margin:10px 0;border-radius:16px;line-height:1.5;white-space:pre-wrap;overflow-wrap:anywhere}
.msg.user{background:#102849;border:1px solid #1c5c8c;margin-left:12%}
.msg.ai{background:#0a172b;border:1px solid #193b60;margin-right:8%}
.msg strong{display:block;color:var(--cyan);font-size:11px;letter-spacing:1px;margin-bottom:5px}
.composer{width:min(850px,94%);padding:12px 0 calc(14px + env(safe-area-inset-bottom));display:flex;gap:8px}
.composer input{min-width:0;flex:1;background:#0b1830;border:1px solid #23527d;color:white;border-radius:15px;padding:15px;outline:none}
.composer input:focus{border-color:var(--cyan);box-shadow:0 0 12px #00bfff44}
.send,.mic{border:0;border-radius:14px;padding:0 17px;color:#001321;background:linear-gradient(135deg,#38e7ff,#8b69ff);font-weight:bold}
.mic{font-size:19px;padding:0 15px}
@media(max-width:650px){.sidebar{position:absolute;inset:0 auto 0 0;transform:translateX(-105%);box-shadow:20px 0 60px #0009}.sidebar.open{transform:translateX(0)}.mascotArea{height:clamp(170px,27vh,225px)}.slime{width:112px;height:108px}.greeting{font-size:16px}.msg.user{margin-left:5%}.msg.ai{margin-right:3%}}
</style>
</head>
<body>
<div class="app">
<aside class="sidebar" id="sidebar">
<div class="brand">NAVIX</div>
<button class="sidebtn" onclick="newChat()">＋　New Chat</button>
<div class="historyTitle">RECENT CHATS</div>
<div class="history" id="history"></div>
<div class="sidefoot">NAVIX AI · Gemini powered</div>
</aside>
<main class="main">
<div class="topbar"><button class="menu" onclick="toggleSidebar()">☰</button><div class="topname">NAVIX</div><div class="status" id="status">● ONLINE</div></div>
<section class="workspace" id="workspace">
<div class="mascotArea" id="mascot"><div class="slime"></div><i class="particle p1"></i><i class="particle p2"></i><i class="particle p3"></i><div class="platform"></div></div>
<div class="greeting" id="greeting">Hello! I am NAVIX. How can I help you?</div>
<div class="chat" id="chat"></div>
<div class="composer"><input id="msg" placeholder="Message NAVIX..." autocomplete="off"><button class="mic" onclick="listen()" title="Voice input">🎙</button><button class="send" onclick="send()">➤</button></div>
</section>
</main>
</div>
<script>
let chats=JSON.parse(localStorage.getItem("navix_chats")||"[]");
let currentId=null, stateTimer=null;
function save(){localStorage.setItem("navix_chats",JSON.stringify(chats));renderHistory()}
function current(){return chats.find(c=>c.id===currentId)}
function newChat(){let c={id:Date.now(),title:"New chat",messages:[]};chats.unshift(c);currentId=c.id;save();renderChat();closeSidebar()}
function renderHistory(){let h=document.getElementById("history");h.textContent="";chats.forEach(c=>{let b=document.createElement("button");b.textContent="▸ "+c.title;b.className=c.id===currentId?"active":"";b.onclick=()=>{currentId=c.id;renderChat();renderHistory();closeSidebar()};b.oncontextmenu=e=>{e.preventDefault();if(confirm("Delete this chat?")){chats=chats.filter(x=>x.id!==c.id);if(currentId===c.id)currentId=null;save();renderChat()}};h.appendChild(b)})}
function renderChat(){let box=document.getElementById("chat");box.textContent="";let c=current();if(!c){document.getElementById("greeting").style.display="block";return}document.getElementById("greeting").style.display=c.messages.length?"none":"block";c.messages.forEach(m=>addMessage(m.role,m.text))}
function addMessage(role,text){let box=document.getElementById("chat"),d=document.createElement("div");d.className="msg "+(role==="YOU"?"user":"ai");let s=document.createElement("strong");s.textContent=role;let t=document.createElement("div");t.textContent=text;d.append(s,t);box.appendChild(d);box.scrollTop=box.scrollHeight}
function setState(s,label){let m=document.getElementById("mascot");m.classList.remove("state-listening","state-thinking","state-speaking");if(s!=="idle")m.classList.add("state-"+s);document.getElementById("status").textContent="● "+label}
function toggleSidebar(){document.getElementById("sidebar").classList.toggle("open")}
function closeSidebar(){document.getElementById("sidebar").classList.remove("open")}
async function send(){let input=document.getElementById("msg"),text=input.value.trim();if(!text)return;if(!current())newChat();let c=current();input.value="";if(!c.messages.length)c.title=text.slice(0,28);c.messages.push({role:"YOU",text});addMessage("YOU",text);document.getElementById("greeting").style.display="none";save();setState("thinking","THINKING...");
try{let r=await fetch("/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({message:text})});let d=await r.json();let reply=d.reply||"I could not create a reply.";c.messages.push({role:"NAVIX",text:reply});addMessage("NAVIX",reply);save();speak(reply)}catch(e){let reply="Connection error. Please check that NAVIX server is running.";c.messages.push({role:"NAVIX",text:reply});addMessage("NAVIX",reply);save();setState("idle","ONLINE")}}
function speak(text){if(!("speechSynthesis" in window)){setState("idle","ONLINE");return}speechSynthesis.cancel();let u=new SpeechSynthesisUtterance(text);u.lang="hi-IN";let voices=speechSynthesis.getVoices();let v=voices.find(x=>x.lang.toLowerCase()==="hi-in")||voices.find(x=>x.lang.toLowerCase().startsWith("hi"));if(v)u.voice=v;u.onstart=()=>setState("speaking","SPEAKING...");u.onend=()=>setState("idle","ONLINE");u.onerror=()=>setState("idle","ONLINE");speechSynthesis.speak(u)}
function listen(){let SR=window.SpeechRecognition||window.webkitSpeechRecognition;if(!SR){alert("Voice input is not supported in this browser.");return}let rec=new SR();rec.lang="hi-IN";rec.interimResults=false;rec.onstart=()=>setState("listening","LISTENING...");rec.onresult=e=>{document.getElementById("msg").value=e.results[0][0].transcript;setState("idle","ONLINE");send()};rec.onerror=()=>setState("idle","VOICE ERROR");rec.onend=()=>{if(!document.getElementById("mascot").classList.contains("state-thinking"))setState("idle","ONLINE")};rec.start()}
document.getElementById("msg").addEventListener("keydown",e=>{if(e.key==="Enter")send()});
if(!chats.length)newChat();else{currentId=chats[0].id;renderChat();renderHistory()}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    if not message:
        return jsonify(reply="Please type or say something.")
    if not API_KEY:
        return jsonify(reply="Gemini API key missing. Set GEMINI_API_KEY in Termux.")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    try:
        r = requests.post(
            url,
            headers={"x-goog-api-key": API_KEY},
            json={"contents": [{"parts": [{"text": message}]}]},
            timeout=45
        )
        r.raise_for_status()
        reply = r.json()["candidates"][0]["content"]["parts"][0]["text"]
        return jsonify(reply=reply)
    except requests.RequestException:
        return jsonify(reply="AI connection error. Please check your internet and try again.")
    except (KeyError, IndexError, TypeError, ValueError):
        return jsonify(reply="AI returned an unexpected response. Please try again.")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
