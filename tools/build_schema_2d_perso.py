# Génère images/schema-2d-perso.svg dans le style du schéma du plot S3P2 (Arial, noir et blanc,
# réseaux distingués par le style de trait). Sans adresse IP : le site est public.
import re

PRO = 'C:/laragon/www/portfolio/images/schema-2d-pro.svg'
OUT = 'C:/laragon/www/portfolio/images/schema-2d-perso.svg'

pro = open(PRO, encoding='utf-8').read()
defs = re.search(r'<defs>.*?</defs>', pro, re.S).group(0)
imgs = re.findall(r'<image href="(data:[^"]+)"', pro)
LOGO = {'proxmox': imgs[0], 'windows': imgs[1], 'debian': imgs[3], 'xivo': imgs[12], 'cisco': imgs[17]}

o = []
def a(s): o.append(s)
def t(x, y, s, **k):
    attrs = ''.join(f' {kk.replace("_", "-")}="{v}"' for kk, v in k.items())
    a(f'<text x="{x}" y="{y}"{attrs}>{s}</text>')
def logo(name, x, y, w, h):
    a(f'<image href="{LOGO[name]}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMinYMid meet"/>')

LAN = 'stroke="#000" stroke-width="2" fill="none"'
POE = 'stroke="#000" stroke-width="2" stroke-dasharray="9 4" fill="none"'
WIFI = 'stroke="#000" stroke-width="1.6" stroke-dasharray="3 3" fill="none"'
VPN = 'stroke="#000" stroke-width="1.6" stroke-dasharray="1 3" stroke-linecap="round" fill="none"'
BCK = 'stroke="#000" stroke-width="1.8" stroke-dasharray="10 3 2 3" fill="none"'

a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 800" role="img" '
  'aria-label="Schéma réseau de mon infrastructure personnelle : Freebox, switch HPE 1920-16G, pare-feu OPNsense, '
  'switch PoE HPE 1910-8-PoE+, hyperviseur Proxmox SRV-MGT-01 et ses machines virtuelles, serveur de sauvegarde." '
  'font-family="Arial,Helvetica,sans-serif" font-size="12">')
a(defs)
a('<rect x="0" y="0" width="1100" height="800" fill="#fff"/>')

# ── Hyperviseur ──
a('<rect x="30" y="40" width="370" height="610" rx="6" fill="#f2f2f2" stroke="#000" stroke-width="1.5"/>')
logo('proxmox', 46, 50, 30, 30)
t(84, 64, 'SRV-MGT-01', font_weight='bold', font_size='15')
t(84, 80, 'Proxmox VE - HP Z420')

groups = [
    ('VM - Infrastructure', [
        ('SRV-NPM', None, 'Reverse proxy HTTPS'),
        ('SRV-MONITORING', None, 'Prometheus, Grafana'),
        ('SRV-CLAUDE', None, 'Agents, CouchDB'),
        ('SRV-N8N', None, 'Automatisations (prévue)')]),
    ('VM - Applications', [
        ('SRV-GAME', None, 'Pelican, FiveM'),
        ('SRV-FAMILIARIS', None, 'Supabase'),
        ('SRV-SCPINET', None, 'Bot Discord')]),
    ('VM - Maison', [
        ('HOME-ASSISTANT', None, 'Domotique, Zigbee'),
        ('SRV-XIVO', 'xivo', 'Téléphonie IP')]),
]
y = 98
for title, rows in groups:
    h = 30 + len(rows) * 42
    a(f'<rect x="46" y="{y}" width="338" height="{h}" fill="#fff" stroke="#000"/>')
    t(56, y + 19, title, font_weight='bold')
    for i, (name, lg, role) in enumerate(rows):
        ry = y + 28 + i * 42
        a(f'<rect x="56" y="{ry}" width="318" height="34" rx="4" fill="#fff" stroke="#000"/>')
        a(f'<use href="#srv" transform="translate(64 {ry + 6}) scale(.6)"/>')
        t(90, ry + 21, name)
        if lg:
            logo(lg, 222, ry + 8, 40, 18)
        t(364, ry + 21, role, text_anchor='end', font_size='11')
    y += h + 14
t(46, y + 14, 'Stockage :', font_weight='bold')
t(46, y + 30, 'ZFS, miroir de deux disques')

