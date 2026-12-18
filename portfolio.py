
from flask import Flask, Response
from urllib.request import Request, urlopen
from html.parser import HTMLParser
from urllib.parse import urljoin

app = Flask(__name__)

AVATAR_URL = "https://kommodo.ai/i/wuQQu8rs9C6FeJM7sJHI"


class ImageFinder(HTMLParser):
    def __init__(self):
        super().__init__()
        self.image_url = None

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "meta":
            attrs = dict(attrs)
            if attrs.get("property") == "og:image":
                self.image_url = attrs.get("content")


def fetch_image(url):
    req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    response = urlopen(req, timeout=25)
    data = response.read()
    content_type = response.headers.get("Content-Type", "")

    if content_type.lower().startswith("image/"):
        return data, content_type.split(";")[0]

    parser = ImageFinder()
    parser.feed(data.decode("utf-8", errors="ignore"))

    if not parser.image_url:
        raise ValueError("Could not find the direct image URL.")

    direct_url = urljoin(url, parser.image_url)
    req = Request(direct_url, headers={"User-Agent": "Mozilla/5.0"})
    response = urlopen(req, timeout=25)
    data = response.read()
    content_type = response.headers.get("Content-Type", "")

    if not content_type.lower().startswith("image/"):
        raise ValueError("The URL did not return an image.")

    return data, content_type.split(";")[0]


@app.route("/avatar.png")
def avatar():
    try:
        data, content_type = fetch_image(AVATAR_URL)
        return Response(data, content_type=content_type)
    except Exception as e:
        return f"Character image could not load: {e}", 404


@app.route("/")
def home():
    return r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Momina | Software Engineer</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">

<style>
:root {
    --bg: #0b0a12;
    --purple: #b99aff;
    --lavender: #ded0ff;
    --muted: #918ba2;
    --white: #f5f1ff;
    --line: rgba(201,181,255,.13);
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    background: var(--bg);
    color: var(--white);
    font-family: 'DM Sans', sans-serif;
    overflow-x: hidden;
}

body::before {
    content: "";
    position: fixed;
    inset: 0;
    z-index: -1;
    pointer-events: none;
    opacity: .13;
    background-image:
        linear-gradient(rgba(185,154,255,.08) 1px, transparent 1px),
        linear-gradient(90deg, rgba(185,154,255,.08) 1px, transparent 1px);
    background-size: 60px 60px;
    mask-image: linear-gradient(to bottom, black, transparent 85%);
}

a {
    text-decoration: none;
    color: inherit;
}

/* CURSOR GLOW */

.cursor-glow {
    position: fixed;
    width: 240px;
    height: 240px;
    border-radius: 50%;
    pointer-events: none;
    z-index: 1;
    background: radial-gradient(
        circle,
        rgba(185,154,255,.13),
        rgba(137,100,220,.05) 40%,
        transparent 70%
    );
    transform: translate(-50%, -50%);
    left: -300px;
    top: -300px;
    transition: left .08s ease-out, top .08s ease-out;
    will-change: left, top;
}

/* NAVIGATION */

nav {
    width: min(1180px, 88%);
    margin: auto;
    height: 90px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid var(--line);
    position: relative;
    z-index: 10;
}

.logo {
    font: 700 20px 'Space Grotesk', sans-serif;
    letter-spacing: -1px;
}

.logo span {
    color: var(--purple);
}

.nav-links {
    display: flex;
    align-items: center;
    gap: 35px;
}

.nav-links a {
    color: #aaa3b9;
    font-size: 12px;
    transition: .3s;
}

.nav-links a:hover {
    color: var(--lavender);
}

.nav-contact {
    border: 1px solid rgba(185,154,255,.4);
    padding: 11px 19px;
    border-radius: 4px;
    color: var(--lavender) !important;
}

.nav-contact:hover {
    background: var(--purple);
    color: #100d19 !important;
}

/* HERO */

.hero {
    width: min(1180px, 88%);
    min-height: 690px;
    margin: auto;
    display: grid;
    grid-template-columns: 1fr 1fr;
    align-items: center;
    gap: 35px;
    padding: 55px 0 75px;
    position: relative;
    z-index: 2;
}

.hero-copy {
    position: relative;
    z-index: 3;
}

.availability {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    color: #b8afc9;
    font: 10px 'DM Mono', monospace;
    letter-spacing: 1px;
    margin-bottom: 28px;
}

