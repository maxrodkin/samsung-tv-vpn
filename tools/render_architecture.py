from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math
import argparse
parser = argparse.ArgumentParser(description="Render the project architecture in Russian or English.")
parser.add_argument("--lang", choices=("ru", "en"), default="ru")
args = parser.parse_args()
LABELS = {'ДОМАШНИЙ ПРОЕКТ / SMART TV': 'HOME PROJECT / SMART TV', 'Как мой Samsung': 'How my Samsung', 'получил IP в США': 'got a US IP address', 'Голос → AI-агент → телевизор → собственный сервер AWS': 'Voice → AI agent → TV → our own AWS server', '01  УПРАВЛЕНИЕ': '01  CONTROL', 'Мои голосовые': 'My voice and', 'и текстовые команды': 'text requests', 'Удалённый запуск': 'Remote commands', 'команд на Raspberry Pi': 'on the Raspberry Pi', 'HTTP API · порт 8080': 'HTTP API · port 8080', 'Настройка через Vetro · HTTP 8099': 'Vetro management · HTTP 8099', '02  ТЕЛЕВИЗОР И VPN': '02  TV AND VPN', 'Установлено прямо на телевизоре': 'Installed directly on the TV', 'Vetro 0.7.1 + root-агент': 'Vetro 0.7.1 + root agent', 'UID 0 · локальный SDB 26101 · 127.0.0.1': 'UID 0 · local SDB 26101 · 127.0.0.1', 'TCP: порт 20081  ·  DNS: порт 20053': 'TCP: port 20081  ·  DNS: port 20053', 'Приложение Netflix': 'Netflix app', 'Запросы и видео идут через VPN': 'Requests and video use the VPN', 'AWS / ВИРДЖИНИЯ, США': 'AWS / VIRGINIA, USA', '2 vCPU · 1 ГБ RAM · 8 ГБ': '2 vCPU · 1 GB RAM · 8 GB', 'Постоянный публичный IP': 'Static public IP', 'Доступ только с домашнего IP': 'Access from home IP only', 'Видит американский IP сервера': "Sees the server's US IP", 'ПРОВЕРЕНО НА ТЕЛЕВИЗОРЕ': 'VERIFIED ON THE TV', 'IP США · рабочие DNS и HTTPS · Grey’s Anatomy в каталоге': "US IP · DNS and HTTPS work · Grey's Anatomy listed", 'Видео: телевизор ↔ AWS ↔ Netflix.': 'Video: TV ↔ AWS ↔ Netflix.', 'Raspberry Pi и AI управляют настройкой, но не передают видеопоток.': 'Raspberry Pi and AI manage setup; they do not carry the video stream.', 'Включение и выключение: Vetro → Shards → TIZY → Connect / Disconnect': 'VPN toggle: Vetro → Shards → TIZY → Connect / Disconnect'}
def label(text): return LABELS.get(text, text) if args.lang == "en" else text
W,H,S=1600,1900,2
im=Image.new('RGB',(W*S,H*S),'#F3F5FA');d=ImageDraw.Draw(im)
navy='#16243D';muted='#617089';purple='#7358D6';teal='#087F90';orange='#E68A37';red='#E50914'
def font(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',int(n*S))
def txt(x,y,t,n=30,c=navy,b=False):d.text((x*S,y*S),label(t),font=font(n,b),fill=c)
def box(x,y,w,h,fill='white',outline=None,r=25):d.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S),radius=r*S,fill=fill,outline=outline,width=2*S)
def line(points,c,width=4):d.line([(x*S,y*S) for x,y in points],fill=c,width=width*S,joint='curve')
def arrow(points,c,width=5,both=False):
 line(points,c,width)
 def head(a,b):
  a1=math.atan2(b[1]-a[1],b[0]-a[0]); l=15
  q=[b,(b[0]-l*math.cos(a1-.55),b[1]-l*math.sin(a1-.55)),(b[0]-l*math.cos(a1+.55),b[1]-l*math.sin(a1+.55))]
  d.polygon([(int(x*S),int(y*S)) for x,y in q],fill=c)
 head(points[-2],points[-1])
 if both:head(points[1],points[0])
def pill(x,y,t,c=purple):
 t=label(t)
 f=font(24,True);w=d.textbbox((0,0),t,font=f)[2]/S+28;box(x,y,w,42,c,r=14);txt(x+14,y+5,t,24,'white',True)
