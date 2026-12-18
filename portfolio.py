from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#101d30">
<title>Momina | Creative Developer</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@1,600;1,700&display=swap" rel="stylesheet">

<style>
:root {
    --bg: #101d30;
    --bg-soft: #172840;
    --panel: #1b2d43;
    --beige: #e9dcc5;
    --cream: #f5eee2;
    --muted: #aeb9c7;
    --line: rgba(233,220,197,.18);
    --accent: #d4b98e;
    --mono: 'DM Mono', monospace;
    --display: 'Manrope', sans-serif;
    --body: 'DM Sans', sans-serif;
    --highlight: 'Playfair Display', serif;
}

* { margin: 0; padding: 0; box-sizing: border-box; }

html { scroll-behavior: smooth; scroll-padding-top: 90px; }

body {
    background: var(--bg);
    color: var(--cream);
    font-family: var(--body);
    overflow-x: hidden;
}

body::before {
    content: "";
    position: fixed;
    inset: 0;
    z-index: -2;
    pointer-events: none;
    background-image:
        linear-gradient(rgba(233,220,197,.035) 1px, transparent 1px),
        linear-gradient(90deg,rgba(233,220,197,.035) 1px, transparent 1px);
    background-size: 60px 60px;
    mask-image: linear-gradient(to bottom, #000, transparent 85%);
}

a { color: inherit; text-decoration: none; }
.wrap { width: min(1160px, 88%); margin: auto; }

.cursor-glow {
    position: fixed; z-index: 0; pointer-events: none;
    width: 280px; height: 280px; border-radius: 50%;
    background: radial-gradient(circle,rgba(212,185,142,.09),transparent 70%);
    transform: translate(-50%,-50%); left: -400px; top: -400px;
}

nav {
    height: 84px; width: min(1160px,88%); margin: auto;
    display: flex; align-items: center; justify-content: space-between;
    border-bottom: 1px solid var(--line); position: relative; z-index: 10;
}

.logo { font: 800 25px var(--display); letter-spacing: -1.5px; }
.logo span, .footer-logo span { color: var(--accent); }

.nav-links { display: flex; align-items: center; gap: 34px; }
.nav-links a { font-size: 12px; color: var(--muted); transition: .25s; }
.nav-links a:hover { color: var(--beige); }
.nav-links .contact-link {
    border: 1px solid rgba(233,220,197,.4);
    padding: 11px 17px; border-radius: 5px; color: var(--beige);
}
.nav-links .contact-link:hover { background: var(--beige); color: var(--bg); }

.hero {
    width: min(1200px,90%); min-height: 590px; margin: auto;
    display: grid; grid-template-columns: 1.18fr .82fr;
    align-items: center; gap: 32px; padding: 75px 0 85px;
    position: relative; z-index: 1;
}

.hero-copy { position: relative; z-index: 2; width: 100%; max-width: 670px; }
.eyebrow {
    display: inline-flex; align-items: center; gap: 10px;
    color: #c9c4ba; font: 10px var(--mono);
    letter-spacing: 1.5px; margin-bottom: 29px;
}
.status-dot {
    width: 7px; height: 7px; background: #a8c9a9;
    border-radius: 50%; box-shadow: 0 0 12px #a8c9a9;
}
.hero h1 {
    font: 700 clamp(43px,4.7vw,62px)/1.32 var(--display);
    letter-spacing: -1.7px; max-width: 670px; color: var(--cream); word-spacing: 2px;
}
.hero h1 .gradient {
    color: var(--beige); background: none; padding: 0; border-radius: 0;
    font: italic 600 .98em var(--highlight); letter-spacing: -1.2px; display: inline;
}
.hero-description {
    max-width: 465px; color: var(--muted); font-size: 13px;
    line-height: 2; letter-spacing: .15px; margin-top: 27px;
}
.hero-actions { display: flex; gap: 13px; align-items: center; flex-wrap: wrap; margin-top: 32px; }
.btn {
    display: inline-flex; align-items: center; justify-content: center; gap: 8px;
    padding: 10px 15px; border-radius: 5px; font: 500 9px var(--mono);
    letter-spacing: .5px; border: 1px solid var(--beige); color: var(--beige);
    background: transparent;
    transition: background .3s ease, color .3s ease, transform .3s ease, box-shadow .3s ease;
}
.btn:hover { background: var(--beige); color: var(--bg); transform: translateY(-4px); box-shadow: 0 8px 20px #0003; }

.visual-area {
    min-width: 0; min-height: 420px; position: relative;
    display: flex; justify-content: center; align-items: center; perspective: 1100px;
}
.visual-area::before {
    content: ""; position: absolute; width: 310px; height: 310px;
    background: radial-gradient(circle, #d4b98e20, transparent 70%);
    border-radius: 50%; filter: blur(15px); z-index: -1;
}
.profile-image {
    display: block; width: 340px; height: 410px; max-width: 100%;
    object-fit: cover; object-position: center; border-radius: 18px;
    border: 1px solid rgba(233,220,197,.5);
    transform: perspective(1000px) rotateY(-10deg) rotateX(3deg);
    box-shadow: 18px 20px 0 -8px #d4b98e30, 0 25px 50px #0007, 0 0 35px #d4b98e18;
    transition: transform .5s ease, box-shadow .5s ease;
}
.profile-image:hover {
    transform: perspective(1000px) rotateY(0deg) rotateX(0deg) translateY(-8px);
    box-shadow: 0 35px 65px #0008, 0 0 40px #d4b98e25;
}

.stats-band {
    width: min(1160px,88%); margin: 0 auto 65px; overflow: hidden;
    background: var(--beige); color: var(--bg); border-radius: 9px;
    padding: 28px 0; position: relative; z-index: 2; box-shadow: 0 18px 45px #050d1b35;
    -webkit-mask-image: linear-gradient(to right,transparent 0%,#000 10%,#000 90%,transparent 100%);
    mask-image: linear-gradient(to right,transparent 0%,#000 10%,#000 90%,transparent 100%);
}
.stats-track { display: flex; width: max-content; animation: moveStats 18s linear infinite; }
.stats-band:hover .stats-track { animation-play-state: paused; }
.stat { flex: 0 0 280px; text-align: center; padding: 7px 15px; border-right: 1px solid #101d3030; }
.stat h2 { font: 800 34px var(--display); letter-spacing: -1.5px; }
.stat p { font: 10px var(--mono); letter-spacing: 1px; margin-top: 5px; color: #5a5a57; }
@keyframes moveStats { from { transform: translateX(-50%); } to { transform: translateX(0); } }

.section { padding: 85px 0; position: relative; z-index: 1; }
.section-heading {
    display: flex; justify-content: space-between; align-items: end;
    gap: 25px; margin-bottom: 40px;
}
.kicker { font: 10px var(--mono); letter-spacing: 1.6px; color: var(--accent); margin-bottom: 13px; }
.section-heading h2, .experience h2 {
    font: 700 clamp(34px,4vw,49px)/1.1 var(--display); letter-spacing: -2px;
}
.section-heading p { max-width: 330px; color: var(--muted); font-size: 12px; line-height: 1.9; }

.projects { width: 100%; overflow: visible; position: relative; -webkit-mask-image: none; mask-image: none; }
.projects-track { display: block; width: 100%; animation: none !important; transform: none !important; will-change: auto; }
.projects-group {
    display: grid; grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 24px; width: 100%; padding: 0;
}
.projects-group[aria-hidden="true"] { display: none; }
.project-card {
    width: 100%; min-width: 0; padding: 10px; border: 1px solid var(--line);
    border-radius: 10px; background: linear-gradient(145deg,#1b2d43,#142237);
    transition: transform .4s,border-color .4s,box-shadow .4s; overflow: hidden;
}
.project-card:hover { transform: translateY(-5px); border-color: #d4b98e80; box-shadow: 0 18px 40px #050d1b50; }
.project-preview {
    height: 175px; border-radius: 7px; position: relative; overflow: hidden;
    display: flex; align-items: center; justify-content: center; isolation: isolate;
}
.preview-laman { background: radial-gradient(circle at 80% 20%,#e6c28235,transparent 38%),linear-gradient(135deg,#33271f,#0d0b0b); }
.preview-ghar { background: radial-gradient(circle at 80% 15%,#77c7ad35,transparent 40%),linear-gradient(145deg,#142a29,#101719); }
.preview-restore { background: radial-gradient(circle at 20% 80%,#c49d7735,transparent 40%),linear-gradient(145deg,#30251f,#14100e); }
.laman-real-image, .ghar-real-image, .restore-real-image {
    width: 100%; height: 100%; display: block; object-fit: cover;
    object-position: center; border-radius: 7px; transition: transform .6s ease;
}
.project-card:hover .laman-real-image, .project-card:hover .ghar-real-image, .project-card:hover .restore-real-image { transform: scale(1.035); }
.preview-restore .project-orbit { display: none; }
.project-orbit {
    position: absolute; width: 130px; height: 130px; border: 1px solid #ffffff20;
    border-radius: 50%; animation: spin 20s linear infinite; pointer-events: none;
}
@keyframes spin { to { transform: rotate(360deg); } }
.project-orbit::before, .project-orbit::after {
    content: ""; position: absolute; width: 7px; height: 7px; border-radius: 50%;
    background: #e9dcc5; box-shadow: 0 0 15px #d4b98e;
}
.project-orbit::before { top: 17px; left: 20px; }
.project-orbit::after { bottom: 17px; right: 20px; }
.project-info { padding: 14px 9px 9px; position: relative; z-index: 2; }
.project-number { font: 9px var(--mono); color: var(--accent); letter-spacing: 1px; margin-bottom: 9px; }
.project-info h3 { font: 700 20px var(--display); letter-spacing: -.6px; margin-bottom: 8px; }
.project-info p { color: var(--muted); font-size: 11px; line-height: 1.75; max-width: 390px; }
.project-tags { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 12px; }
.project-tags span, .skills span {
    border: 1px solid #d4b98e45; background: #d4b98e0d; color: var(--beige);
    border-radius: 30px; padding: 6px 8px; font: 8px var(--mono);
}
.project-link { display: inline-flex; align-items: center; gap: 8px; margin-top: 15px; color: var(--beige); font: 9px var(--mono); }
.project-link span {
    display: grid; place-items: center; width: 24px; height: 24px;
    border: 1px solid #d4b98e70; border-radius: 50%; transition: .3s;
}
.project-link:hover span { background: var(--beige); color: var(--bg); transform: rotate(45deg); }

.about-panel {
    margin: 20px auto 70px; padding: 48px 42px; display: grid;
    grid-template-columns: 1fr 1fr; gap: 45px; align-items: center;
    border: 1px solid rgba(233,220,197,.2); border-radius: 15px;
    background: radial-gradient(circle at 15% 45%,#d4b98e12,transparent 42%),linear-gradient(135deg,#1b2d43,#142237);
    position: relative; z-index: 1; overflow: hidden; box-shadow: 0 25px 60px #050d1b35;
}
.about-panel::before {
    content: ""; position: absolute; width: 300px; height: 300px; border-radius: 50%;
    background: #d4b98e0b; filter: blur(60px); left: -100px; top: 10px; pointer-events: none;
}
.about-visual { min-width: 0; min-height: 340px; position: relative; display: flex; justify-content: center; align-items: center; perspective: 1400px; }
.workspace-glow { position: absolute; width: 280px; height: 230px; border-radius: 50%; background: radial-gradient(circle,#d4b98e30,transparent 70%); filter: blur(12px); }
.workspace { position: relative; width: 100%; max-width: 440px; height: 320px; animation: workspaceFloat 5s ease-in-out infinite; transform-style: preserve-3d; }
@keyframes workspaceFloat { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-5px); } }

.laptop {
    position: absolute; width: 310px; height: 245px; left: 38px; top: 24px;
    transform: perspective(1100px) rotateY(10deg) rotateX(7deg) rotateZ(-1deg);
    transform-style: preserve-3d; transform-origin: center center; z-index: 3;
    filter: drop-shadow(10px 18px 13px #0006);
}
.laptop-screen {
    position: absolute; width: 270px; height: 174px; left: 20px; top: 0; padding: 8px;
    background: linear-gradient(145deg,#f0f1f2,#aeb4bb 75%,#858d96);
    border: 1px solid #f8f8f8; border-radius: 11px 11px 4px 4px;
    box-shadow: inset 0 0 0 1px #ffffffa8, 0 2px 3px #0005; transform: translateZ(4px); overflow: hidden;
}
.laptop-screen::before {
    content: ""; position: absolute; width: 4px; height: 4px; top: 3px; left: 50%;
    transform: translateX(-50%); border-radius: 50%; background: #3b4148;
    box-shadow: 0 0 2px #000; z-index: 5;
}
.laptop-screen::after {
    content: ""; position: absolute; height: 3px; width: 34px; bottom: 2px; left: 50%;
    transform: translateX(-50%); background: #a2a7ad; border-radius: 5px;
}
.screen-content { height: 100%; background: linear-gradient(135deg,#101827,#172538); border-radius: 3px; overflow: hidden; box-shadow: inset 0 0 15px #0008; }
.editor-top { height: 23px; display: flex; align-items: center; justify-content: space-between; padding: 0 9px; background: #202c3c; border-bottom: 1px solid #ffffff12; }
.editor-dots { display: flex; gap: 4px; }
.editor-dots span { width: 5px; height: 5px; border-radius: 50%; }
.editor-dots span:nth-child(1) { background: #d98a80; }
.editor-dots span:nth-child(2) { background: #d8b77c; }
.editor-dots span:nth-child(3) { background: #91b995; }
.editor-tab { color: #b9c3d0; font: 6px var(--mono); letter-spacing: .2px; }
.code-editor { display: flex; padding: 9px 7px; gap: 8px; height: calc(100% - 23px); overflow: hidden; }
.line-numbers { display: flex; flex-direction: column; gap: 5px; color: #64748b; font: 7px/1.3 var(--mono); text-align: right; user-select: none; }
.java-code { color: #dce5ef; font: 7px/1.3 var(--mono); white-space: pre; letter-spacing: -.25px; }
.java-purple { color: #c7a4f3; }
.java-blue { color: #86c7ee; }
.java-yellow { color: #e7cb8c; }
.java-green { color: #9bc995; }
.java-orange { color: #e9a879; }
.java-white { color: #e3e8f0; }
.laptop-base {
    position: absolute; width: 310px; height: 105px; left: 0; top: 165px;
    border-radius: 4px 4px 13px 13px; border: 1px solid #f7f7f7;
    background: linear-gradient(180deg,#e9ebed 0%,#c9cdd1 45%,#aeb4ba 100%);
    box-shadow: inset 0 2px 3px #ffffff, inset 0 -5px 8px #72798255, 0 8px 12px #0005;
    transform: perspective(520px) rotateX(54deg); transform-origin: top center; z-index: 2;
}
.keyboard {
    position: absolute; width: 226px; height: 43px; left: 50%; top: 8px;
    transform: translateX(-50%); display: grid; grid-template-columns: repeat(12,1fr);
    grid-template-rows: repeat(3,1fr); gap: 3px; padding: 4px 5px;
    background: #9ba1a8; border-radius: 4px; box-shadow: inset 0 1px 3px #0004, 0 1px 1px #fff8;
}
.keyboard span { background: linear-gradient(145deg,#555d66,#343b44); border-radius: 2px; box-shadow: 0 1px 1px #fff6, 0 2px 2px #0004; }
.trackpad { position: absolute; width: 72px; height: 25px; left: 50%; bottom: 8px; transform: translateX(-50%); border: 1px solid #9da4ab; border-radius: 4px; background: linear-gradient(145deg,#dce0e3,#c1c7cc); box-shadow: inset 0 1px 3px #fff, 0 1px 2px #0002; }
.laptop-base::after { content: ""; position: absolute; left: 50%; bottom: 2px; transform: translateX(-50%); width: 42px; height: 2px; border-radius: 0 0 4px 4px; background: #858c94; }

.coffee-mug { position: absolute; width: 76px; height: 72px; right: 7px; bottom: 50px; z-index: 4; transform: rotate(-7deg); filter: drop-shadow(7px 12px 9px #0006); animation: mugFloat 4s ease-in-out infinite; }
@keyframes mugFloat { 0%,100% { transform: translateY(0) rotate(-7deg); } 50% { transform: translateY(-5px) rotate(-4deg); } }
.mug-body { position: absolute; width: 59px; height: 58px; bottom: 0; left: 0; border-radius: 8px 8px 20px 20px; background: linear-gradient(110deg,#f3e7d3 0%,#c9b69c 48%,#f1e4d1 85%); box-shadow: inset -8px -5px 12px #78644a30, inset 5px 3px 8px #fff8; }
.mug-body::before { content: ""; position: absolute; width: 47px; height: 12px; top: -4px; left: 6px; border-radius: 50%; background: #675444; border: 3px solid #e8dac3; box-shadow: inset 0 2px 3px #0007; }
.mug-handle { position: absolute; width: 27px; height: 31px; right: -12px; top: 12px; border: 7px solid #c9b69c; border-left: 0; border-radius: 0 18px 18px 0; transform: rotate(5deg); }
.steam { position: absolute; width: 8px; height: 29px; top: -35px; left: 19px; border-left: 2px solid rgba(245,238,226,.7); border-radius: 50%; filter: blur(1px); animation: steamRise 2.4s ease-in-out infinite; }
.steam:nth-child(2) { left: 32px; top: -42px; height: 34px; animation-delay: .6s; }
.steam:nth-child(3) { left: 43px; top: -31px; height: 25px; animation-delay: 1.1s; }
@keyframes steamRise { 0% { opacity: 0; transform: translateY(8px) scaleX(.8); } 35% { opacity: .8; } 100% { opacity: 0; transform: translateY(-28px) scaleX(1.6); } }
.workspace-platform { position: absolute; width: 365px; height: 45px; left: 25px; bottom: 8px; border-radius: 50%; background: linear-gradient(180deg,#d4b98e,#88785f); transform: perspective(400px) rotateX(58deg); box-shadow: 0 18px 20px #0005, inset 0 3px 4px #fff5; z-index: 1; }
.workspace-platform::after { content: ""; position: absolute; width: 75%; height: 2px; background: #fff5; top: 8px; left: 13%; border-radius: 50%; }
.workspace-label { position: absolute; top: 12px; right: 0; padding: 8px 12px; border: 1px solid #d4b98e50; border-radius: 6px; background: #101d30d9; color: var(--beige); font: 9px var(--mono); letter-spacing: .5px; box-shadow: 0 8px 20px #0004; animation: detailFloat 4s ease-in-out infinite; }
.workspace-label span { color: #a8c9a9; margin-right: 5px; }
.workspace-chip { position: absolute; left: 0; bottom: 64px; padding: 8px 11px; border-radius: 6px; background: #d4b98e; color: #101d30; font: 9px var(--mono); box-shadow: 0 8px 18px #0004; transform: rotate(-5deg); animation: detailFloat 4.5s ease-in-out infinite; }
@keyframes detailFloat { 0%,100% { transform: translateY(0) rotate(-2deg); } 50% { transform: translateY(-7px) rotate(2deg); } }

.about-copy { position: relative; z-index: 2; padding: 10px 0; }
.about-copy .kicker { margin-bottom: 16px; }
.about-copy h2 { font: 700 clamp(36px,4vw,49px)/1.13 var(--display); letter-spacing: -2px; margin-bottom: 21px; }
.about-copy h2 span { color: var(--accent); font: italic 600 1em var(--highlight); }
.about-copy p { color: var(--muted); font-size: 12px; line-height: 2.05; margin-bottom: 13px; }
.about-copy .about-note { color: var(--beige); font-size: 11px; font-style: italic; margin-top: 20px; }
.about-divider { width: 55px; height: 2px; background: var(--accent); margin: 20px 0; border-radius: 5px; }

.experience { padding: 35px 0 105px; position: relative; z-index: 1; }
.experience-intro { display: flex; justify-content: space-between; align-items: end; gap: 25px; margin-bottom: 35px; }
.experience-intro h2 { font: 700 clamp(34px,4vw,49px)/1.1 var(--display); letter-spacing: -2px; }
.experience-intro p { max-width: 340px; color: var(--muted); font-size: 12px; line-height: 1.9; }
.experience-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
.experience-card { position: relative; padding: 27px; border: 1px solid var(--line); border-radius: 12px; background: linear-gradient(145deg,#1b2d43,#142237); overflow: hidden; transition: .35s ease; }
.experience-card:hover { transform: translateY(-5px); border-color: #d4b98e85; box-shadow: 0 18px 35px #050d1b55; }
.experience-card::after { content: ""; position: absolute; width: 150px; height: 150px; right: -65px; top: -65px; border-radius: 50%; background: #d4b98e0c; filter: blur(10px); pointer-events: none; }
.exp-top { display: flex; align-items: center; justify-content: space-between; gap: 15px; margin-bottom: 22px; }
.exp-icon { width: 48px; height: 48px; display: grid; place-items: center; border-radius: 12px; color: var(--accent); background: #d4b98e14; border: 1px solid #d4b98e35; }
.exp-icon svg { width: 23px; height: 23px; stroke: currentColor; fill: none; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
.exp-index { color: #9daabd; font: 10px var(--mono); letter-spacing: 1px; }
.experience-card h3 { font: 700 21px var(--display); margin-bottom: 8px; }
.duration { color: var(--accent); font: 9px var(--mono); letter-spacing: 1px; margin-bottom: 15px; }
.experience-card p { color: var(--muted); font-size: 11px; line-height: 1.9; }
.exp-tags { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 19px; }
.exp-tags span { border: 1px solid #d4b98e40; background: #d4b98e0d; color: var(--beige); border-radius: 30px; padding: 7px 10px; font: 8px var(--mono); }

.skills-area { margin-top: 55px; }
.skills-heading { display: flex; justify-content: space-between; align-items: end; gap: 20px; margin-bottom: 23px; }
.skills-heading h3 { font: 700 25px var(--display); letter-spacing: -.7px; }
.skills-heading p { color: var(--muted); font-size: 11px; }
.skills-grid { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); gap: 13px; }
.skill-card { min-height: 112px; padding: 17px; border: 1px solid var(--line); border-radius: 10px; background: #172840a8; display: flex; align-items: center; gap: 13px; transition: .3s ease; }
.skill-card:hover { transform: translateY(-4px); border-color: #d4b98e80; background: #1b2d43; box-shadow: 0 12px 25px #050d1b35; }
.skill-icon { width: 42px; height: 42px; flex: 0 0 42px; display: grid; place-items: center; border-radius: 11px; background: #d4b98e14; color: var(--accent); border: 1px solid #d4b98e35; font: 700 15px var(--display); }
.skill-icon svg { width: 22px; height: 22px; stroke: currentColor; fill: none; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
.skill-card h4 { font: 700 12px var(--display); color: var(--cream); margin-bottom: 5px; }
.skill-card small { font: 8px var(--mono); color: var(--muted); line-height: 1.5; }
.skills-footnote { color: var(--muted); font-size: 10px; margin-top: 17px; line-height: 1.8; }

footer {
    border-top: 1px solid var(--line); padding: 32px 6%;
    display: flex; justify-content: space-between; align-items: center;
    gap: 20px; flex-wrap: wrap; position: relative; z-index: 1;
}
.footer-logo { font: 800 23px var(--display); }
.footer-links { display: flex; align-items: center; gap: 27px; flex-wrap: wrap; }
.footer-links a { font-size: 11px; color: var(--muted); transition: .25s; }
.footer-links a:hover { color: var(--beige); }

.fade-up { opacity: 0; transform: translateY(22px); transition: opacity .75s,transform .75s; }
.fade-up.visible { opacity: 1; transform: translateY(0); }

@media(max-width:900px) {
    .hero { grid-template-columns: 1fr; gap: 10px; padding-top: 70px; }
    .hero-copy { max-width: 700px; margin: auto; }
    .hero h1 { max-width: 700px; font-size: clamp(45px,7vw,60px); line-height: 1.3; }
    .hero-description { max-width: 500px; }
    .visual-area { min-height: 420px; }
    .about-panel { grid-template-columns: 1fr; gap: 15px; }
    .about-visual { min-height: 310px; }
    .about-copy { padding: 10px 5px; }
    .projects-group { grid-template-columns: repeat(2,minmax(0,1fr)); gap: 22px; }
    .skills-grid { grid-template-columns: repeat(3,minmax(0,1fr)); }
}
@media(max-width:700px) { .skills-grid { grid-template-columns: repeat(2,minmax(0,1fr)); } }
@media(max-width:600px) {
    nav { height: 72px; width: 90%; }
    .logo { font-size: 20px; }
    .nav-links { gap: 14px; }
    .nav-links a { font-size: 10px; }
    .nav-links a:nth-child(2) { display: none; }
    .nav-links .contact-link { padding: 9px 11px; }
    .hero { width: 90%; padding: 60px 0 25px; gap: 0; min-height: auto; }
    .eyebrow { font-size: 8px; letter-spacing: 1px; margin-bottom: 23px; }
    .hero h1 { font-size: clamp(36px,9vw,49px); line-height: 1.3; letter-spacing: -1.3px; }
    .hero h1 .gradient { letter-spacing: -1px; }
    .hero-description { font-size: 12px; line-height: 1.9; margin-top: 19px; }
    .hero-actions { margin-top: 24px; gap: 10px; }
    .btn { padding: 9px 12px; font-size: 8px; }
    .visual-area { min-height: 310px; }
    .profile-image { width: 240px; height: 280px; }
    .stats-band { width: 90%; margin-bottom: 35px; padding: 20px 0; }
    .stat { flex-basis: 220px; padding: 6px 3px; }
    .stat h2 { font-size: 25px; }
    .stat p { font-size: 8px; letter-spacing: .3px; }
    .section { padding: 70px 0; width: 90%; }
    .section-heading { display: block; }
    .section-heading p { margin-top: 14px; }
    .projects-group { grid-template-columns: 1fr; gap: 22px; }
    .project-card { width: 100%; padding: 9px; }
    .project-preview { height: 190px; }
    .project-info { padding: 13px 7px 8px; }
    .project-info h3 { font-size: 19px; }
    .about-panel { width: 90%; margin: 15px auto 50px; padding: 22px 17px 28px; gap: 5px; }
    .about-visual { min-height: 270px; transform: scale(.88); transform-origin: center; margin: -5px -15px; }
    .workspace { transform: scale(.88); transform-origin: center; }
    .workspace-label { right: -5px; font-size: 8px; }
    .about-copy { padding: 8px 5px; }
    .about-copy h2 { font-size: 35px; }
    .about-copy p { font-size: 11px; line-height: 1.95; }
    .experience { width: 90%; padding: 20px 0 70px; }
    .experience-intro { display: block; margin-bottom: 25px; }
    .experience-intro p { margin-top: 13px; }
    .experience-grid { grid-template-columns: 1fr; }
    .experience-card { padding: 22px; }
    .skills-area { margin-top: 40px; }
    .skills-heading { display: block; margin-bottom: 18px; }
    .skills-heading p { margin-top: 7px; }
    .skills-grid { grid-template-columns: repeat(2,minmax(0,1fr)); gap: 9px; }
    .skill-card { min-height: 100px; padding: 12px 10px; gap: 9px; }
    .skill-icon { width: 34px; height: 34px; flex-basis: 34px; }
    .skill-icon svg { width: 18px; height: 18px; }
    .skill-card h4 { font-size: 10px; }
    .skill-card small { font-size: 7px; }
    footer { padding: 28px 5%; flex-direction: column; align-items: flex-start; }
    .footer-links { flex-direction: column; align-items: flex-start; gap: 13px; }
    .laptop { transform: perspective(1100px) rotateY(10deg) rotateX(7deg) rotateZ(-1deg) scale(.88); transform-origin: center center; }
}
@media(prefers-reduced-motion:reduce) {
    *,*::before,*::after { animation-duration: .01ms !important; transition-duration: .01ms !important; scroll-behavior: auto !important; }
    .fade-up { opacity: 1; transform: none; }
}
</style>
</head>
<body>
<div class="cursor-glow" id="cursorGlow"></div>

<nav>
    <a href="#home" class="logo">M<span>.</span></a>
    <div class="nav-links">
        <a href="#home">Home</a>
        <a href="#work">Work</a>
        <a href="#about">About</a>
        <a href="https://www.linkedin.com/in/momina-kashif-5a1775371" target="_blank" rel="noopener noreferrer" class="contact-link">Let's talk ↗</a>
    </div>
</nav>

<main class="hero" id="home">
    <div class="hero-copy fade-up">
        <div class="eyebrow"><span class="status-dot"></span> SOFTWARE ENGINEER · CREATIVE DEVELOPER</div>
        <h1>Turning <span class="gradient">Ideas</span> into<br><span class="gradient">digital Experiences.</span></h1>
        <p class="hero-description">I build thoughtful websites and digital experiences by combining clean code, creative design and a little imagination.</p>
        <div class="hero-actions">
            <a href="#work" class="btn">EXPLORE MY WORK <span>↗</span></a>
            <a href="#about" class="btn">MORE ABOUT ME</a>
        </div>
    </div>
    <div class="visual-area fade-up">
        <img src="https://instasize.com/api/image/90d5bb85e2bbc17b8943aef83cfb2e1d0722f223db368f5b73af0801d7e12837.jpeg" alt="Momina - Creative Developer" class="profile-image">
    </div>
</main>

<section class="stats-band fade-up">
    <div class="stats-track">
        <div class="stat"><h2>3+</h2><p>PROJECTS</p></div>
        <div class="stat"><h2>1+</h2><p>YEAR EXPERIENCE</p></div>
        <div class="stat"><h2>5+</h2><p>TECHNOLOGIES</p></div>
        <div class="stat" aria-hidden="true"><h2>3+</h2><p>PROJECTS</p></div>
        <div class="stat" aria-hidden="true"><h2>1+</h2><p>YEAR EXPERIENCE</p></div>
        <div class="stat" aria-hidden="true"><h2>5+</h2><p>TECHNOLOGIES</p></div>
    </div>
</section>

<section class="section wrap" id="work">
    <div class="section-heading fade-up">
        <div><div class="kicker">MY WORK / 01—03</div><h2>Top 3 Projects.</h2></div>
        <p>A collection of websites brought to life through design, development and creativity.</p>
    </div>
    <div class="projects"><div class="projects-track"><div class="projects-group">
        <article class="project-card">
            <div class="project-preview preview-laman">
                <img src="https://instasize.com/api/image/d9c2803dc178efcd28baab264d17f028431cda1d998af99452fe3f7416a0ba04.png" alt="Laman Boutique Website Screenshot" class="laman-real-image" loading="lazy">
            </div>
            <div class="project-info">
                <div class="project-number">01 / E-COMMERCE</div><h3>Laman Boutique</h3>
                <p>A modern eastern fashion store designed to bring traditional clothing and contemporary style together through an elegant shopping experience.</p>
                <div class="project-tags"><span>WordPress</span><span>WooCommerce</span><span>Elementor</span></div>
                <a href="https://laman.boutique" target="_blank" rel="noopener noreferrer" class="project-link">Explore website <span>↗</span></a>
            </div>
        </article>
        <article class="project-card">
            <div class="project-preview preview-ghar">
                <img src="https://instasize.com/api/image/beaa50436b9d0c980a00ede5e7e0687bf918c5520046522207cf6cb4afced9e2.png" alt="GharService Website Screenshot" class="ghar-real-image" loading="lazy">
            </div>
            <div class="project-info">
                <div class="project-number">02 / SERVICES</div><h3>GharService</h3>
                <p>A home-services website focused on making everyday services easier to discover and access.</p>
                <div class="project-tags"><span>WordPress</span><span>Web Design</span><span>Responsive UI</span></div>
                <a href="https://gharservice.pk" target="_blank" rel="noopener noreferrer" class="project-link">Explore website <span>↗</span></a>
            </div>
        </article>
        <article class="project-card">
            <div class="project-preview preview-restore">
                <img src="https://instasize.com/api/image/fd981e05e6c530158f91d9ac00c4c0c2340ab92280e42dd5c58492a8e1376032.png" alt="Restore Furniture Website Screenshot" class="restore-real-image" loading="lazy">
            </div>
            <div class="project-info">
                <div class="project-number">03 / FURNITURE</div><h3>Restore Furniture</h3>
                <p>A digital presence for furniture restoration, highlighting craftsmanship, services and beautifully renewed pieces.</p>
                <div class="project-tags"><span>WordPress</span><span>Website Design</span><span>Responsive UI</span></div>
                <a href="https://restorefurniture.pk" target="_blank" rel="noopener noreferrer" class="project-link">Explore website <span>↗</span></a>
            </div>
        </article>
    </div></div></div>
</section>

<section class="about-panel wrap fade-up" id="about">
    <div class="about-visual">
        <div class="workspace-glow"></div>
        <div class="workspace">
            <div class="workspace-label"><span>●</span> CREATIVE MODE</div>
            <div class="workspace-chip">&lt; Code &amp; Coffee /&gt;</div>
            <div class="laptop">
                <div class="laptop-screen"><div class="screen-content">
                    <div class="editor-top"><div class="editor-dots"><span></span><span></span><span></span></div><div class="editor-tab">HelloWorld.java</div></div>
                    <div class="code-editor">
                        <div class="line-numbers"><span>1</span><span>2</span><span>3</span><span>4</span><span>5</span><span>6</span><span>7</span><span>8</span></div>
                        <div class="java-code"><span class="java-purple">public class</span> <span class="java-yellow">HelloWorld</span> {
  <span class="java-purple">public static void</span> <span class="java-blue">main</span>(<span class="java-blue">String</span>[] args) {
    <span class="java-blue">System</span>.out.<span class="java-green">println</span>(
      <span class="java-green">"Hello World!"</span>
    );
  }
}</div>
                    </div>
                </div></div>
                <div class="laptop-base">
                    <div class="keyboard">
                        <span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span>
                        <span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span>
                        <span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span>
                    </div>
                    <div class="trackpad"></div>
                </div>
            </div>
            <div class="coffee-mug"><div class="steam"></div><div class="steam"></div><div class="steam"></div><div class="mug-handle"></div><div class="mug-body"></div></div>
            <div class="workspace-platform"></div>
        </div>
    </div>
    <div class="about-copy">
        <div class="kicker">A LITTLE INTRODUCTION</div>
        <h2>A little about<br><span>me.</span></h2>
        <div class="about-divider"></div>
        <p>I'm a Software Engineering student with a passion for web development, programming and creative problem-solving.</p>
        <p>From building websites with WordPress to writing code in Python and C++, I enjoy exploring different technologies and bringing ideas to life.</p>
        <p>I believe every project is an opportunity to learn something new, experiment with ideas and become a better developer.</p>
        <p class="about-note">Curious mind. Creative ideas. Code-driven dreams.</p>
    </div>
</section>

<section class="experience wrap fade-up" id="experience">
    <div class="experience-intro">
        <div><div class="kicker">MY JOURNEY / WHAT I DO</div><h2>Experience & skills.</h2></div>
        <p>A little experience, a lot of curiosity and a growing collection of skills I'm excited to keep building on.</p>
    </div>
    <div class="experience-grid">
        <article class="experience-card">
            <div class="exp-top">
                <div class="exp-icon"><svg viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="14" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><path d="M3 12h18M10 12v2h4v-2"/></svg></div>
                <span class="exp-index">01 / EXPERIENCE</span>
            </div>
            <h3>WordPress Developer Intern</h3><div class="duration">3 MONTHS · INTERNSHIP</div>
            <p>Completed a 3-month internship focused on WordPress website development. Gained practical experience creating, customizing and managing websites while working with different website tools and features.</p>
            <div class="exp-tags"><span>WordPress</span><span>Elementor</span><span>WooCommerce</span><span>Website Design</span></div>
        </article>
        <article class="experience-card">
            <div class="exp-top">
                <div class="exp-icon"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 22h8M12 18v4M8 9l-2 2 2 2M16 9l2 2-2 2M13 8l-2 6"/></svg></div>
                <span class="exp-index">02 / PERSONAL PROJECT</span>
            </div>
            <h3>Personal Portfolio Website</h3><div class="duration">INDEPENDENT PROJECT · PYTHON</div>
            <p>Designed and developed my own portfolio website using Python Flask, HTML and CSS. Focused on creating a responsive layout, presenting my work and building a personal digital identity from scratch.</p>
            <div class="exp-tags"><span>Python</span><span>Flask</span><span>HTML</span><span>CSS</span><span>Responsive Design</span></div>
        </article>
    </div>

    <div class="skills-area">
        <div class="skills-heading"><h3>Tools & technologies.</h3><p>Things I work and build with.</p></div>
        <div class="skills-grid">
            <div class="skill-card"><div class="skill-icon"><svg viewBox="0 0 24 24"><path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/></svg></div><div><h4>C++</h4><small>Programming</small></div></div>
            <div class="skill-card"><div class="skill-icon"><svg viewBox="0 0 24 24"><path d="M12 3c-5 0-5 2-5 5v3h6v2H5c-3 0-3 2-3 5s1 4 5 4 5-2 5-5v-3"/><path d="M12 21c5 0 5-2 5-5v-3h-6v-2h8c3 0 3-2 3-5s-1-4-5-4-5 2-5 5v3"/><circle cx="9" cy="6" r=".7"/><circle cx="15" cy="18" r=".7"/></svg></div><div><h4>Python</h4><small>Programming</small></div></div>
            <div class="skill-card"><div class="skill-icon"><svg viewBox="0 0 24 24"><path d="M8 17h8M9 20h6M7 14c0 2 2 3 5 3s5-1 5-3"/><path d="M10 3c3 2-3 3 0 5M14 2c3 2-3 3 0 5"/><path d="M5 11c-1 1-1 2 0 3M19 11c1 1 1 2 0 3"/></svg></div><div><h4>Java</h4><small>Object-oriented programming</small></div></div>
            <div class="skill-card"><div class="skill-icon"><svg viewBox="0 0 24 24"><path d="m4 4 2 16h12l2-16H4z"/><path d="M8 8h8M8 12h7M8 16h5"/></svg></div><div><h4>HTML & CSS</h4><small>Web development</small></div></div>
            <div class="skill-card"><div class="skill-icon"><svg viewBox="0 0 24 24"><path d="M4 5h16v14H4z"/><path d="M4 9h16M8 5v4M12 13h5M8 16h4"/></svg></div><div><h4>WordPress</h4><small>Website building</small></div></div>
            <div class="skill-card"><div class="skill-icon"><svg viewBox="0 0 24 24"><path d="M6 4h12v16H6z"/><path d="M10 8v8M14 8v8"/></svg></div><div><h4>Elementor</h4><small>Page designing</small></div></div>
            <div class="skill-card"><div class="skill-icon"><svg viewBox="0 0 24 24"><path d="M3 4h18v16H3z"/><path d="M3 9h18M8 9v11M16 9v11"/><path d="M6 6.5h.01M9 6.5h.01"/></svg></div><div><h4>WooCommerce</h4><small>E-commerce</small></div></div>
            <div class="skill-card"><div class="skill-icon"><svg viewBox="0 0 24 24"><path d="M4 7h16l-1 13H5L4 7z"/><path d="M9 7a3 3 0 0 1 6 0M8 12h8"/></svg></div><div><h4>Shopify</h4><small>E-commerce platform</small></div></div>
            <div class="skill-card"><div class="skill-icon"><svg viewBox="0 0 24 24"><path d="M4 5h16v14H4z"/><path d="M8 9h8M8 13h5M8 16h3"/><path d="m15 15 2 2 4-5"/></svg></div><div><h4>Flask</h4><small>Python framework</small></div></div>
        </div>
        <p class="skills-footnote">Always learning, always experimenting — and excited to add more tools to my developer toolkit.</p>
    </div>
</section>

<footer id="contact">
    <a href="#home" class="footer-logo">M<span>.</span></a>
    <div class="footer-links">
        <a href="https://www.linkedin.com/in/momina-kashif-5a1775371" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a>
        <a href="https://www.fiverr.com/momina_kashif" target="_blank" rel="noopener noreferrer">Fiverr ↗</a>
        <a href="https://github.com/M0mina-Kashif" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
        <a href="mailto:momina.mughal.2020@gmail.com">momina.mughal.2020@gmail.com</a>
    </div>
</footer>

<script>
const glow = document.getElementById("cursorGlow");
window.addEventListener("mousemove", function(event) {
    glow.style.left = event.clientX + "px";
    glow.style.top = event.clientY + "px";
});
document.addEventListener("mouseleave", function() { glow.style.opacity = "0"; });
document.addEventListener("mouseenter", function() { glow.style.opacity = "1"; });

const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add("visible");
            observer.unobserve(entry.target);
        }
    });
}, { threshold: 0.12 });

document.querySelectorAll(".fade-up").forEach(element => { observer.observe(element); });
</script>
</body>
</html>"""


if __name__ == "__main__":
    app.run(debug=True)
