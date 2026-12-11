# Génère images/schema-2d-perso.svg dans le style du schéma du plot S3P2 (Arial, noir et blanc,
# réseaux distingués par le style de trait). Sans adresse IP : le site est public.
# Câblage relevé en SNMP le 2026-12-11 (tables MAC et LLDP des deux switchs HPE).
import re, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
PRO = os.path.join(ROOT, 'images', 'schema-2d-pro.svg')
OUT = os.path.join(ROOT, 'images', 'schema-2d-perso.svg')

pro = open(PRO, encoding='utf-8').read()
defs = re.search(r'<defs>.*?</defs>', pro, re.S).group(0)
imgs = re.findall(r'<image href="(data:[^"]+)"', pro)
LOGO = {'proxmox': imgs[0], 'windows': imgs[1], 'debian': imgs[3], 'xivo': imgs[12], 'ubiquiti': imgs[13], 'cisco': imgs[17]}

W, H = 1200, 1010
o = []
def a(s): o.append(s)
def t(x, y, s, **k):
    attrs = ''.join(f' {kk.replace("_", "-")}="{v}"' for kk, v in k.items())
    a(f'<text x="{x}" y="{y}"{attrs}>{s}</text>')
def logo(name, x, y, w, h):
    a(f'<image href="{LOGO[name]}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMinYMid meet"/>')
def box(x, y, w, h, fill='#fff', dash=False, rx=4, sw=1):
    d = ' stroke-dasharray="4 3"' if dash else ''
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#000" stroke-width="{sw}"{d}/>')

TRUNK = 'stroke="#000" stroke-width="4" fill="none"'
LAN = 'stroke="#000" stroke-width="2" fill="none"'
POE = 'stroke="#000" stroke-width="2" stroke-dasharray="9 4" fill="none"'
WIFI = 'stroke="#000" stroke-width="1.6" stroke-dasharray="3 3" fill="none"'
VPN = 'stroke="#000" stroke-width="1.6" stroke-dasharray="1 3" stroke-linecap="round" fill="none"'
BCK = 'stroke="#000" stroke-width="1.8" stroke-dasharray="10 3 2 3" fill="none"'

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
  'aria-label="Schéma réseau de mon infrastructure personnelle : Freebox, pare-feu OPNsense qui route les VLAN, '
  'switch HPE 1920-16G, switch PoE HPE 1910-8-PoE+ avec trois bornes Wi-Fi, hyperviseur Proxmox SRV-MGT-01 '
  'avec ses machines virtuelles et conteneurs rangés par VLAN, serveur de sauvegarde." '
  'font-family="Arial,Helvetica,sans-serif" font-size="12">')