# header
pill(70,60,'ДОМАШНИЙ ПРОЕКТ / SMART TV',purple)
txt(70,135,'Как мой Samsung',72,b=True)
txt(70,220,'получил IP в США',72,b=True)
txt(72,318,'Голос → AI-агент → телевизор → собственный сервер AWS',29,muted)
# management
pill(70,405,'01  УПРАВЛЕНИЕ',purple)
for x in [70,595,1120]:box(x,480,410,195)
txt(100,510,'ChatGPT',39,b=True);txt(100,568,'Мои голосовые',27,muted);txt(100,608,'и текстовые команды',27,muted)
txt(625,510,'SentinelX',39,b=True);txt(625,568,'Удалённый запуск',27,muted);txt(625,608,'команд на Raspberry Pi',25,muted)
txt(1150,505,'Raspberry Pi 4',32,b=True);txt(1150,556,'DeepSeek Harness',27,purple,True);txt(1150,598,'HTTP API · порт 8080',25,muted)
arrow([(485,574),(585,574)],purple);arrow([(1010,574),(1110,574)],purple)
txt(1100,700,'Harness ↔ DeepSeek API (HTTPS)',23,muted)
arrow([(1510,675),(1510,775),(455,775),(455,851)],purple,4)
box(535,728,515,46,'#F3F5FA',r=10);txt(550,734,'Настройка через Vetro · HTTP 8099',22,purple,True)
# main data section
pill(70,792,'02  ТЕЛЕВИЗОР И VPN',teal)
box(70,860,740,588)
txt(105,888,'Samsung Q60A · Tizen 6',36,b=True)
txt(105,944,'Установлено прямо на телевизоре',25,muted)
box(105,994,670,88,'#F0ECFB');txt(127,1010,'Vetro 0.7.1 + root-агент',29,purple,True);txt(127,1050,'UID 0 · локальный SDB 26101 · 127.0.0.1',22,muted)
box(105,1105,670,115,'#E3F3F2');txt(127,1120,'TIZY 0.4.4 + Xray',32,teal,True);txt(127,1168,'TCP: порт 20081  ·  DNS: порт 20053',25,teal)
arrow([(405,1084),(405,1100)],purple,3)
box(105,1293,670,106,'#172238');txt(135,1314,'N',47,red,True);txt(199,1313,'Приложение Netflix',31,'white',True);txt(199,1357,'Запросы и видео идут через VPN',22,'#C5D1E6')
arrow([(380,1290),(380,1225)],teal,6,True)
txt(417,1243,'TCP + DNS',22,teal,True)
# AWS right
box(970,860,560,365,'#FFF4E8')
pill(1005,889,'AWS / ВИРДЖИНИЯ, США', '#B46322')
txt(1005,953,'EC2 t4g.micro',37,b=True)
txt(1005,1008,'2 vCPU · 1 ГБ RAM · 8 ГБ',26,muted)
txt(1005,1063,'Xray · TCP 443',33,teal,True)
txt(1005,1117,'Постоянный публичный IP',25,muted)
txt(1005,1160,'Доступ только с домашнего IP',24,'#A65A23',True)
# horizontal connection small mid gap
arrow([(815,1154),(958,1154)],teal,7,True)
# label above edge
box(830,973,125,142,'#F3F5FA',r=10)
txt(838,990,'VLESS',22,teal,True);txt(832,1028,'Reality',22,teal,True);txt(836,1066,'Vision',22,teal,True)
# Netflix server
box(970,1315,560,133,'#172238');txt(1006,1335,'Netflix',37,'white',True);txt(1006,1390,'Видит американский IP сервера',24,'#C5D1E6')
arrow([(1248,1231),(1248,1306)],teal,6,True);txt(1280,1253,'HTTPS',23,teal,True)
# result and footnotes
box(70,1510,1460,135,'#E1EEE8')
txt(105,1535,'ПРОВЕРЕНО НА ТЕЛЕВИЗОРЕ',25,'#2F6B50',True)
txt(105,1582,'IP США · рабочие DNS и HTTPS · Grey’s Anatomy в каталоге',31,'#24523E',True)
txt(75,1695,'Видео: телевизор ↔ AWS ↔ Netflix.',32,teal,True)
txt(75,1749,'Raspberry Pi и AI управляют настройкой, но не передают видеопоток.',27,muted)
txt(75,1810,'Включение и выключение: Vetro → Shards → TIZY → Connect / Disconnect',23,muted)
output = Path(__file__).resolve().parents[1] / args.lang / "images" / "architecture.png"
output.parent.mkdir(parents=True, exist_ok=True)
im.resize((W,H),Image.Resampling.LANCZOS).save(output)