.status-dot {
    width: 7px;
    height: 7px;
    background: #a8d9b3;
    border-radius: 50%;
    box-shadow: 0 0 12px #a8d9b3;
}

.hero h1 {
    font: 600 clamp(45px, 6vw, 76px)/1.08 'Space Grotesk', sans-serif;
    letter-spacing: -4px;
    max-width: 620px;
}

.hero h1 span {
    color: var(--purple);
}

.hero-description {
    max-width: 430px;
    margin-top: 25px;
    color: var(--muted);
    font-size: 14px;
    line-height: 1.9;
}

.hero-actions {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-top: 35px;
    flex-wrap: wrap;
}

.primary-btn {
    padding: 14px 23px;
    background: var(--purple);
    color: #100d19;
    border: 1px solid var(--purple);
    border-radius: 4px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: .5px;
    transition: .3s;
}

.primary-btn:hover {
    background: var(--lavender);
    box-shadow: 0 0 30px rgba(185,154,255,.2);
    transform: translateY(-3px);
}

.secondary-btn {
    padding: 14px 23px;
    border: 1px solid var(--line);
    color: #d1c8e2;
    border-radius: 4px;
    font-size: 11px;
    transition: .3s;
}

.secondary-btn:hover {
    border-color: var(--purple);
    color: var(--lavender);
}

/* CHARACTER */

.visual-area {
    min-width: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    z-index: 2;
}