# ── Sauvegarde ──
a('<rect x="30" y="680" width="370" height="76" rx="6" fill="#f2f2f2" stroke="#000" stroke-width="1.5"/>')
logo('proxmox', 46, 694, 26, 26)
t(82, 704, 'SRV-BCKP-01', font_weight='bold', font_size='14')
t(82, 720, 'Proxmox Backup Server, machine séparée')
t(82, 740, 'Sauvegarde de toutes les VM chaque nuit', font_size='11')
a(f'<path d="M215 650v30" {BCK}/>')
t(222, 669, 'sauvegarde', font_size='11', font_style='italic')

# ── Internet, Freebox, accès distant ──
a('<path d="M915 135h130a28 28 0 0 0 4-56a38 38 0 0 0-70-20a30 30 0 0 0-50 20a28 28 0 0 0-14 56z" fill="#f5f5f5" stroke="#666" stroke-width="1.5"/>')
t(985, 108, 'Internet', text_anchor='middle', font_weight='bold')
a('<rect x="610" y="62" width="210" height="72" rx="4" fill="#e6e6e6" stroke="#000" stroke-width="1.5"/>')
t(624, 84, 'Freebox Ultra', font_weight='bold', font_size='14')
t(624, 101, 'Box opérateur, passerelle')
t(624, 117, 'Serveur VPN WireGuard')
a(f'<path d="M820 98h96" {LAN}/>')
t(842, 92, 'WAN', font_size='11')
a('<use href="#lap" transform="translate(966 190)"/>')
t(985, 234, 'Client VPN', text_anchor='middle')
t(985, 249, 'administration à distance', text_anchor='middle', font_size='11')
a(f'<path d="M985 186v-40" {VPN}/>')
t(985, 266, 'tunnel vers la Freebox', text_anchor='middle', font_size='11')

# ── Imprimante en Wi-Fi sur la Freebox ──
a('<rect x="610" y="160" width="160" height="46" rx="4" fill="#fff" stroke="#000"/>')
a('<path d="M622 172h26v10h-26zM618 182h34v14h-34zM626 196h18v4h-18z" fill="#fff" stroke="#333" stroke-width="1.3"/>')
t(662, 180, 'Imprimante HP', font_weight='bold')
t(662, 196, 'Wi-Fi de la Freebox', font_size='11')
a(f'<path d="M690 134v26" {WIFI}/>')

# ── OPNsense ──
a('<rect x="440" y="150" width="150" height="64" rx="4" fill="#fff" stroke="#000"/>')
a('<use href="#fw" transform="translate(452 162) scale(.75)"/>')
t(490, 176, 'OPNsense', font_weight='bold')
t(452, 204, 'Pare-feu (Stormshield)', font_size='11')

# ── Switch cœur HPE 1920-16G ──
a('<rect x="440" y="262" width="530" height="82" rx="3" fill="#fff" stroke="#000" stroke-width="1.5"/>')
t(452, 290, 'HPE 1920-16G', font_weight='bold', font_size='13')
t(452, 306, 'Switch cœur, 16 ports')
t(452, 322, 'supervisé en SNMP', font_size='11')
PX0, PW, PG = 600, 22, 30
used = {1, 2, 16, 17}
def port_xy(p):
    if p <= 16:
        c = (p - 1) // 2
        return PX0 + c * PG, (276 if p % 2 else 306)
    c = (p - 17) // 2
    return 862 + c * 32, (276 if p % 2 else 306)
for p in range(1, 21):
    x, yy = port_xy(p)
    a(f'<rect x="{x}" y="{yy}" width="{PW}" height="18" fill="{"#000" if p in used else "#fff"}" stroke="#000"/>')
    ty = yy - 4 if p % 2 else yy + 30
    t(x + PW / 2, ty, str(p), text_anchor='middle', font_size='10')
t(878, 352 + 4, 'SFP / combo', font_size='10')

# liaisons du switch cœur
x1, y1 = port_xy(1)
a(f'<path d="M{x1 + 11} {y1}v-30h-96v-32" {LAN}/>')
t(x1 - 60, y1 - 36, 'port 1', font_size='11')
x17, y17 = port_xy(17)
a(f'<path d="M{x17 + 11} {y17}v-158h-53" {LAN}/>')
t(x17 + 8, y17 - 44, 'port 17', font_size='11')
x2, y2 = port_xy(2)
a(f'<path d="M{x2 + 11} {y2 + 18}v40h-211" {LAN}/>')
t(x2 - 150, y2 + 52, 'port 2', font_size='11')
x16, y16 = port_xy(16)