a(defs)
a(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>')

# ───────────── Hyperviseur : VM et conteneurs par VLAN ─────────────
groups = [
    ('Réseau maison (non tagué)', [
        ('115', 'VM', 'HOME-ASSISTANT', None, 'Domotique, Zigbee, Matter'),
        ('116', 'VM', 'SRV-XIVO', 'xivo', 'Téléphonie IP'),
        ('130', 'VM', 'SRV-DC01', 'windows', 'Active Directory, DNS'),
        ('131', 'VM', 'SRV-WAC', 'windows', 'Windows Admin Center'),
        ('124', 'CT', 'srv-dns', None, 'Filtre DNS Technitium')]),
    ('VLAN 10 - MGMT', [
        ('121', 'CT', 'srv-unifi', 'ubiquiti', 'Contrôleur UniFi'),
        ('122', 'CT', 'srv-proxy', None, 'Reverse proxy interne Caddy')]),
    ('VLAN 20 - SERVERS', [
        ('300', 'VM', 'MONITORING', None, 'Prometheus, Grafana, Loki'),
        ('110', 'VM', 'SRV-CLAUDE', None, "Agents d'automatisation"),
        ('123', 'CT', 'srv-vault', None, 'Vaultwarden'),
        ('134', 'CT', 'srv-sso', None, "Keycloak, relié à l'AD"),
        ('126', 'CT', 'srv-erp', None, 'PGI Dolibarr'),
        ('127', 'CT', 'srv-mdm', None, 'Headwind MDM'),
        ('129', 'CT', 'srv-mesh', None, 'MeshCentral'),
        ('135', 'CT', 'srv-recette', None, 'Solidgest (recette)')]),
    ('VLAN 30 - DMZ', [
        ('128', 'CT', 'srv-npm', None, 'Nginx Proxy Manager, CrowdSec'),
        ('112', 'VM', 'SRV-GAME', None, 'Pelican, serveur FiveM'),
        ('111', 'VM', 'FAMILIARIS', None, 'Application web, Supabase'),
        ('113', 'VM', 'SCPINET', None, 'Site et bot Discord'),
        ('133', 'CT', 'srv-cloud', None, 'Nextcloud (en test)'),
        ('120', 'CT', 'srv-couchdb', None, 'CouchDB, notes Obsidian')]),
    ('VLAN 66 - HONEYPOT', [
        ('125', 'CT', 'srv-honeypot', None, 'Cowrie, exposé SSH/Telnet')]),
]
PX, PW = 30, 430
RH, RS = 26, 29
y = 92
inner = []
for title, rows in groups:
    gh = 26 + len(rows) * RS + 4
    inner.append((y, gh, title, rows))
    y += gh + 10
box_h = y + 52 - 40
box(PX, 40, PW, box_h, fill='#f2f2f2', rx=6, sw=1.5)
logo('proxmox', PX + 16, 50, 30, 30)
t(PX + 54, 64, 'SRV-MGT-01', font_weight='bold', font_size='15')
t(PX + 54, 80, 'Proxmox VE - HP Z420 - pont vmbr0 compatible VLAN')
for gy, gh, title, rows in inner:
    box(PX + 14, gy, PW - 28, gh, rx=0)
    t(PX + 24, gy + 17, title, font_weight='bold')
    for i, (vid, kind, name, lg, role) in enumerate(rows):
        ry = gy + 24 + i * RS
        box(PX + 22, ry, PW - 44, RH)
        if kind == 'VM':
            a(f'<use href="#srv" transform="translate({PX + 28} {ry + 4}) scale(.5)"/>')
        else:
            a(f'<rect x="{PX + 28}" y="{ry + 7}" width="13" height="13" fill="#fff" stroke="#333"/><rect x="{PX + 31}" y="{ry + 10}" width="7" height="7" fill="#9fc5e8"/>')
        t(PX + 48, ry + 17, f'{vid} - {name}')
        t(PX + 196, ry + 17, kind, font_size='10', fill='#555')
        if lg:
            logo(lg, PX + 214, ry + 5, 34, 16)
        t(PX + PW - 30, ry + 17, role, text_anchor='end', font_size='11')
sy = 40 + box_h - 40
t(PX + 14, sy + 14, 'Stockage :', font_weight='bold')
t(PX + 90, sy + 14, 'ZFS, miroir de deux disques durs + deux SSD')
t(PX + 14, sy + 30, 'VM = machine virtuelle, CT = conteneur LXC', font_size='11')

# ───────────── Internet, Freebox, sauvegarde ─────────────
a('<path d="M1000 135h130a28 28 0 0 0 4-56a38 38 0 0 0-70-20a30 30 0 0 0-50 20a28 28 0 0 0-14 56z" fill="#f5f5f5" stroke="#666" stroke-width="1.5"/>')
t(1070, 108, 'Internet', text_anchor='middle', font_weight='bold')
box(720, 56, 210, 84, fill='#e6e6e6', sw=1.5)
t(734, 78, 'Freebox Ultra', font_weight='bold', font_size='14')
t(734, 95, 'Box opérateur, passerelle')
t(734, 111, 'du réseau maison')
t(734, 127, 'Serveur VPN WireGuard')
a(f'<path d="M930 98h70" {LAN}/>')
t(948, 92, 'WAN', font_size='11')
a('<use href="#lap" transform="translate(1106 186)"/>')
t(1125, 230, 'Client VPN', text_anchor='middle')
t(1125, 245, 'accès distant', text_anchor='middle', font_size='11')
a(f'<path d="M1125 182v-46" {VPN}/>')
box(490, 56, 200, 84, fill='#f2f2f2', rx=6, sw=1.5)
logo('proxmox', 502, 66, 24, 24)
t(532, 80, 'SRV-BCKP-01', font_weight='bold', font_size='13')
t(502, 106, 'Proxmox Backup Server', font_size='11')
t(502, 121, 'machine séparée, sur la Freebox', font_size='11')
t(502, 134, 'toutes les VM, chaque nuit', font_size='10')
a(f'<path d="M690 98h30" {LAN}/>')
a(f'<path d="M460 120h30" {BCK}/>')
t(463, 113, 'sauv.', font_size='10', font_style='italic')
box(720, 168, 160, 46)
a('<path d="M732 180h26v10h-26zM728 190h34v14h-34zM736 204h18v4h-18z" fill="#fff" stroke="#333" stroke-width="1.3"/>')
t(772, 188, 'Imprimante HP', font_weight='bold')
t(772, 204, 'Wi-Fi de la Freebox', font_size='11')
a(f'<path d="M800 140v28" {WIFI}/>')

# ───────────── OPNsense ─────────────
box(490, 250, 260, 92)
a('<use href="#fw" transform="translate(502 262) scale(.75)"/>')
t(540, 276, 'OPNsense', font_weight='bold', font_size='14')
t(502, 300, 'Pare-feu (boîtier Stormshield SN710)', font_size='11')
t(502, 315, 'Route et filtre les VLAN 10, 20, 30 et 66', font_size='11')
t(502, 330, 'WAN = réseau maison, LAN = trunk', font_size='11')

# ───────────── Switch cœur HPE 1920-16G ─────────────
SWY = 400
box(490, SWY, 680, 86, rx=3, sw=1.5)
t(502, SWY + 26, 'HPE 1920-16G', font_weight='bold', font_size='13')
t(502, SWY + 42, 'Switch cœur, 16 ports gigabit')
t(502, SWY + 58, 'supervisé en SNMP', font_size='11')
PX0, PG = 780, 30
used = {1, 2, 3, 9, 10, 16, 17}
def port_xy(p):
    if p <= 16:
        c = (p - 1) // 2
        return PX0 + c * PG, (SWY + 16 if p % 2 else SWY + 46)
    c = (p - 17) // 2
    return 1050 + c * 32, (SWY + 16 if p % 2 else SWY + 46)
for p in range(1, 21):
    x, yy = port_xy(p)
    a(f'<rect x="{x}" y="{yy}" width="22" height="18" fill="{"#000" if p in used else "#fff"}" stroke="#000"/>')
    t(x + 11, yy - 4 if p % 2 else yy + 30, str(p), text_anchor='middle', font_size='10')
t(1046, SWY + 96, 'SFP / combo', font_size='10')

def top(p): x, yy = port_xy(p); return x + 11, yy
def bot(p): x, yy = port_xy(p); return x + 11, yy + 18
x, yy = top(1); a(f'<path d="M{x} {yy}v-{yy - 342}" {LAN}/>'); t(x - 8, 366, 'port 1', text_anchor='end', font_size='11'); t(x - 8, 380, 'WAN', text_anchor='end', font_size='10')
x, yy = top(3); a(f'<path d="M{x} {yy}v-28h-80v-{yy - 28 - 342}" {TRUNK}/>'); t(x + 8, 366, 'port 3', font_size='11'); t(x + 8, 380, 'trunk VLAN', font_size='10')
x, yy = top(17); a(f'<path d="M{x} {yy}v-{yy - 120}h-{x - 930}" {LAN}/>'); t(x + 8, 300, 'port 17', font_size='11')
box(900, 262, 120, 80)
a('<use href="#pc" transform="translate(910 270)"/>')
logo('windows', 952, 274, 18, 18)
t(910, 318, 'Onyx', font_weight='bold')
t(910, 333, 'PC de la télé', font_size='11')
x, yy = top(9); a(f'<path d="M{x} {yy}v-{yy - 342}" {LAN}/>'); t(x + 6, 380, 'port 9', font_size='11')
x, yy = bot(2); a(f'<path d="M{x} {yy}v30h-{x - (PX + PW)}" {TRUNK}/>'); t(x - 160, yy + 46, 'port 2 - trunk (maison + VLAN)', font_size='11')
box(490, 560, 130, 62)
a('<use href="#pc" transform="translate(500 568)"/>')
t(542, 584, 'PC admin', font_weight='bold')
t(542, 600, 'poste fixe', font_size='11')
x, yy = bot(10); a(f'<path d="M{x} {yy}v46h-{x - 555}v{560 - yy - 46}" {LAN}/>'); t(x + 6, yy + 40, 'port 10', font_size='11')

# ───────────── Switch PoE HPE 1910-8-PoE+ ─────────────
PY = 640
box(660, PY, 510, 70, rx=3, sw=1.5)
t(672, PY + 26, 'HPE 1910-8-PoE+', font_weight='bold', font_size='13')
t(672, PY + 42, 'Switch PoE, 65 W')
t(672, PY + 58, 'supervisé en SNMP', font_size='11')
poe_used = {3, 4, 5, 6, 9}
def poe_xy(p):
    if p <= 8: return 860 + (p - 1) * 26, PY + 26
    return 1080 + (p - 9) * 30, PY + 26
for p in range(1, 11):
    x, yy = poe_xy(p)
    a(f'<rect x="{x}" y="{yy}" width="20" height="18" fill="{"#000" if p in poe_used else "#fff"}" stroke="#000"/>')
    t(x + 10, yy - 4, str(p), text_anchor='middle', font_size='10')
t(1070, PY + 62, 'gigabit', font_size='10')
x16, y16 = bot(16)
px9, py9 = poe_xy(9)
a(f'<path d="M{x16} {y16}v24h{px9 + 10 - x16}v{py9 - y16 - 24}" {LAN}/>')
t(x16 + 6, y16 + 40, 'port 16', font_size='11')
t(px9 + 16, PY - 8, 'port 9', font_size='11')

DY = 800
dev = [
    (3, 'Téléphone IP', 'Yealink T57W', None, 660),
    (4, 'Borne Wi-Fi', 'Cisco WAP121', 'cisco', 790),
    (5, 'Borne Wi-Fi', 'UniFi U7 Lite', 'ubiquiti', 920),
    (6, 'Borne Wi-Fi', 'UniFi U7 Lite 2', 'ubiquiti', 1050),
]
bends = {3: 742, 4: 756, 5: 770, 6: 770}
for p, name, model, lg, bx in dev:
    box(bx, DY, 120, 78)
    if p == 3:
        a(f'<path d="M{bx + 12} {DY + 12}h40v24h-40zM{bx + 18} {DY + 16}h20v8h-20z" fill="#fff" stroke="#333" stroke-width="1.4"/><path d="M{bx + 44} {DY + 16}h4v16h-4z" fill="#333"/>')
    else:
        a(f'<use href="#ap" transform="translate({bx + 8} {DY + 6})"/>')
    if lg:
        logo(lg, bx + 58, DY + 12, 52, 20)
    t(bx + 10, DY + 56, name, font_weight='bold')
    t(bx + 10, DY + 71, model, font_size='11')
    x, yy = poe_xy(p)
    sx, sy0 = x + 10, yy + 18
    cx = bx + 60
    a(f'<path d="M{sx} {sy0}v{bends[p] - sy0}h{cx - sx}v{DY - bends[p]}" {POE}/>')
    t(cx + 4, DY - 8, f'port {p}', font_size='10')

box(490, 800, 150, 78, dash=True)
t(500, 818, 'En Wi-Fi', font_weight='bold')
t(500, 836, 'Écran domotique', font_size='11')
t(500, 850, '(Raspberry Pi, kiosque', font_size='11')
t(500, 864, 'Home Assistant)', font_size='11')

# ───────────── Plan des réseaux + légende ─────────────
LY = 905
box(490, LY, 360, 96, rx=0)
t(500, LY + 18, 'Plan des réseaux', font_weight='bold')
vl = [('Maison', 'non tagué, box'), ('VLAN 10', 'MGMT, admin'), ('VLAN 20', 'SERVERS, internes'),
      ('VLAN 30', 'DMZ, publiés'), ('VLAN 66', 'HONEYPOT, isolé'), ('VLAN 40', 'usage à définir')]
for i, (k, v) in enumerate(vl):
    cx = 500 + (i % 2) * 180
    cy = LY + 38 + (i // 2) * 20
    t(cx, cy, k, font_weight='bold', font_size='11')
    t(cx + 52, cy, v, font_size='10')
box(870, LY, 300, 96, rx=0)
t(880, LY + 18, 'Légende', font_weight='bold')
leg = [(TRUNK, 'Trunk 802.1Q (VLAN)'), (LAN, 'LAN / WAN'), (POE, 'LAN + PoE'), (WIFI, 'Wi-Fi'), (VPN, 'VPN'), (BCK, 'Sauvegarde')]
for i, (st, lab) in enumerate(leg):
    cx = 880 + (i // 3) * 175
    cy = LY + 36 + (i % 3) * 18
    a(f'<path d="M{cx} {cy}h34" {st}/>')
    t(cx + 40, cy + 4, lab, font_size='11')
a(f'<rect x="1030" y="{LY + 84}" width="9" height="9" fill="#000"/>')
t(1044, LY + 92, 'port utilisé', font_size='10')

a('</svg>')
open(OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(o))
print('ok', OUT, 'hauteur boîte Proxmox', box_h)