.workspace {
    width: 100%;
    max-width: 510px;
    height: 525px;
    background:
        radial-gradient(ellipse at 50% 45%, #28203b 0%, #151220 55%, #100e18 100%);
    border: 1px solid rgba(190,165,255,.2);
    border-radius: 8px;
    position: relative;
    overflow: hidden;
    box-shadow:
        0 30px 90px rgba(0,0,0,.35),
        inset 0 0 50px rgba(185,154,255,.035);
    isolation: isolate;
}

.workspace::before {
    content: "";
    position: absolute;
    inset: 0;
    background-image:
        linear-gradient(rgba(185,154,255,.055) 1px, transparent 1px),
        linear-gradient(90deg, rgba(185,154,255,.055) 1px, transparent 1px);
    background-size: 35px 35px;
    opacity: .6;
    mask-image: linear-gradient(to bottom, black, transparent);
}

.character-stage {
    position: absolute;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
}

.stage-glow {
    position: absolute;
    width: 280px;
    height: 280px;
    border-radius: 50%;
    background: rgba(158,120,230,.13);
    filter: blur(65px);
    pointer-events: none;
}

.character {
    position: relative;
    width: min(95%, 450px);
    z-index: 2;
}

.character img {
    display: block;
    width: 100%;
    height: auto;
    object-fit: contain;
    user-select: none;
    pointer-events: none;
    -webkit-user-drag: none;
}

/* PROJECTS */

.section {
    width: min(1180px, 88%);
    margin: auto;
    padding: 100px 0;
    position: relative;
    z-index: 2;
}

.section-heading {
    display: flex;
    justify-content: space-between;
    align-items: end;
    gap: 25px;
    margin-bottom: 48px;
}

.section-heading h2 {
    font: 600 clamp(36px, 4.5vw, 52px) 'Space Grotesk', sans-serif;
    letter-spacing: -2.5px;
}

.section-heading p {
    max-width: 320px;
    color: var(--muted);
    font-size: 12px;
    line-height: 1.8;
}

.projects {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 28px;
}

.project-card {
    position: relative;
    min-width: 0;
    padding: 14px;
    border-radius: 13px;
    background: #14111e;
    border: 1px solid rgba(185,154,255,.13);
    overflow: hidden;
    transition: transform .45s ease, border-color .45s ease,
                box-shadow .45s ease;
}

.project-card:first-child {
    grid-column: span 2;
    display: grid;
    grid-template-columns: 1.25fr .75fr;
    align-items: center;
    gap: 30px;
    padding: 18px;
}

.project-card:hover {
    transform: translateY(-8px);
    border-color: rgba(185,154,255,.5);
    box-shadow: 0 22px 60px rgba(0,0,0,.35),
                0 0 35px rgba(155,115,255,.09);
}

.project-preview {
    height: 270px;
    width: 100%;
    border-radius: 8px;
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    isolation: isolate;
}

.project-card:first-child .project-preview {
    height: 340px;
}

.preview-laman {
    background:
        radial-gradient(circle at 75% 20%, rgba(230,194,130,.23), transparent 35%),
        linear-gradient(135deg, #29221d, #09090b 75%);
}

.preview-ghar {
    background:
        radial-gradient(circle at 80% 15%, rgba(119,199,173,.2), transparent 40%),
        linear-gradient(145deg, #142a29, #101719);
}

.preview-restore {
    background:
        radial-gradient(circle at 20% 80%, rgba(196,157,119,.23), transparent 40%),
        linear-gradient(145deg, #30251f, #14100e);
}

/* Browser previews */

.browser {
    width: 86%;
    height: 78%;
    border-radius: 7px;
    background: #f8f5ef;
    box-shadow: 0 20px 55px rgba(0,0,0,.4);
    overflow: hidden;
    transform: perspective(900px) rotateY(-7deg) rotateX(3deg);
    transition: transform .6s ease;
    position: relative;
}

.project-card:hover .browser {
    transform: perspective(900px) rotateY(0) rotateX(0) scale(1.035);
}

.browser-bar {
    height: 25px;
    background: #e9e4df;
    display: flex;
    align-items: center;
    gap: 5px;
    padding: 0 10px;
}

.browser-bar i {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #b8aaa1;
}

.browser-content {
    height: calc(100% - 25px);
    position: relative;
    overflow: hidden;
}

/* LAMAN */

.laman-page {
    background: #f7f3eb;
    color: #241e19;
    padding: 16px 18px;
    height: 100%;
}

.laman-nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font: 700 10px Georgia, serif;
    letter-spacing: 2px;
    border-bottom: 1px solid #d9d0c3;
    padding-bottom: 10px;
}

.laman-nav small {
    font: 7px Arial, sans-serif;
    letter-spacing: 1px;
}

.laman-hero {
    display: grid;
    grid-template-columns: .85fr 1fr;
    height: 78%;
    align-items: center;
    gap: 8px;
}

.laman-copy strong {
    display: block;
    font: 26px/1.05 Georgia, serif;
    letter-spacing: -1px;
}

.laman-copy span {
    display: block;
    font: 7px Arial, sans-serif;
    letter-spacing: 2px;
    margin-top: 10px;
    color: #89775f;
}

.laman-copy b {
    display: inline-block;
    margin-top: 15px;
    background: #241e19;
    color: #fff;
    padding: 7px 12px;
    font: 7px Arial, sans-serif;
    letter-spacing: 1px;
}

.laman-model {
    height: 90%;
    border-radius: 48% 48% 5px 5px;
    background:
        radial-gradient(ellipse at 50% 22%, #d7b9a0 0 11%, transparent 12%),
        radial-gradient(ellipse at 50% 65%, #9a6e57 0 23%, transparent 24%),
        linear-gradient(145deg, #d7c1a7, #8e715d);
    position: relative;
    overflow: hidden;
}

.laman-model::before {
    content: "";
    position: absolute;
    width: 65%;
    height: 65%;
    left: 17%;
    bottom: -12%;
    background: linear-gradient(110deg, #e5d5c1, #9b7b60);
    border-radius: 45% 45% 0 0;
}

/* GHARSERVICE */

.ghar-page {
    height: 100%;
    background: #f3f8f5;
    color: #193a34;
    padding: 16px;
}

.ghar-nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font: 700 10px Arial, sans-serif;
}

.ghar-nav span {
    color: #27836d;
}

.ghar-hero {
    margin-top: 24px;
    display: grid;
    grid-template-columns: 1fr .9fr;
    gap: 8px;
    align-items: center;
}

.ghar-copy strong {
    font: 700 20px/1.08 Arial, sans-serif;
}

.ghar-copy p {
    font: 7px/1.5 Arial, sans-serif;
    color: #6d8980;
    margin-top: 8px;
}

.ghar-copy b {
    display: inline-block;
    background: #247b68;
    color: white;
    border-radius: 3px;
    padding: 7px 10px;
    margin-top: 10px;
    font: 7px Arial, sans-serif;
}

.ghar-house {
    height: 115px;
    border-radius: 8px;
    background: linear-gradient(145deg, #b7d9c8, #6ca28c);
    position: relative;
    overflow: hidden;
}

.ghar-house::before {
    content: "";
    position: absolute;
    width: 60px;
    height: 60px;
    background: #f1f4e9;
    transform: rotate(45deg);
    top: 30px;
    left: 22px;
    border-radius: 5px;
}

.ghar-house::after {
    content: "";
    position: absolute;
    width: 42px;
    height: 65px;
    background: #4b7869;
    bottom: -5px;
    left: 48px;
    border-radius: 20px 20px 0 0;
}

/* RESTORE FURNITURE */

.restore-page {
    height: 100%;
    background: #f2ece4;
    color: #38291f;
    padding: 16px;
}

.restore-nav {
    display: flex;
    justify-content: space-between;
    font: 700 9px Georgia, serif;
    letter-spacing: 1px;
}

.restore-hero {
    margin-top: 18px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    align-items: center;
}

.restore-copy strong {
    font: 700 20px/1.05 Georgia, serif;
}

.restore-copy p {
    color: #8d7663;
    font: 7px/1.5 Arial, sans-serif;
    margin-top: 8px;
}

.restore-furniture {
    height: 120px;
    position: relative;
    background: #d8c7b3;
    border-radius: 5px;
    overflow: hidden;
}

.chair-seat {
    position: absolute;
    width: 65px;
    height: 17px;
    background: #805d43;
    top: 52px;
    left: 22px;
    border-radius: 4px;
}

.chair-back {
    position: absolute;
    width: 13px;
    height: 60px;
    background: #9c7656;
    top: 15px;
    left: 28px;
    border-radius: 5px;
}

.chair-leg {
    position: absolute;
    width: 7px;
    height: 48px;
    background: #654a37;
    top: 65px;
    left: 32px;
    transform: rotate(5deg);
}

.chair-leg.second {
    left: 77px;
    transform: rotate(-5deg);
}

/* PROJECT ORBIT */

.preview-orbit {
    position: absolute;
    width: 190px;
    height: 190px;
    border: 1px solid rgba(255,255,255,.14);
    border-radius: 50%;
    animation: orbit 18s linear infinite;
    pointer-events: none;
}

.preview-orbit::before,
.preview-orbit::after {
    content: "";
    position: absolute;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #d4baff;
    box-shadow: 0 0 15px #b99aff;
}

.preview-orbit::before {
    top: 20px;
    left: 18px;
}

.preview-orbit::after {
    bottom: 20px;
    right: 18px;
}

@keyframes orbit {
    to { transform: rotate(360deg); }
}

/* PROJECT INFORMATION */

.project-info {
    padding: 20px 12px 12px;
    position: relative;
    z-index: 2;
}

.project-card:first-child .project-info {
    padding: 25px;
}

.project-info h3 {
    font: 600 25px 'Space Grotesk', sans-serif;
    margin-bottom: 12px;
}

.project-card:first-child .project-info h3 {
    font-size: 34px;
}

.project-info p {
    color: var(--muted);
    font-size: 12px;
    line-height: 1.9;
    max-width: 380px;
}

.project-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 19px;
}

.project-tags span {
    border: 1px solid rgba(185,154,255,.2);
    background: rgba(185,154,255,.06);
    color: #c9b9e8;
    border-radius: 30px;
    padding: 7px 11px;
    font: 9px 'DM Mono', monospace;
}

.project-link {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    margin-top: 23px;
    color: var(--lavender);
    font: 11px 'DM Mono', monospace;
    transition: .3s;
}

.project-link span {
    display: inline-grid;
    place-items: center;
    width: 27px;
    height: 27px;
    border: 1px solid rgba(185,154,255,.35);
    border-radius: 50%;
    transition: .3s;
}

.project-link:hover {
    color: white;
}

.project-link:hover span {
    background: var(--purple);
    color: #100d19;
    transform: rotate(45deg);
}

/* ABOUT */

.about-strip {
    width: min(1180px, 88%);
    margin: 20px auto 65px;
    padding: 45px;
    display: grid;
    grid-template-columns: 1fr 1.2fr;
    gap: 35px;
    align-items: center;
    background: linear-gradient(120deg, #191526, #110f19);
    border: 1px solid var(--line);
    border-radius: 6px;
    position: relative;
    z-index: 2;
}

.about-strip h2 {
    font: 600 34px 'Space Grotesk', sans-serif;
    letter-spacing: -1.5px;
}

.about-strip h2 span {
    color: var(--purple);
}

.about-strip p {
    color: var(--muted);
    font-size: 12px;
    line-height: 2;
}

/* EXPERIENCE */

.experience {
    width: min(1180px, 88%);
    margin: auto;
    padding: 35px 0 100px;
    position: relative;
    z-index: 2;
}

.experience h2 {
    font: 600 clamp(32px, 4vw, 46px) 'Space Grotesk', sans-serif;
    letter-spacing: -2px;
    margin-bottom: 35px;
}

.experience-card {
    padding: 30px;
    background: linear-gradient(145deg, #171421, #100e17);
    border: 1px solid var(--line);
    border-radius: 6px;
    transition: .3s;
}

.experience-card:hover {
    border-color: rgba(185,154,255,.4);
}

.experience-card h3 {
    font: 600 21px 'Space Grotesk', sans-serif;
    margin-bottom: 10px;
}

.experience-card .duration {
    color: var(--purple);
    font: 11px 'DM Mono', monospace;
    margin-bottom: 16px;
}

.experience-card p {
    color: var(--muted);
    font-size: 12px;
    line-height: 1.9;
}

.skills {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 22px;
}

.skills span {
    padding: 9px 14px;
    border: 1px solid rgba(185,154,255,.22);
    border-radius: 4px;
    color: var(--lavender);
    font: 10px 'DM Mono', monospace;
    transition: .3s;
}

.skills span:hover {
    background: rgba(185,154,255,.12);
    border-color: var(--purple);
}

/* FOOTER */

footer {
    border-top: 1px solid var(--line);
    padding: 35px 6%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    flex-wrap: wrap;
    position: relative;
    z-index: 2;
}

.footer-logo {
    font: 700 22px 'Space Grotesk', sans-serif;
}

.footer-logo span {
    color: var(--purple);
}

.footer-links {
    display: flex;
    align-items: center;
    gap: 28px;
    flex-wrap: wrap;
}

.footer-links a {
    color: #aaa3b9;
    font-size: 12px;
    transition: .3s;
}

.footer-links a:hover {
    color: var(--lavender);
}

/* SCROLL ANIMATION */

.fade-up {
    opacity: 0;
    transform: translateY(22px);
    transition: opacity .7s, transform .7s;
}

.fade-up.visible {
    opacity: 1;
    transform: translateY(0);
}

/* RESPONSIVE */

@media(max-width:900px) {
    .hero {
        grid-template-columns: 1fr;
        padding-top: 75px;
        gap: 50px;
    }

    .hero-copy {
        text-align: center;
    }

    .hero-description {
        margin-left: auto;
        margin-right: auto;
    }

    .hero-actions {
        justify-content: center;
    }

    .workspace {
        max-width: 550px;
    }

    .project-card:first-child {
        grid-column: span 2;
    }

    .about-strip {
        grid-template-columns: 1fr;
        gap: 20px;
    }
}

@media(max-width:600px) {
    nav {
        height: 72px;
        width: 90%;
    }

    .logo {
        font-size: 17px;
    }

    .nav-links {
        gap: 13px;
    }

    .nav-links a {
        font-size: 10px;
    }

    .nav-links a:nth-child(2) {
        display: none;
    }

    .nav-contact {
        padding: 8px 11px;
    }

    .hero {
        width: 90%;
        padding: 75px 0 55px;
        gap: 38px;
        min-height: auto;
    }

    .hero h1 {
        font-size: clamp(43px, 12vw, 61px);
        letter-spacing: -2.8px;
    }

    .hero-description {
        font-size: 12px;
        margin-top: 18px;
    }

    .workspace {
        height: 440px;
    }

    .character {
        width: min(100%, 390px);
    }

    .cursor-glow {
        width: 170px;
        height: 170px;
    }

    .section {
        width: 90%;
        padding: 70px 0;
    }

    .section-heading {
        display: block;
    }

    .section-heading p {
        margin-top: 15px;
    }

    .projects {
        grid-template-columns: 1fr;
        gap: 20px;
    }

    .project-card:first-child {
        grid-column: auto;
        display: flex;
        flex-direction: column;
        align-items: stretch;
        gap: 0;
    }

    .project-card:first-child .project-preview {
        height: 250px;
    }

    .project-preview {
        height: 235px;
    }

    .project-card:first-child .project-info {
        padding: 20px 12px 12px;
    }

    .project-card:first-child .project-info h3 {
        font-size: 25px;
    }

    .about-strip {
        width: 90%;
        margin-bottom: 45px;
        padding: 27px;
    }

    .about-strip h2 {
        font-size: 29px;
    }

    .experience {
        width: 90%;
        padding-bottom: 70px;
    }

    .experience-card {
        padding: 23px;
    }

    footer {
        padding: 28px 5%;
        flex-direction: column;
        align-items: flex-start;
    }

    .footer-links {
        flex-direction: column;
        align-items: flex-start;
        gap: 13px;
    }
}

@media(prefers-reduced-motion:reduce) {
    *, *::before, *::after {
        animation-duration: .01ms !important;
        transition-duration: .01ms !important;
        scroll-behavior: auto !important;
    }
}
</style>
</head>

<body>

<div class="cursor-glow" id="cursorGlow"></div>

<nav>
    <a href="#" class="logo">M<span>.</span></a>

    <div class="nav-links">
        <a href="#home">Home</a>
        <a href="#work">Work</a>
        <a href="#about">About</a>
        <a href="#contact" class="nav-contact">Let's talk ↗</a>
    </div>
</nav>

<main class="hero" id="home">

    <div class="hero-copy fade-up">

        <div class="availability">
            <span class="status-dot"></span>
            SOFTWARE ENGINEER · CREATIVE DEVELOPER
        </div>

        <h1>
            Turning ideas<br>
            into <span>digital</span><br>
            experiences.
        </h1>

        <p class="hero-description">
            I build thoughtful websites and digital experiences
            by combining clean code, creative design and a
            little imagination.
        </p>

        <div class="hero-actions">
            <a href="#work" class="primary-btn">EXPLORE MY WORK ↗</a>
            <a href="#about" class="secondary-btn">MORE ABOUT ME</a>
        </div>

    </div>

    <div class="visual-area fade-up">
        <div class="workspace">
            <div class="stage-glow"></div>

            <div class="character-stage">
                <div class="character">
                    <img src="/avatar.png" alt="Developer character">
                </div>
            </div>
        </div>
    </div>

</main>

<section class="section" id="work">

    <div class="section-heading fade-up">
        <h2>Things I've built.</h2>
        <p>
            A collection of websites brought to life
            through design, development and creativity.
        </p>
    </div>

    <div class="projects">

        <article class="project-card fade-up">

            <div class="project-preview preview-laman">
                <div class="preview-orbit"></div>

                <div class="browser">
                    <div class="browser-bar">
                        <i></i><i></i><i></i>
                    </div>

                    <div class="browser-content laman-page">
                        <div class="laman-nav">
                            LAMAN
                            <small>HOME &nbsp; COLLECTION &nbsp; SHOP</small>
                        </div>

                        <div class="laman-hero">
                            <div class="laman-copy">
                                <strong>Tradition,<br>reimagined.</strong>
                                <span>THE NEW EASTERN EDIT</span>
                                <b>DISCOVER MORE</b>
                            </div>
                            <div class="laman-model"></div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="project-info">
                <h3>Laman Boutique</h3>
                <p>
                    A modern eastern fashion store designed to bring
                    traditional clothing and contemporary style together
                    through an elegant shopping experience.
                </p>

                <div class="project-tags">
                    <span>WordPress</span>
                    <span>WooCommerce</span>
                    <span>Elementor</span>
                </div>

                <a href="https://laman.boutique"
                   target="_blank"
                   rel="noopener noreferrer"
                   class="project-link">
                    Explore website <span>↗</span>
                </a>
            </div>

        </article>

        <article class="project-card fade-up">

            <div class="project-preview preview-ghar">
                <div class="preview-orbit"></div>

                <div class="browser">
                    <div class="browser-bar">
                        <i></i><i></i><i></i>
                    </div>

                    <div class="browser-content ghar-page">
                        <div class="ghar-nav">
                            <span>GharService.</span>
                            <small>HOME &nbsp; SERVICES</small>
                        </div>

                        <div class="ghar-hero">
                            <div class="ghar-copy">
                                <strong>Home care,<br>made simple.</strong>
                                <p>Reliable services for every home.</p>
                                <b>GET STARTED</b>
                            </div>
                            <div class="ghar-house"></div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="project-info">
                <h3>GharService</h3>
                <p>
                    A home-services website concept focused on making
                    everyday services easier to discover and access.
                </p>

                <div class="project-tags">
                    <span>WordPress</span>
                    <span>Web Design</span>
                    <span>Responsive UI</span>
                </div>

                <a href="https://gharservice.pk"
                   target="_blank"
                   rel="noopener noreferrer"
                   class="project-link">
                    Explore website <span>↗</span>
                </a>
            </div>

        </article>

        <article class="project-card fade-up">

            <div class="project-preview preview-restore">
                <div class="preview-orbit"></div>

                <div class="browser">
                    <div class="browser-bar">
                        <i></i><i></i><i></i>
                    </div>

                    <div class="browser-content restore-page">
                        <div class="restore-nav">
                            RESTORE
                            <small>OUR WORK &nbsp; ABOUT</small>
                        </div>

                        <div class="restore-hero">
                            <div class="restore-copy">
                                <strong>Give old<br>things new life.</strong>
                                <p>Thoughtful restoration. Timeless pieces.</p>
                            </div>

                            <div class="restore-furniture">
                                <div class="chair-back"></div>
                                <div class="chair-seat"></div>
                                <div class="chair-leg"></div>
                                <div class="chair-leg second"></div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="project-info">
                <h3>Restore Furniture</h3>
                <p>
                    A digital presence for furniture restoration,
                    highlighting craftsmanship, services and
                    beautifully renewed pieces.
                </p>

                <div class="project-tags">
                    <span>WordPress</span>
                    <span>Website Design</span>
                    <span>Responsive UI</span>
                </div>

                <a href="https://restorefurniture.pk"
                   target="_blank"
                   rel="noopener noreferrer"
                   class="project-link">
                    Explore website <span>↗</span>
                </a>
            </div>

        </article>

    </div>

</section>

<section class="about-strip fade-up" id="about">

    <h2>
        A little about<br>
        <span>me.</span>
    </h2>

    <p>
        I'm a Software Engineer who enjoys learning,
        exploring new technologies and turning ideas into
        real digital experiences. I believe there is always
        something new to learn, and I'm constantly working
        to improve myself, expand my knowledge and become
        a more skilled developer.

        I enjoy combining creativity with technology and
        challenging myself to build better things with every
        project I work on.
    </p>

</section>

<section class="experience fade-up" id="experience">

    <h2>Experience & skills.</h2>

    <div class="experience-card">

        <h3>WordPress Internship</h3>

        <div class="duration">3 MONTHS · PRACTICAL EXPERIENCE</div>

        <p>
            I completed a 3-month internship in WordPress,
            where I gained practical experience in website
            development and learned how to create and manage
            websites. I also have working knowledge of Shopify
            and enjoy exploring different tools and platforms
            to improve my development skills.
        </p>

        <div class="skills">
            <span>WordPress</span>
            <span>Shopify</span>
            <span>WooCommerce</span>
            <span>Website Development</span>
            <span>Web Design</span>
        </div>

    </div>

</section>

<footer id="contact">

    <a href="#" class="footer-logo">M<span>.</span></a>

    <div class="footer-links">

        <a href="https://www.linkedin.com/in/momina-kashif-5a1775371"
           target="_blank"
           rel="noopener noreferrer">
            LinkedIn ↗
        </a>

        <a href="mailto:momina.mughal.2020@gmail.com">
            momina.mughal.2020@gmail.com
        </a>

    </div>

</footer>

<script>

// CURSOR GLOW FOLLOW

const cursorGlow = document.getElementById("cursorGlow");

window.addEventListener("mousemove", function(event) {
    cursorGlow.style.left = event.clientX + "px";
    cursorGlow.style.top = event.clientY + "px";
});

// HIDE GLOW WHEN CURSOR LEAVES THE PAGE

document.addEventListener("mouseleave", function() {
    cursorGlow.style.opacity = "0";
});

document.addEventListener("mouseenter", function() {
    cursorGlow.style.opacity = "1";
});

// SCROLL REVEAL

const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add("visible");
        }
    });
}, { threshold: 0.12 });

document.querySelectorAll(".fade-up").forEach(element => {
    observer.observe(element);
});

</script>

</body>
</html>"""


if __name__ == "__main__":
    app.run(debug=True)
