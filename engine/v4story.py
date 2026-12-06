"""Story layout in the v4 Old Money brand: certificate frame, gold coin medallions for characters, one hero number."""
import omlib
from omlib import page, render
def theme(n): globals().update(omlib.set_theme(n))
def coin(letter, name, color=None):
    c = color or GOLD
    return f"""<div style='display:flex;flex-direction:column;align-items:center;gap:10px;flex:none'>
<div style='width:150px;height:150px;border-radius:50%;background:radial-gradient(circle at 35% 30%,{c}55,{c}18 60%,transparent 70%),{DARK};border:5px solid {c};box-shadow:0 0 0 6px {DARK},0 0 0 8px {c}66;display:flex;align-items:center;justify-content:center;font-family:Lora;font-weight:700;font-size:84px;color:{c}'>{letter}</div>
<div style='font-size:22px;font-weight:800;letter-spacing:.22em;color:{c}'>{name.upper()}</div></div>"""
def line(coin_html, text, right=False):
    t = f"<div style='flex:1;font-size:38px;line-height:1.34;font-weight:500'>{text}</div>"
    return f"<div style='display:flex;align-items:center;gap:36px'>{t + coin_html if right else coin_html + t}</div>"
def hero(label, value, color, size=150):
    return f"<div><div style='font-size:26px;font-weight:800;letter-spacing:.2em;color:{color}'>{label}</div><div style='font-family:Anton;font-size:{size}px;line-height:1;color:{color}'>{value}</div></div>"