# ── Switch PoE HPE 1910-8-PoE+ ──
a('<rect x="600" y="430" width="370" height="70" rx="3" fill="#fff" stroke="#000" stroke-width="1.5"/>')
t(612, 456, 'HPE 1910-8-PoE+', font_weight='bold', font_size='13')
t(612, 472, 'Switch PoE, 65 W')
t(612, 488, 'supervisé en SNMP', font_size='11')
poe_used = {1, 3, 4}
def poe_xy(p):
    return 760 + (p - 1) * 24, 452
for p in range(1, 9):
    x, yy = poe_xy(p)
    a(f'<rect x="{x}" y="{yy}" width="18" height="18" fill="{"#000" if p in poe_used else "#fff"}" stroke="#000"/>')
    t(x + 9, yy - 4, str(p), text_anchor='middle', font_size='10')
px1, py1 = poe_xy(1)
a(f'<path d="M{x16 + 11} {y16 + 18}v40h{px1 + 9 - (x16 + 11)}v{py1 - (y16 + 58)}" {LAN}/>')
t(x16 + 18, y16 + 50, 'port 16', font_size='11')
t(px1 + 14, py1 - 30, 'port 1', font_size='11')

# ── Équipements PoE ──
px3, py3 = poe_xy(3)
px4, py4 = poe_xy(4)
a('<rect x="800" y="580" width="170" height="78" rx="4" fill="#fff" stroke="#000"/>')
a('<use href="#ap" transform="translate(812 590)"/>')
logo('cisco', 880, 592, 70, 26)
t(812, 632, 'Borne Wi-Fi', font_weight='bold')
t(812, 648, 'Cisco WAP121', font_size='11')
a(f'<path d="M{px4 + 9} {py4 + 18}v50h{885 - (px4 + 9)}v{580 - (py4 + 68)}" {POE}/>')
t(px4 + 14, py4 + 44, 'port 4', font_size='11')
a('<rect x="600" y="580" width="170" height="78" rx="4" fill="#fff" stroke="#000"/>')
a('<path d="M614 596h40v26h-40zM620 600h20v8h-20z" fill="#fff" stroke="#333" stroke-width="1.4"/><path d="M646 600h4v18h-4z" fill="#333"/>')
t(612, 640, 'Téléphone IP', font_weight='bold')
t(612, 654, 'Yealink T57W, sur SRV-XIVO', font_size='11')
a(f'<path d="M{px3 + 9} {py3 + 18}v50h{685 - (px3 + 9)}v{580 - (py3 + 68)}" {POE}/>')
t(px3 - 50, py3 + 44, 'port 3', font_size='11')

# ── Postes en Wi-Fi ──
a('<rect x="440" y="380" width="140" height="190" rx="4" fill="#fff" stroke="#000" stroke-dasharray="4 3"/>')
t(450, 398, 'Postes en Wi-Fi', font_weight='bold')
a('<use href="#pc" transform="translate(452 412)"/>')
logo('windows', 494, 416, 18, 18)
t(452, 458, 'Onyx', font_weight='bold')
t(452, 472, 'PC de la télé', font_size='11')
a('<rect x="452" y="488" width="34" height="24" rx="2" fill="#fff" stroke="#333" stroke-width="1.5"/><rect x="455" y="491" width="28" height="18" fill="#9fc5e8"/>')
t(452, 530, 'Écran domotique', font_weight='bold')
t(452, 544, 'Raspberry Pi, kiosque', font_size='11')
t(452, 558, 'Home Assistant', font_size='11')

# ── Légende ──
a('<rect x="800" y="684" width="270" height="104" fill="#fff" stroke="#000"/>')
t(812, 702, 'Légende', font_weight='bold')
leg = [(LAN, 'LAN / WAN'), (POE, 'LAN + alimentation PoE'), (WIFI, 'Wi-Fi'), (VPN, 'VPN WireGuard'), (BCK, 'Sauvegarde')]
for i, (st, lab) in enumerate(leg):
    yy = 718 + i * 14
    a(f'<path d="M812 {yy}h40" {st}/>')
    t(862, yy + 4, lab, font_size='11')
a('<rect x="960" y="712" width="10" height="10" fill="#000"/>')
t(976, 721, 'port utilisé', font_size='11')

a('</svg>')
open(OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(o))
print('ok', sum(len(x) for x in o))
