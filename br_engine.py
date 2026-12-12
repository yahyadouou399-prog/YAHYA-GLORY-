import sys, asyncio, httpx, random, json, socket, struct, time, os, uuid, threading
import itertools, secrets, traceback, base64, collections, math
import requests, hmac, string, hashlib
from datetime import datetime
from typing import Dict, List, Optional, Tuple, Any
if sys.platform == 'win32':
    try:
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
            sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
else:
    try:
        import resource
        _soft_fd, _hard_fd = resource.getrlimit(resource.RLIMIT_NOFILE)
        _target_fd = min(65535, _hard_fd) if _hard_fd and _hard_fd > 0 else 65535
        if _soft_fd < _target_fd:
            resource.setrlimit(resource.RLIMIT_NOFILE, (_target_fd, _hard_fd))
    except Exception:
        pass
    try:
        import uvloop
        uvloop.install()
    except Exception:
        pass
import warnings
warnings.filterwarnings('ignore')
try:
    import urllib3
    urllib3.disable_warnings()
except Exception:
    pass
from google_play_scraper import app as play_scraper
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from protobuf_decoder.protobuf_decoder import Parser
from message_ids import MESSAGE_ID_TO_NAME
try:
    import JXETeam_pb2 as JXE_XT
    import JXEFF_pb2 as JXE_X
except ImportError:
    import JXE_XT
    import JXE_X
import thunderFF_pb2
try:
    import reqClan_pb2
    _CLAN_PB_AVAILABLE = True
except Exception:
    _CLAN_PB_AVAILABLE = False

class _StubState:

    def __init__(self):
        self.accounts = {}
        self.account_workers = {}
        self.account_credentials = {}
        self.refresh_callbacks = {}
        self.auth_to_game_id = {}
        self.game_to_auth_id = {}
        self.logs = []

    def log(self, *a, **k):
        pass

    def register_account(self, **k):
        pass

    def update_status(self, *a, **k):
        pass

    def update_exp(self, *a, **k):
        pass

    def increment_match(self, *a, **k):
        pass

    def increment_match_started(self, *a, **k):
        pass

    def is_paused(self, *a):
        return False

    def toggle_pause(self, *a):
        return False

    def register_writer(self, *a, **k):
        pass

    def unregister_writer(self, *a, **k):
        pass

    def close_writers_for_account(self, *a, **k):
        pass
bot_state = _StubState()

def set_bot_state(state):
    global bot_state
    bot_state = state

async def start_web_dashboard(*a, **k):
    return None
HEX_KEY = '2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3'
API_KEY = HEX_KEY.encode()
REGION_LANG = {'ME': 'ar', 'IND': 'hi', 'ID': 'id', 'VN': 'vi', 'TH': 'th', 'BD': 'bn', 'PK': 'ur', 'TW': 'zh', 'RU': 'ru', 'SAC': 'es', 'BR': 'pt', 'NA': 'pt', 'SG': 'pt', 'US': 'pt'}
WEB_HOST = '0.0.0.0'
WEB_PORT = 20333
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ACCOUNTS_FILE = os.path.join(CURRENT_DIR, 'accounts.json')
TOKEN_CACHE_FILE = os.path.join(CURRENT_DIR, 'token_cache.json')
DEVICES_FILE = os.path.join(CURRENT_DIR, 'devices.json')
CLAN_STATE_FILE = os.path.join(CURRENT_DIR, 'clan_state.json')
HOMOR_ROLES_FILE = os.path.join(CURRENT_DIR, 'homor_roles_state.json')
_homor_file_lock = threading.Lock()
ENABLE_HOMOR_EQUIP = True
ENABLE_USE_ACTIVE_SKILL = True
ENABLE_ANTI_AFK_FIRE = True
SKILL_HOMOR = 5506
CMD_USE_ACTIVE_SKILL = 248
CMD_STOP_ACTIVE_SKILL = 249
ACTIVE_SKILL_SLOT = 1
ACTIVE_SKILL_INTERVAL = 30.0
ACTIVE_SKILL_JITTER = 2.0
ACTIVE_SKILL_START_DELAY = 2.0
HOMER_TRIGGER_DIST = 6500.0
GLORY_FILE = os.path.join(CURRENT_DIR, 'glory.json')
TEAMS_DIR = os.path.join(CURRENT_DIR, 'teams')
TOKEN_CACHE_TTL = 21600
START_MATCH_INTERVAL = 0.35
NEW_MATCH_DELAY = 0.5
MAX_CONCURRENT_MATCHES = 300
MAX_MATCH_DURATION = 1500
MATCH_IDLE_TIMEOUT = 120.0
SAFE_GAP_MIN = 0.5
SAFE_GAP_MAX = 1.0
MATCHES_BEFORE_REST = 0
REST_AFTER_5_MATCHES_MIN = 45.0
REST_AFTER_5_MATCHES_MAX = 60.0
EXP_REFRESH_INTERVAL = 30.0
EXP_REFRESH_AFTER_MATCH_DELAY = 4.0
MAX_CONSECUTIVE_PARSE_FAILURES = 5
NON_MATCH_RECONNECT_DELAY = 0.1
BR_MODE_ID = 15
BR_MAP_ID = 1
ANTI_AFK_MIN_INTERVAL = 1.8
ANTI_AFK_MAX_INTERVAL = 3.5
MATCH_SEARCH_TIMEOUT = 90
MATCH_WATCHDOG_CHECK = 10.0
REGION_ROTATION_LIST = ['ID', 'SG', 'TH', 'MY', 'VN', 'PH']
REGION_ROTATE_EVERY_N = 2
MAX_SEARCH_ATTEMPTS = 15
SAFE_PLAY_MODE = True
BYPASS_TIMING_JITTER = True
BYPASS_PACKET_JITTER = True
BYPASS_HELLO_DELAY = True
BYPASS_KA_JITTER = True
ENABLE_SPEED_MOVEMENT = True
MOVEMENT_SPEED_MIN = 0.96
MOVEMENT_SPEED_MAX = 1.02
MOVEMENT_PATTERN = 'circle'
MOVEMENT_TICK_MS = 100
MOVEMENT_RADIUS = 180
MOVEMENT_UPDATE_SPEED_EVERY = 4.0
PLAYER_STATE_MAP = {'idle': 0, 'walk': 1, 'run': 1, 'sprint': 1, 'jump': 2, 'crouch': 3, 'prone': 4}
MOVE_STATE_MAP = {'idle': 0, 'walk': 1, 'run': 2, 'sprint': 3, 'jump': 4, 'crouch': 1, 'prone': 1}
MOVEMENT_STATE_IDLE_CHANCE = 0.1
MOVEMENT_STATE_WALK_CHANCE = 0.28
MOVEMENT_STATE_RUN_CHANCE = 0.32
MOVEMENT_STATE_SPRINT_CHANCE = 0.1
MOVEMENT_STATE_JUMP_CHANCE = 0.08
MOVEMENT_STATE_CROUCH_CHANCE = 0.06
MOVEMENT_STATE_PRONE_CHANCE = 0.06
ENABLE_HTTP_PING = True
PING_INTERVAL = 20.0
PING_TIMEOUT = 8.0
PING_URL = 'https://loginbp.ppmainecoonghj.com/Ping'
PING_REAL_IP = '103.109.214.211'
FALLBACK_UID = ''
FALLBACK_PASSWORD = ''
TEAM_MODE = True
TEAM_SIZE = 4
TEAM_BOTS = 4
USER_GAME_UID = ''
CLAN_ID = ''
AUTO_JOIN_CLAN = False
TEAM_PEER_WAIT_TIMEOUT = 10.0
TEAM_CREATE_WAIT = 0.2
TEAM_INVITE_CYCLE_WAIT = 0.2
TEAM_INVITE_MAX_TIME = 30.0
TEAM_HEARTBEAT_INTERVAL = 0.8
TEAM_IDLE_ITERS_TEAM = 340
TEAM_MEMBER_START_DELAY = 0.15
TEAM_FINAL_WAIT = 0.1
TEAM_READY_DELAY = 0.1
_accept_friend_request = True
DEBUG_TEAM_PACKETS = False


def bypass_jitter(base, spread=0.35):
    if not (SAFE_PLAY_MODE and BYPASS_TIMING_JITTER):
        return base
    return max(0.02, base + random.uniform(-spread, spread))

def bypass_packet_jitter(base, spread_ratio=0.35):
    if not (SAFE_PLAY_MODE and BYPASS_PACKET_JITTER):
        return base
    return max(0.05, base + random.uniform(-base * spread_ratio, base * spread_ratio))

def bypass_hello_delay():
    if not (SAFE_PLAY_MODE and BYPASS_HELLO_DELAY):
        return 0.0
    return random.uniform(0.005, 0.02)

def bypass_ka_jitter(base=3.0):
    if not (SAFE_PLAY_MODE and BYPASS_KA_JITTER):
        return base
    return max(2.0, base + random.uniform(-0.5, 0.8))

def bypass_human_reconnect_delay(attempt):
    if not (SAFE_PLAY_MODE and BYPASS_TIMING_JITTER):
        return min(attempt * 0.15, 0.5)
    return max(0.05, min(attempt * 0.15, 0.5) + random.uniform(-0.04, 0.08))
GEN_uVer = '2018.4.12f1'
GEN_GameVer = '1.132.21'
GEN_ReleaseVer = 'OB55'
GEN_UaUnity = f'UnityPlayer/{GEN_uVer} (UnityWebRequest/1.0, libcurl/8.5.0-DEV)'
GEN_Hkey = '2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3'
GEN_Akey = GEN_Hkey.encode()
GEN_COOKIE_POOL = [
    'datadome=y23Z3X17pgkMHEt5zY8dqxC6BIf7WJMgC0RXNbqifHT7t9zajKe_hegFb1Ie9_7JixXpz7FRGVodOn~mWPk_NrqIIhUOXDYqKOahzoRQcyEy77GWEMcdA9_MqPJeM5qv',
    'datadome=oYpIhVco_RFvLHe_T9KFd5wuY0gcQuNfrlt4rHJY5QOkwv4TGt8gPMK32MbHuBdzJyfXnXlfzNZT_2tHr2kys8AMYT2~T71QP1S78_7Pdx4JLOXdSrflPT6cOX2vsyJh',
]
GEN_DEVICES = ['SM-S918B', 'SM-S908B', 'SM-S928B', 'SM-S921B', 'SM-S911B', 'OnePlus 11', 'Pixel 7 Pro', 'iQOO 11']
GEN_SUPERSCRIPT_MAP = {'0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹'}
GEN_GgreBlob = bytes.fromhex(
    '4747524501010100620200001052aa0d669c6a368f08338060d2ee0690053af84a41edcd3558556ec10f24f4'
    '6c93ac64ca41a16732c46a2cb071246a79b8929032f9e1b6f4ef331bd53cabf29b09b97349a46e9863c0314e'
    '1a0d80819fef8aabf03876b3d037db354a7ccb5c1bce96411fb3753f6f50e44c69c4ed617fa30efb8ffc0517'
    'ff2f636739be1f304d999cfd6fd48bf69454199794c3dc88f55a4bdbd66534d5a061359cdfd1fb680cd37918'
    'df9fdb3cf7d80067b0a3506c90063cf62b2ccec11e23913a2fd7c4ef091331967bb518a5ad1e551146b90821'
    'be800883abadde39d6c80a5d798611466c748f075481806c5842ce45e6bd4e3368ec08fe2ec41ceb880cd862'
    '49eb71693f79f0bccf9e590c3fae12519fe08c7a1905d0927690109e0df28574bb14847225db1a59230e6662'
    'ed7730e15ff9a6c815cb41b420edeada735a4b03e181037c37c2c850257311df2f07b0a56e759372cbd0268e'
    '3f13a292ee4373e38ab5096e0342a5e0d7fec6da2bbc265d74baadd2b24ee4f74862f82c21d6694bac53f8ce'
    '80312a30068a6276a641c19b11d0305c6fe2f531ac7de578b29f543697f5c73663e6f23aa15277b6122dcd4d'
    '4171e38f9ac0b173f39c58416a16c5c1f4a35acd065ce78f449cf538a249339e763272d458e4ed86c976591a'
    '9c066b3a37111e44091eb6b5a795249f3e5145db022a6055f2cc675936391312f688f89627845df222a91156'
    '555225be36f9714a0ba50246d0f003bda3c9c1292ab73b4f79635ddd023218eda93a302d79e023404c143965'
    '44a930b98ed54771aca7fec10d095587685b473e81a9619764fad9256529dcd6e911f4f4629612287d4ee3ec'
    '5389f6ec4ec020b0e2aac017232a9197be9e46239ce690fe5d4872b2e98e651510c971667f3aca8b59f3e9d5'
    '0e43'
)
GEN_NAME_PREFIX = 'glory_'

def _gen_veraddr():
    r = httpx.get('https://version.ggwhitehawk.com/live/ver.php', params={'version': '1.132.21', 'lang': 'bn', 'device': 'android', 'channel': 'android', 'appstore': 'googleplay', 'region': 'BD', 'whitelist_version': '1.3.0', 'whitelist_sp_version': '1.0.0'}, timeout=15, verify=False)
    d = r.json()
    Ob = d['remote_version']
    Ver = d['latest_release_version']
    LoginBp = d['server_url'].replace('https://', '').replace('http://', '').rstrip('/')
    return (Ver, Ob, LoginBp)

def _gen_ua(region='BD'):
    lang = REGION_LANG.get(str(region or 'BD').upper(), 'bn')
    return f"GarenaMSDK/4.0.44({random.choice(GEN_DEVICES)} ;Android {random.choice(['11','12','13','14'])};{lang};{region};app 2.127.1 2019118047;)"

def _gen_name():
    digits = ''.join(random.choices(string.digits, k=2))
    return GEN_NAME_PREFIX + ''.join(GEN_SUPERSCRIPT_MAP[d] for d in digits)

def _gen_pwd():
    return 'FF-WAR_' + ''.join(random.choices(string.ascii_letters + string.digits, k=8))

def _gen_sig(payload):
    return hmac.new(GEN_Akey, payload.encode(), hashlib.sha256).hexdigest()

def _gen_reg(app_ver):
    Pwd = _gen_pwd()
    Url = 'https://100067.connect.garena.com/api/v2/oauth/guest:register'
    Text = '{"app_id":100067,"client_type":2,"password":"%s","source":2}' % Pwd
    Sig = _gen_sig(Text)
    Hdr = {'User-Agent': _gen_ua('BD'), 'Authorization': f'Signature {Sig}', 'Cookie': random.choice(GEN_COOKIE_POOL), 'Accept': 'application/json', 'Content-Type': 'application/json; charset=utf-8', 'Host': '100067.connect.garena.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    r = requests.post(Url, headers=Hdr, data=Text, verify=False, timeout=20)
    j = r.json()
    if 'data' in j and 'uid' in j['data']:
        return (j['data']['uid'], Pwd, Sig)
    raise Exception(f'Reg failed: {j}')

def _gen_accs(uid, pwd, app_ver):
    hx = '0123456789abcdef'
    device_id = '02-' + ''.join(random.choice(hx) for _ in range(8)) + '-' + ''.join(random.choice(hx) for _ in range(4)) + '-' + ''.join(random.choice(hx) for _ in range(4)) + '-' + ''.join(random.choice(hx) for _ in range(4)) + '-' + ''.join(random.choice(hx) for _ in range(12))
    Url = 'https://100067.connect.garena.com/api/v2/oauth/guest/token:grant'
    payload = '{"client_id":100067,"client_secret":"%s","client_type":2,"device_id":"%s","password":"%s","response_type":"token","uid":%s}' % (GEN_Hkey, device_id, pwd, uid)
    Hdr = {'User-Agent': _gen_ua('BD'), 'Authorization': f'Signature {_gen_sig(payload)}', 'Cookie': random.choice(GEN_COOKIE_POOL), 'Accept': 'application/json', 'Content-Type': 'application/json; charset=utf-8', 'Host': '100067.connect.garena.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    r = requests.post(Url, headers=Hdr, data=payload, verify=False, timeout=20)
    j = r.json()
    if 'data' in j and 'access_token' in j['data']:
        return (j['data']['access_token'], j['data']['open_id'])
    raise Exception(f'Token grant failed: {j}')

def _gen_crvr(n):
    if n < 0: return b''
    H = []
    while True:
        S = n & 127
        n >>= 7
        if n: S |= 128
        H.append(S)
        if not n: break
    return bytes(H)

def _gen_f_vint(f, v): return _gen_crvr(f << 3 | 0) + _gen_crvr(v)
def _gen_f_str(f, s):
    enc = s.encode() if isinstance(s, str) else s
    return _gen_crvr(f << 3 | 2) + _gen_crvr(len(enc)) + enc
def _gen_f_bytes(f, b): return _gen_crvr(f << 3 | 2) + _gen_crvr(len(b)) + b

def _gen_enaes(hex_data):
    key = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
    iv = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
    return AES.new(key, AES.MODE_CBC, iv).encrypt(pad(bytes.fromhex(hex_data), AES.block_size)).hex()

def _gen_encode_open_id(open_id):
    ks = [48, 48, 48, 50, 48, 49, 55, 48, 48, 48, 48, 48, 50, 48, 49, 55, 48, 48, 48, 48, 48, 50, 48, 49, 55, 48, 48, 48, 48, 48, 50, 48]
    return ''.join((chr(ord(c) ^ ks[i % len(ks)]) for i, c in enumerate(open_id))).encode('latin1')

def _gen_majreg(nick, access_tok, open_id, pwd, host, ob):
    Url = f'https://{host}/MajorRegister'
    fields = {1: nick, 2: access_tok, 3: open_id, 5: 102000007, 6: 4, 7: 1, 13: 1, 14: _gen_encode_open_id(open_id), 15: 'bn', 16: 1, 22: GEN_GgreBlob}
    body = b''
    for k, v in fields.items():
        if isinstance(v, int): body += _gen_f_vint(k, v)
        elif isinstance(v, bytes): body += _gen_f_bytes(k, v)
        else: body += _gen_f_str(k, v)
    Payload = bytes.fromhex(_gen_enaes(body.hex()))
    Hdr = {'User-Agent': _gen_ua('BD'), 'Accept': '*/*', 'Accept-Encoding': 'deflate, gzip', 'Authorization': f'Bearer {access_tok}', 'X-GA': 'v1 1', 'X-GA-SV': '1789535859', 'ReleaseVersion': GEN_ReleaseVer, 'Content-Type': 'application/octet-stream', 'X-Unity-Version': GEN_uVer, 'Host': host, 'Connection': 'Keep-Alive'}
    return requests.post(Url, headers=Hdr, data=Payload, verify=False, timeout=20)

def _gen_save_account(uid, pwd):
    filename = ACCOUNTS_FILE
    accounts = []
    if os.path.exists(filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, list): accounts = data
        except Exception:
            accounts = []
    for acc in accounts:
        if str(acc.get('uid')) == str(uid): return
    accounts.append({'uid': str(uid), 'password': str(pwd)})
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(accounts, f, indent=2)
    except Exception as e:
        print(f'  Save error: {e}')

def _gen_one_account(ver, ob, host):
    Uid, Pwd, Sig = _gen_reg(ver)
    AccessTok, OpenId = _gen_accs(Uid, Pwd, ver)
    sfx = ''.join(random.choices(string.ascii_lowercase + string.digits, k=4))
    candidates = [_gen_name(), f'BZ_{sfx}', f'BZ{sfx}']
    reg_ok = False
    Nick = candidates[-1]
    for cand in candidates:
        Resp = _gen_majreg(cand, AccessTok, OpenId, Pwd, host, ob)
        if Resp.status_code == 200:
            Nick = cand
            reg_ok = True
            break
        try: err_txt = Resp.text[:100]
        except Exception: err_txt = '<no body>'
        if 'DIRTY' not in err_txt.upper():
            break
    return (Uid, Pwd, Nick, reg_ok)

async def auto_generate_accounts(count=4):
    print_info(f'GEN: {count} accounts (bz_reg)')
    loop = asyncio.get_running_loop()
    try:
        Ver, Ob, Host = await loop.run_in_executor(None, _gen_veraddr)
    except Exception as e:
        print_error(f'version config fail: {e}')
        return 0
    saved = 0
    for i in range(count):
        try:
            Uid, Pwd, Nick, reg_ok = await loop.run_in_executor(None, _gen_one_account, Ver, Ob, Host)
        except Exception as e:
            print_error(f'[{i + 1}/{count}] err: {e}')
            continue
        acc = await process_account_uid_pass(str(Uid), str(Pwd))
        if acc:
            saved += 1
            _gen_save_account(str(Uid), str(Pwd))
        else:
            print_error(f'[{i + 1}/{count}] login fail')
    print_success(f'GEN done: {saved}/{count} saved')
    return saved
_FILE_WRITE_LOCK = threading.Lock()
_IS_LOW_CORE_ENV = (os.cpu_count() or 2) <= 2 or os.path.exists('/data/data/com.termux')

def _atomic_write_json_sync(path: str, payload_str: str) -> None:
    with _FILE_WRITE_LOCK:
        try:
            tmp = path + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as f:
                f.write(payload_str)
            os.replace(tmp, path)
        except Exception:
            pass

def _bg_write_json(path: str, data: Any, indent=None, default=None) -> None:
    try:
        if indent is not None:
            s = json.dumps(data, indent=indent, default=default)
        else:
            s = json.dumps(data, separators=(',', ':'), default=default)
        threading.Thread(target=_atomic_write_json_sync, args=(path, s), daemon=True).start()
    except Exception:
        pass

def _load_glory() -> int:
    try:
        with open(GLORY_FILE, 'r', encoding='utf-8') as f:
            return int(json.load(f).get('glory', 0))
    except Exception:
        return 0

def _save_glory(n: int) -> None:
    _bg_write_json(GLORY_FILE, {'glory': n, 'updated_at': datetime.now().isoformat()})
GLORY_COUNT = _load_glory()
_glory_lock = asyncio.Lock()

async def add_glory(n: int=1) -> int:
    global GLORY_COUNT
    async with _glory_lock:
        GLORY_COUNT = GLORY_COUNT + n
        _save_glory(GLORY_COUNT)
        total = GLORY_COUNT
    print_success(f'GLORY +{n} => TOTAL: {total}')
    return total
_DEVICES_MEMORY_CACHE: Dict[str, dict] = {}
_DEVICES_CACHE_LOADED = False

def _load_devices_cache_once():
    global _DEVICES_MEMORY_CACHE, _DEVICES_CACHE_LOADED
    if _DEVICES_CACHE_LOADED:
        return
    if os.path.exists(DEVICES_FILE):
        try:
            with open(DEVICES_FILE, 'r', encoding='utf-8') as f:
                d = json.load(f)
                if isinstance(d, dict):
                    _DEVICES_MEMORY_CACHE = d
        except Exception:
            _DEVICES_MEMORY_CACHE = {}
    _DEVICES_CACHE_LOADED = True

def get_device_for_account(account_identifier):
    _load_devices_cache_once()
    key = str(account_identifier)
    if key in _DEVICES_MEMORY_CACHE and isinstance(_DEVICES_MEMORY_CACHE[key], dict):
        return _DEVICES_MEMORY_CACHE[key]
    dev_list = [('Samsung', 'SM-E135F', 'Mali-G52', 'Android OS 14 / API-34', 1672, 750, '338', 3702, 'ARMv7 VFPv3 NEON | 2002 | 8'), ('Samsung', 'SM-G998B', 'Adreno (TM) 660', 'Android OS 12 / API-31', 2400, 1080, '400', 5602, 'ARM64 FP ASIMD AES | 2840 | 8'), ('Xiaomi', '2201122G', 'Adreno (TM) 730', 'Android OS 13 / API-33', 2400, 1080, '400', 6144, 'ARM64 FP ASIMD AES | 3000 | 8'), ('Realme', 'RMX3700', 'Mali-G710', 'Android OS 14 / API-34', 2412, 1080, '394', 5800, 'ARM64 FP ASIMD AES | 2850 | 8'), ('OnePlus', 'CPH2451', 'Adreno (TM) 740', 'Android OS 13 / API-33', 2340, 1080, '410', 6400, 'ARM64 FP ASIMD AES | 3100 | 8'), ('Vivo', 'V2203', 'Mali-G710', 'Android OS 12 / API-31', 2376, 1080, '398', 5500, 'ARM64 FP ASIMD AES | 2800 | 8'), ('Poco', 'M2102J20SG', 'Adreno (TM) 660', 'Android OS 13 / API-33', 2400, 1080, '395', 5602, 'ARM64 FP ASIMD AES | 2960 | 8')]
    brand, model, gpu, os_ver, sw, sh, dpi, mem, proc = random.choice(dev_list)
    dev = {'unique_device_id': f'Google|{uuid.uuid4()}', 'brand': brand, 'model': model, 'gpu_renderer': gpu, 'system_software': os_ver, 'screen_width': sw, 'screen_height': sh, 'screen_dpi': dpi, 'memory': mem, 'processor_details': proc, 'client_ip': random.choice([f'103.{random.randint(4, 15)}.{random.randint(0, 255)}.{random.randint(1, 254)}', f'27.{random.randint(123, 147)}.{random.randint(0, 255)}.{random.randint(1, 254)}', f'202.{random.randint(134, 140)}.{random.randint(0, 255)}.{random.randint(1, 254)}', f'110.{random.randint(232, 235)}.{random.randint(0, 255)}.{random.randint(1, 254)}'])}
    _DEVICES_MEMORY_CACHE[key] = dev
    _bg_write_json(DEVICES_FILE, dict(_DEVICES_MEMORY_CACHE), indent=2)
    return dev
_DNS_CACHE: Dict[str, Tuple[str, float]] = {}
_DNS_CACHE_TTL = 300.0

def _make_ipv4_http_client() -> httpx.AsyncClient:
    lim = httpx.Limits(max_connections=150, max_keepalive_connections=60)
    try:
        tr = httpx.AsyncHTTPTransport(verify=False, local_address='0.0.0.0', retries=1)
        return httpx.AsyncClient(verify=False, timeout=10.0, limits=lim, transport=tr)
    except Exception:
        return httpx.AsyncClient(verify=False, timeout=10.0, limits=lim)
client = _make_ipv4_http_client()

async def resolve_host_cloudflare(hostname, fallback_tcp: bool=False):
    if not hostname:
        return hostname
    h = str(hostname).strip()
    parts = h.split('.')
    if len(parts) == 4 and all((p.isdigit() and 0 <= int(p) <= 255 for p in parts)):
        return h
    now = time.time()
    cached = _DNS_CACHE.get(h)
    if cached and now < cached[1]:
        return cached[0]
    try:
        loop = asyncio.get_running_loop()
        info = await asyncio.wait_for(loop.getaddrinfo(h, None, family=socket.AF_INET), timeout=2.0)
        if info:
            ip = info[0][4][0]
            _DNS_CACHE[h] = (ip, now + _DNS_CACHE_TTL)
            return ip
    except Exception:
        pass
    for doh_url, doh_hdrs in ((f'https://1.1.1.1/dns-query?name={h}&type=A', {'accept': 'application/dns-json', 'Host': 'cloudflare-dns.com'}), (f'https://8.8.8.8/resolve?name={h}&type=A', {'accept': 'application/json'})):
        try:
            r = await client.get(doh_url, headers=doh_hdrs, timeout=2.5)
            if r.status_code == 200:
                answers = r.json().get('Answer') or []
                ips = [a['data'] for a in answers if a.get('type') == 1 and a.get('data')]
                if ips:
                    ip = ips[0]
                    _DNS_CACHE[h] = (ip, now + _DNS_CACHE_TTL)
                    return ip
        except Exception:
            pass
    return '202.81.106.94' if fallback_tcp else h

def optimize_tcp_socket(sock):
    try:
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 65536)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 65536)
    except Exception:
        pass

def optimize_udp_socket(sock):
    try:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 262144)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 262144)
    except Exception:
        pass
headers = {'User-Agent': 'UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)', 'Accept': '*/*', 'Accept-Encoding': 'deflate, gzip', 'Content-Type': 'application/x-www-form-urlencoded', 'X-Unity-Version': '2018.4.12f1', 'X-GA-SV': '1791861029', 'X-GA': 'v1 1', 'ReleaseVersion': 'OB55'}
AES_KEY = b'Yg&tc%DEuh6%Zc^8'
AES_IV = b'6oyZDr22E3ychjM%'
CRC7_TABLE = bytes([0, 9, 18, 27, 36, 45, 54, 63, 72, 65, 90, 83, 108, 101, 126, 119, 25, 16, 11, 2, 61, 52, 47, 38, 81, 88, 67, 74, 117, 124, 103, 110, 50, 59, 32, 41, 22, 31, 4, 13, 122, 115, 104, 97, 94, 87, 76, 69, 43, 34, 57, 48, 15, 6, 29, 20, 99, 106, 113, 120, 71, 78, 85, 92, 100, 109, 118, 127, 64, 73, 82, 91, 44, 37, 62, 55, 8, 1, 26, 19, 125, 116, 111, 102, 89, 80, 75, 66, 53, 60, 39, 46, 17, 24, 3, 10, 86, 95, 68, 77, 114, 123, 96, 105, 30, 23, 12, 5, 58, 51, 40, 33, 79, 70, 93, 84, 107, 98, 121, 112, 7, 14, 21, 28, 35, 42, 49, 56, 65, 72, 83, 90, 101, 108, 119, 126, 9, 0, 27, 18, 45, 36, 63, 54, 88, 81, 74, 67, 124, 117, 110, 103, 16, 25, 2, 11, 52, 61, 38, 47, 115, 122, 97, 104, 87, 94, 69, 76, 59, 50, 41, 32, 31, 22, 13, 4, 106, 99, 120, 113, 78, 71, 92, 85, 34, 43, 48, 57, 6, 15, 20, 29, 37, 44, 55, 62, 1, 8, 19, 26, 109, 100, 127, 118, 73, 64, 91, 82, 60, 53, 46, 39, 24, 17, 10, 3, 116, 125, 102, 111, 80, 89, 66, 75, 23, 30, 5, 12, 51, 58, 33, 40, 95, 86, 77, 68, 123, 114, 105, 96, 14, 7, 28, 21, 42, 35, 56, 49, 70, 79, 84, 93, 98, 107, 112, 121])
_DELTA = 2654435769
_ROUNDS = 16
_FIELD_SIZES = {0: 1, 1: 2, 2: 2, 3: 1, 4: 2}
_FIELD_NAMES = {0: 'sendOption', 1: 'cmd', 2: 'orderId', 3: 'flags', 4: 'length'}

class Colors:
    GREEN = '\x1b[92m'
    FAIL = '\x1b[91m'
    WARNING = '\x1b[93m'
    CYAN = '\x1b[96m'
    MAGENTA = '\x1b[95m'
    WHITE = '\x1b[97m'
    HEADER = '\x1b[95m'
    ENDC = '\x1b[0m'
    RESET = '\x1b[0m'

def _pb(tag, t, color=Colors.WHITE):
    try:
        if not isinstance(bot_state, _StubState):
            return
        t_str = datetime.now().strftime('%H:%M:%S')
        print(f'{color}[{t_str}] [glory{tag}] {t}{Colors.RESET}', flush=True)
    except Exception:
        pass

def print_colored(t, c=Colors.WHITE):
    _pb('', t, c)
    try:
        bot_state.log(t, 'info')
    except Exception:
        pass

def print_success(t):
    _pb(' ✓', t, Colors.GREEN)
    try:
        bot_state.log(t, 'success')
    except Exception:
        pass

def print_error(t):
    _pb(' ✗', t, Colors.FAIL)
    try:
        bot_state.log(t, 'error')
    except Exception:
        pass

def print_warning(t):
    _pb(' !', t, Colors.WARNING)
    try:
        bot_state.log(t, 'warning')
    except Exception:
        pass

def print_info(t):
    _pb(' i', t, Colors.CYAN)
    try:
        bot_state.log(t, 'info')
    except Exception:
        pass

def get_proto_field(d, key, default=None):
    if not d or not isinstance(d, dict):
        return default
    if key in d:
        v = d[key].get('data')
        return v if v is not None else default
    if str(key) in d:
        v = d[str(key)].get('data')
        return v if v is not None else default
    return default
_match_counters: Dict[str, int] = {}
_match_counter_lock = asyncio.Lock()
_active_match_tasks: Dict[str, set] = {}
_clan_file_lock = threading.Lock()

def register_match_task(uid: Any, task: asyncio.Task):
    k = str(uid)
    s = _active_match_tasks.setdefault(k, set())
    s.add(task)

    def _done(_t):
        try:
            _active_match_tasks.get(k, set()).discard(_t)
        except Exception:
            pass
    task.add_done_callback(_done)

def cancel_matches_for_uid(uid: Any):
    k = str(uid)
    tasks = list(_active_match_tasks.pop(k, set()))
    for t in tasks:
        if t and (not t.done()):
            try:
                t.cancel()
            except Exception:
                pass

async def _inc_match(uid):
    async with _match_counter_lock:
        _match_counters[uid] = _match_counters.get(uid, 0) + 1
        return _match_counters[uid]

async def _dec_match(uid):
    async with _match_counter_lock:
        if uid in _match_counters and _match_counters[uid] > 0:
            _match_counters[uid] -= 1
        return _match_counters.get(uid, 0)

async def _get_match_count(uid):
    async with _match_counter_lock:
        return _match_counters.get(uid, 0)

async def _get_total_match_count():
    async with _match_counter_lock:
        return sum(_match_counters.values())

def _new_team_state():
    return {'peers': {}, 'known_uids': set(), 'fixed_leader': None, 'leader_uid': None, 'team_code': None, 'pk_code': None, 'searching': False, 'search_started_at': None, 'epoch': 0, 'consecutive_search_timeouts': 0, 'members': set(), 'confirmed_members': set(), 'last_accept': {}, 'ready_event': None, 'members_lock': asyncio.Lock(), 'lock': asyncio.Lock()}

async def _trigger_squad_restart(ts: dict, reason: str='Squad restart'):
    async with ts['lock']:
        ts['epoch'] = int(ts.get('epoch', 0)) + 1
        ts['searching'] = False
        ts['search_started_at'] = None
        ts['team_code'] = None
        ts['pk_code'] = None
        ts['last_accept'] = {}
        if ts.get('fixed_leader'):
            ts['leader_uid'] = ts['fixed_leader']
        ev = ts.get('ready_event')
        if ev is not None:
            ev.set()
    await _team_member_reset(keep_leader=False, ts=ts)
    print_warning(f"[SQUAD] {reason} (cycle #{ts['epoch']})")
_team_state = _new_team_state()
_team_states: Dict[str, dict] = {'default': _team_state}

def _get_team_state(group_id: Optional[str]=None) -> dict:
    gid = str(group_id or 'default')
    if gid not in _team_states:
        _team_states[gid] = _new_team_state()
    return _team_states[gid]

async def _team_member_join(uid, ts=None, confirmed: bool=False):
    ts = ts or _team_state
    uid = str(uid)
    async with ts['members_lock']:
        before = len(ts['members'])
        ts['members'].add(uid)
        if confirmed:
            ts.setdefault('confirmed_members', set()).add(uid)
        after = len(ts['members'])
    if after != before:
        print_success(f'[TEAM]  In team ({after}/{TEAM_SIZE}) | joined: {uid}')
        if after >= TEAM_SIZE:
            ev = ts.get('ready_event')
            if ev is not None:
                ev.set()
        try:
            for p_uid in list(ts['peers'].keys()):
                role = 'LEADER' if ts['leader_uid'] == p_uid else 'MEMBER'
                joined = p_uid in ts['members']
                tag = f'IN_TEAM ({after}/{TEAM_SIZE}) [{role}]' if joined else f'JOINING ({after}/{TEAM_SIZE}) [{role}]'
                bot_state.update_status(p_uid, tag, await _get_match_count(p_uid))
        except Exception:
            pass
    return after

async def _team_member_leave(uid, ts=None):
    ts = ts or _team_state
    async with ts['members_lock']:
        ts['members'].discard(str(uid))
        ts.setdefault('confirmed_members', set()).discard(str(uid))

async def _team_member_count(ts=None):
    ts = ts or _team_state
    async with ts['members_lock']:
        return len(ts['members'])

async def _team_member_reset(keep_leader=True, ts=None):
    ts = ts or _team_state
    async with ts['members_lock']:
        ts['members'].clear()
        ts.setdefault('confirmed_members', set()).clear()
        if keep_leader and ts['leader_uid']:
            ts['members'].add(ts['leader_uid'])
            ts['confirmed_members'].add(ts['leader_uid'])
_token_cache_memo = {}
_token_cache_memo_time = 0.0
_TOKEN_CACHE_MEMO_TTL = 60.0

def _json_serializer(obj):
    if isinstance(obj, (bytes, bytearray)):
        return {'__bytes_hex__': bytes(obj).hex()}
    raise TypeError(f'not serializable: {type(obj)}')

def _json_deserializer(obj):
    if isinstance(obj, dict):
        if '__bytes_hex__' in obj and len(obj) == 1:
            try:
                return bytes.fromhex(obj['__bytes_hex__'])
            except Exception:
                return b''
        return {k: _json_deserializer(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_json_deserializer(x) for x in obj]
    return obj

def _load_token_cache():
    global _token_cache_memo, _token_cache_memo_time
    now = time.time()
    if _token_cache_memo and now - _token_cache_memo_time < _TOKEN_CACHE_MEMO_TTL:
        return _token_cache_memo
    if not os.path.exists(TOKEN_CACHE_FILE):
        return {}
    try:
        with open(TOKEN_CACHE_FILE, 'r', encoding='utf-8') as f:
            content = f.read().strip()
        if not content:
            return {}
        data = json.loads(content)
        if not isinstance(data, dict):
            raise ValueError('root must be dict')
        parsed = _json_deserializer(data)
        _token_cache_memo = parsed
        _token_cache_memo_time = now
        return parsed
    except Exception as e:
        print_error(f'Token cache corrupt -> delete: {e}')
        try:
            os.remove(TOKEN_CACHE_FILE)
        except Exception:
            pass
        return {}

def _save_token_cache(cache):
    global _token_cache_memo, _token_cache_memo_time
    try:
        snap = dict(cache)
        _token_cache_memo = snap
        _token_cache_memo_time = time.time()
        payload = json.dumps(snap, separators=(',', ':'), default=_json_serializer)
        threading.Thread(target=_atomic_write_json_sync, args=(TOKEN_CACHE_FILE, payload), daemon=True).start()
    except Exception as e:
        print_error(f'Cache save: {e}')

def cache_get(uid):
    cache = _load_token_cache()
    e = cache.get(str(uid))
    if e:
        ca = float(e.get('cached_at') or 0)
        if not e.get('token') or (ca > 0 and time.time() - ca > TOKEN_CACHE_TTL):
            cache_invalidate(uid)
            e = None
    if not e:
        if os.path.exists(ACCOUNTS_FILE):
            try:
                with open(ACCOUNTS_FILE, 'r', encoding='utf-8') as f:
                    accs = json.load(f)
                    for a in accs:
                        if str(a.get('uid')) == str(uid):
                            jwt = a.get('jwt_token') or a.get('token')
                            if jwt:
                                e = {'account_id': int(a.get('account_id') or uid), 'nickname': a.get('nickname') or a.get('name') or f'JXE_{str(uid)[-4:]}', 'region': a.get('region', 'BD'), 'level': int(a.get('level', 2) or 2), 'exp': int(a.get('exp', 48) or 48), 'likes': 0, 'token': jwt, 'server_time': int(a.get('server_time') or time.time()), 'aes_ak': bytes.fromhex(a['aes_ak']) if a.get('aes_ak') and isinstance(a['aes_ak'], str) else a.get('aes_ak') or AES_KEY, 'iv_i': bytes.fromhex(a['iv_i']) if a.get('iv_i') and isinstance(a['iv_i'], str) else a.get('iv_i') or AES_IV, 'functional_addrs': a.get('functional_addrs') or '202.81.106.94:39699', 'informational_addrs': a.get('informational_addrs') or '202.81.106.13:39801', 'release_version': 'OB55', 'client_version': '1.132.21', 'server_url': a.get('server_url') or 'https://clientbp.ppmainecoonghj.com', 'login_host': a.get('server_url') or 'https://clientbp.ppmainecoonghj.com', 'login_payload_data': b'', 'auth_type': 'guest', 'auth_uid': str(uid), 'auth_password': a.get('password', ''), 'access_token': a.get('access_token', ''), 'cached_at': time.time()}
                                cache[str(uid)] = e
                                break
            except Exception:
                pass
        if not e and os.path.exists(TEAMS_DIR):
            try:
                for tf in os.listdir(TEAMS_DIR):
                    if tf.startswith('group_') and tf.endswith('.json'):
                        try:
                            with open(os.path.join(TEAMS_DIR, tf), 'r', encoding='utf-8') as tfp:
                                tdata = json.load(tfp)
                                if time.time() - float(tdata.get('created_at') or 0) > TOKEN_CACHE_TTL:
                                    continue
                                for a in tdata.get('accounts', []):
                                    if str(a.get('uid')) == str(uid):
                                        jwt = a.get('jwt_token') or a.get('token')
                                        if jwt:
                                            e = {'account_id': int(a.get('account_id') or uid), 'nickname': a.get('nickname') or a.get('name') or f'JXE_{str(uid)[-4:]}', 'region': tdata.get('region', 'BD'), 'level': int(a.get('level', 2) or 2), 'exp': int(a.get('exp', 48) or 48), 'likes': 0, 'token': jwt, 'server_time': int(a.get('server_time') or time.time()), 'aes_ak': bytes.fromhex(a['aes_ak']) if a.get('aes_ak') and isinstance(a['aes_ak'], str) else a.get('aes_ak') or AES_KEY, 'iv_i': bytes.fromhex(a['iv_i']) if a.get('iv_i') and isinstance(a['iv_i'], str) else a.get('iv_i') or AES_IV, 'functional_addrs': a.get('functional_addrs') or '202.81.106.94:39699', 'informational_addrs': a.get('informational_addrs') or '202.81.106.13:39801', 'release_version': 'OB55', 'client_version': '1.132.21', 'server_url': a.get('server_url') or 'https://clientbp.ppmainecoonghj.com', 'login_host': a.get('server_url') or 'https://clientbp.ppmainecoonghj.com', 'login_payload_data': b'', 'auth_type': 'guest', 'auth_uid': str(uid), 'auth_password': a.get('password', ''), 'access_token': a.get('access_token', ''), 'cached_at': time.time()}
                                            cache[str(uid)] = e
                                            break
                                if e:
                                    break
                        except Exception:
                            pass
            except Exception:
                pass
    if not e or not e.get('token'):
        return None
    _reg_c = str(e.get('region') or 'BD').upper()
    _srv_c = str(e.get('server_url') or '')
    _faddr_c = str(e.get('functional_addrs') or '')
    if _reg_c == 'IND' and ('client.ind.freefiremobile.com' in _srv_c or not _faddr_c or _faddr_c == '202.81.106.94:39699'):
        cache_invalidate(uid)
        return None
    e['server_url'] = _normalize_server_url(e.get('server_url'), _reg_c)
    e['login_host'] = _normalize_server_url(e.get('login_host') or e['server_url'], _reg_c)
    if str(e.get('account_id', '')).isdigit():
        e['account_id'] = int(e['account_id'])
    if not isinstance(e.get('login_payload_data'), (bytes, bytearray)):
        if isinstance(e.get('login_payload_data'), str):
            try:
                e['login_payload_data'] = bytes.fromhex(e['login_payload_data'])
            except Exception:
                e['login_payload_data'] = b''
        else:
            e['login_payload_data'] = b''
    if not e.get('functional_addrs'):
        e['functional_addrs'] = '202.81.106.94:39699'
    if isinstance(e.get('aes_ak'), str) and e['aes_ak']:
        try:
            e['aes_ak'] = bytes.fromhex(e['aes_ak'])
        except Exception:
            e['aes_ak'] = AES_KEY
    elif isinstance(e.get('aes_ak'), dict) and '__bytes_hex__' in e['aes_ak']:
        try:
            e['aes_ak'] = bytes.fromhex(e['aes_ak']['__bytes_hex__'])
        except Exception:
            e['aes_ak'] = AES_KEY
    elif not isinstance(e.get('aes_ak'), (bytes, bytearray)):
        e['aes_ak'] = AES_KEY
    if isinstance(e.get('iv_i'), str) and e['iv_i']:
        try:
            e['iv_i'] = bytes.fromhex(e['iv_i'])
        except Exception:
            e['iv_i'] = AES_IV
    elif isinstance(e.get('iv_i'), dict) and '__bytes_hex__' in e['iv_i']:
        try:
            e['iv_i'] = bytes.fromhex(e['iv_i']['__bytes_hex__'])
        except Exception:
            e['iv_i'] = AES_IV
    elif not isinstance(e.get('iv_i'), (bytes, bytearray)):
        e['iv_i'] = AES_IV
    return e

def cache_set(uid, data):
    cache = _load_token_cache()
    e = dict(data)
    jitter = random.uniform(-TOKEN_CACHE_TTL * 0.2, TOKEN_CACHE_TTL * 0.2)
    e['cached_at'] = time.time() + jitter
    cache[str(uid)] = e
    _save_token_cache(cache)
    if DEBUG_TEAM_PACKETS:
        print_success(f'[CACHE] Saved UID {uid}')

def cache_invalidate(uid):
    cache = _load_token_cache()
    if str(uid) in cache:
        del cache[str(uid)]
        _save_token_cache(cache)

def _update_cache_profile(data, level, exp):
    try:
        keys = []
        if data.get('auth_uid'):
            keys.append(str(data['auth_uid']))
        if data.get('auth_token'):
            keys.append(f"tok_{data['auth_token'][:20]}")
        if not keys:
            return
        cache = _load_token_cache()
        ch = False
        for k in keys:
            if k in cache and isinstance(cache[k], dict):
                cache[k]['level'] = level
                cache[k]['exp'] = exp
                ch = True
        if ch:
            _save_token_cache(cache)
    except Exception:
        pass

async def aes_encrypt(payload, key, iv):
    return AES.new(key, AES.MODE_CBC, iv).encrypt(pad(payload, AES.block_size))

async def get_playstore_version():
    loop = asyncio.get_event_loop()
    res = await loop.run_in_executor(None, lambda: play_scraper('com.dts.freefireth', lang='hi', country='id'))
    return res.get('version')
_VER_CACHE: Dict[str, Tuple[Tuple, float]] = {}
_VER_CACHE_LOCK = asyncio.Lock()
_VERCFG_SIGN_CACHE: Dict[str, str] = {}
_APP_VER_CACHE: Dict[str, Tuple[str, float]] = {}
DEFAULT_VERCFG_SIGN = 'c8e41b7a93f02d56e1a94c7b8203f5d1'

def version_config_invalidate():
    _VER_CACHE.clear()
    print_warning('[VERSION] Cache invalidated')

async def _get_app_version_async(reg: str) -> str:
    now = time.time()
    cached = _APP_VER_CACHE.get(reg)
    if cached and now - cached[1] < 21600.0:
        return cached[0]
    prof = _get_region_profile(reg)
    try:
        ver = await asyncio.wait_for(asyncio.to_thread(get_app_version, reg), timeout=2.5)
        ver = ver or prof['default_client_version']
    except Exception:
        ver = prof['default_client_version']
    _APP_VER_CACHE[reg] = (ver, now)
    return ver

async def version_config(region='ID'):
    reg = str(region or 'BD').upper()
    now = time.time()
    if reg in _VER_CACHE and now - _VER_CACHE[reg][1] < 7200.0:
        return _VER_CACHE[reg][0]
    async with _VER_CACHE_LOCK:
        if reg in _VER_CACHE and time.time() - _VER_CACHE[reg][1] < 7200.0:
            return _VER_CACHE[reg][0]
        app_version = await _get_app_version_async(reg)
        lang = REGION_LANG.get(reg, 'en')
        url = f'https://version.ggwhitehawk.com/live/ver.php?version={app_version}&lang={lang}&device=android&channel=android&appstore=googleplay&region={reg}&whitelist_version=1.3.0&whitelist_sp_version=1.0.0'
        try:
            r = await client.get(url)
            r.raise_for_status()
            d = r.json()
            su = d.get('server_url')
            rv = d.get('remote_version')
            lr = d.get('latest_release_version')
            gops = [u.strip() for u in d.get('gop_url', '').split(';') if u.strip()]
            gop_1 = gops[0] if gops else 'https://ffmconnect.ppmainecoonghj.com'
            if d.get('vercfg_sign'):
                _VERCFG_SIGN_CACHE[reg] = str(d['vercfg_sign'])
            if su:
                res = (lr or 'OB55', rv or '1.132.21', su, gop_1, app_version)
                _VER_CACHE[reg] = (res, time.time())
                return res
        except Exception as e:
            print_error(f'[VERCONFIG] {e}')
        fallback = ('OB55', '1.132.21', 'https://loginbp.ppmainecoonghj.com/', 'https://ffmconnect.ppmainecoonghj.com', app_version or '1.132.21')
        _VER_CACHE[reg] = (fallback, time.time())
        return fallback

async def get_access_token(uid, password):
    url = 'https://100067.connect.garena.com/oauth/guest/token/grant'
    hdrs = {'Host': '100067.connect.garena.com', 'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 12; SM-G998B Build/SP1A.210812.016)', 'Content-Type': 'application/x-www-form-urlencoded', 'Accept-Encoding': 'gzip, deflate, br', 'Connection': 'close'}
    data = {'uid': str(uid), 'password': password, 'response_type': 'token', 'client_type': '2', 'client_secret': HEX_KEY, 'client_id': '100067'}
    _BAN_CODES = {1013, 1014, 1015, 10013, 10014, 10015, 4026531857}
    _BAN_WORDS = ('ban', 'suspend', 'frozen', 'freeze', 'terminated', 'blocked', 'disabled', 'restricted')
    for attempt in range(5):
        try:
            r = await client.post(url, headers=hdrs, data=data)
            if r.status_code == 403:
                print_error(f'[BANNED] Account {uid} HTTP 403')
                return 'BANNED'
            if r.status_code == 200:
                j = r.json()
                oid = j.get('open_id')
                at = j.get('access_token')
                pf = j.get('platform', 4)
                if oid and at:
                    return (oid, at, pf)
                ec = j.get('error_code') or j.get('code') or j.get('errno')
                em = str(j.get('error_message') or j.get('msg') or '').lower()
                if ec in _BAN_CODES or any((w in em for w in _BAN_WORDS)):
                    print_error(f'[BANNED] Account {uid} banned/suspended (code={ec})')
                    return 'BANNED'
            if r.status_code == 429:
                await asyncio.sleep(2.0 * (attempt + 1) + random.uniform(0.5, 1.5))
                continue
        except Exception:
            pass
        await asyncio.sleep(random.uniform(0.3, 0.8))
    return None

async def parse_results(parsed):
    out = {}
    for r in parsed:
        fd = {'wire_type': r.wire_type}
        if r.wire_type in ('varint', 'string', 'bytes'):
            fd['data'] = r.data
        elif r.wire_type == 'length_delimited':
            fd['data'] = await parse_results(r.data.results)
        out[r.field] = fd
    return out

async def decode_protobuf(data):
    parsed = Parser().parse(data)
    return json.dumps(await parse_results(parsed))

def _manual_dict_to_pb(d):
    if not isinstance(d, dict):
        return d
    out = {}
    for k, v in d.items():
        if isinstance(v, dict):
            out[str(k)] = {'wire_type': 'length_delimited', 'data': _manual_dict_to_pb(v)}
        elif isinstance(v, int):
            out[str(k)] = {'wire_type': 'varint', 'data': v}
        else:
            out[str(k)] = {'wire_type': 'string', 'data': v}
    return out

def decode_protobuf_dict_safe(data):
    try:
        if isinstance(data, (bytes, bytearray, memoryview)):
            raw = bytes(data)
            hex_s = raw.hex()
        else:
            hex_s = str(data)
            raw = bytes.fromhex(hex_s)
        man = _decode_proto_manual(raw)
        if man:
            return _manual_dict_to_pb(man)
        parsed = Parser().parse(hex_s)
        return _recursive_dict(parsed)
    except Exception:
        try:
            hex_s = data.hex() if isinstance(data, (bytes, bytearray, memoryview)) else str(data)
            parsed = Parser().parse(hex_s)
            return _recursive_dict(parsed)
        except Exception:
            return {}

def _recursive_dict(results):
    out = {}
    for r in results:
        fd = {'wire_type': r.wire_type}
        if r.wire_type in ('varint', 'string', 'bytes'):
            fd['data'] = r.data
        elif r.wire_type == 'length_delimited':
            if hasattr(r.data, 'results'):
                fd['data'] = _recursive_dict(r.data.results)
            elif isinstance(r.data, list):
                fd['data'] = _recursive_dict(r.data)
            else:
                fd['data'] = str(r.data)
        out[str(r.field)] = fd
    return out

def _decode_proto_manual(data):
    result = {}
    offset = 0
    data_len = len(data)
    while offset < data_len:
        header = 0
        shift = 0
        while offset < data_len:
            b = data[offset]
            offset += 1
            header |= (b & 127) << shift
            if not b & 128:
                break
            shift += 7
            if shift > 28:
                break
        if header == 0:
            break
        fn = header >> 3
        wt = header & 7
        if fn == 0:
            break
        if wt == 0:
            v = 0
            shift = 0
            while offset < data_len:
                b = data[offset]
                offset += 1
                v |= (b & 127) << shift
                if not b & 128:
                    break
                shift += 7
                if shift > 63:
                    break
            result[fn] = v
        elif wt == 2:
            length = 0
            shift = 0
            while offset < data_len:
                b = data[offset]
                offset += 1
                length |= (b & 127) << shift
                if not b & 128:
                    break
                shift += 7
                if shift > 28:
                    break
            if length > data_len - offset:
                break
            value = data[offset:offset + length]
            offset += length
            try:
                s = value.decode('utf-8')
                if s and all((31 < ord(c) < 127 or ord(c) in (9, 10, 13) for c in s)):
                    result[fn] = s
                else:
                    nested = _decode_proto_manual(value)
                    result[fn] = nested if nested else value.hex()
            except UnicodeDecodeError:
                nested = _decode_proto_manual(value)
                result[fn] = nested if nested else value.hex()
        elif wt == 5:
            offset += 4
        elif wt == 1:
            offset += 8
        else:
            break
    return result

def encode_varint(n):
    if n < 0:
        return b''
    out = bytearray()
    while True:
        b = n & 127
        n >>= 7
        if n:
            b |= 128
        out.append(b)
        if not n:
            break
    return bytes(out)

def build_proto(fields):
    parts = []
    for k, v in fields.items():
        if isinstance(v, dict):
            nested = build_proto(v)
            parts.append(encode_varint(k << 3 | 2) + encode_varint(len(nested)) + nested)
        elif isinstance(v, int):
            parts.append(encode_varint(k << 3 | 0) + encode_varint(v))
        elif isinstance(v, (str, bytes)):
            ev = v.encode() if isinstance(v, str) else v
            parts.append(encode_varint(k << 3 | 2) + encode_varint(len(ev)) + ev)
    return b''.join(parts)

def encrypt_api(plain_hex):
    return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(bytes.fromhex(plain_hex), AES.block_size)).hex()

def encrypt_api_bytes(plain_bytes):
    return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(plain_bytes, AES.block_size))
encrypt_aes = encrypt_api

def _pb_varint(fn, val):
    return encode_varint(fn << 3 | 0) + encode_varint(val)

def _pb_length(fn, val):
    enc = val.encode('utf-8') if isinstance(val, str) else val
    return encode_varint(fn << 3 | 2) + encode_varint(len(enc)) + enc

def create_proto(fields):
    packet = bytearray()
    for field, value in fields.items():
        if isinstance(field, str):
            field = int(field)
        if isinstance(value, dict):
            packet.extend(_pb_length(field, bytes(create_proto(value))))
        elif isinstance(value, list):
            for item in value:
                if isinstance(item, dict):
                    packet.extend(_pb_length(field, bytes(create_proto(item))))
                elif isinstance(item, str):
                    packet.extend(_pb_length(field, item))
                elif isinstance(item, (bytes, bytearray)):
                    packet.extend(_pb_length(field, bytes(item)))
                elif isinstance(item, bool):
                    packet.extend(_pb_varint(field, 1 if item else 0))
                elif isinstance(item, int):
                    packet.extend(_pb_varint(field, item))
        elif isinstance(value, bool):
            packet.extend(_pb_varint(field, 1 if value else 0))
        elif isinstance(value, int):
            packet.extend(_pb_varint(field, value))
        elif isinstance(value, str):
            packet.extend(_pb_length(field, value))
        elif isinstance(value, (bytes, bytearray)):
            packet.extend(_pb_length(field, bytes(value)))
    return bytes(packet)

def create_packet(Pk, N, K, V):
    if isinstance(K, str):
        K = bytes.fromhex(K) if len(K) == 32 else K.encode()
    if isinstance(V, str):
        V = bytes.fromhex(V) if len(V) == 32 else V.encode()
    PkEnc = AES.new(K, AES.MODE_CBC, V).encrypt(pad(bytes.fromhex(Pk), 16)).hex()
    L = len(PkEnc) // 2
    hexlen = hex(L)[2:]
    if len(hexlen) % 2 != 0:
        hexlen = '0' + hexlen
    pad_len = 12 - len(N) - len(hexlen)
    if pad_len < 0:
        pad_len = 0
    return bytes.fromhex(N + '0' * pad_len + hexlen + PkEnc)

def _sq_prefix(base, region='BD'):
    reg = str(region).upper() if region else 'BD'
    if reg in ('ID', 'BD'):
        return base + '19'
    if reg == 'IND':
        return base + '14'
    return base + '15'
OB55_MAP_RESOURCES = [{1: 3, 2: 394}, {1: 4, 2: 391}, {1: 5, 2: 192}, {1: 29, 2: 204}, {1: 22, 2: 120}, {1: 14, 2: 175}, {1: 21}]

_CS_S1 = "0200044B122D3B02010000000000000000000000000000E3172CED00"
_CS_14_1 = b"\x32" + bytes([len(_CS_S1)]) + _CS_S1.encode() + b"\x30\x30" * 3
_CS_14_3 = bytes.fromhex(
    "7e585c521207074f5d030c5c545104570455070f0a555a085201095701025b560601545606010f07100802487d5c4043481e07"
    "1f081a1709034c0757787500566b45627e7a6548407565577a700e7708627a047e7e041005447b5d655070547e437c607f7656"
    "5675704e5877525b5a5b515662410a105f5c5a4c1e637f1c7147430b4f6c557778605b67416b50635850500056575e005a7606"
    "057005067e0c15060045455e56447a665a6672694b5046524b057b79427c715560577b575f0a120e4b470e631b536262186b0f"
    "73406359475343795c481d7918564b47790c13054d1d714b5d75451740515f7e586d414e40595a03000e654e0741507a091b08"
    "4c6668777b1c4c676517505d6e7a4c4e7d7c791f5269057f42440207041005004d7e5c5977037d4a631f560255026b7a647e6b"
    "0007015503746353500e1a0048701a0153626506774f18065e0558610457421856007313771b60010b140745554d7f50477d68"
    "770662600646696876026242541c4a49037f74750a1204074f487402135059457f517b415266604a434506064e79004c5a7b4f"
    "700d14044a58454a5a7c5e5f5b764354425e1267735041537d6041180a6d694305"
)
_CS_14_7 = bytes.fromhex("1d02474b420204030506171d677c716374687d5f557051565753")
_CS_14_11 = b"\x03" + (
    "bbSQ69i8H3F5AdV2KyoVlWj2cgPtsEL3Pi8QcWkc/NJiGxtxXsmeZDDwFPKPbvd56sULGeaD3qha9S6hKIkIb3oXVAAFErlI76uU2p2AqNdJyaucxz1ba5ecHPCBohQR6E5Y1UzpsgpxutURpI8pbqY0tCpeL1bOT+F5UaysgFmTeoIalHxxEYPQx7OVJHElCV5el0vpIs98JSA3nB8FWin6ckz5Fd0sG4n2g0B7OUOvcreqilCT737xI24wPxLdidSr1AJ2MK0/m3ugV1iqzPXhttKyvfmMNVY8DoXBBUcYt3vpK7mgbnietrOqJIbJC3O4ygX6IWl/hkp+ngsjfeOZSornpzFnxM/kkqZgZjVOweXe61FRU6JsGSeTeY63kqA/mbCPfdwodSYJE2hXfVJofxRG1644gFPYRkCPUjJazd2l9WAh9kd86kYbjphbxwz55ciWvZ3sDJR11W96ezyxJPhJPD8FQoQVmno6BP4e7QI1xe+h35bkS1epZq6K6xUP5YtHFvqbhARMNQKUYYzXQWRFMNL1JgAeMJNO0+eCPL57+RXzRKtlgM/rVsIWhNw8Oo9SdP+7wsGrMK+HIOJaF1apAXNRQ9mCqxI="
).encode()

def _cs_idc(reg, pings=(75, 123)):
    return [{1: "IDC1", 2: pings[0], 3: reg}, {1: "IDC2", 2: pings[1], 3: reg}]

def create_team(key, iv, region='BD', game_version='1.132.9', mode=15, match_mode=1):
    reg = str(region or 'BD').upper()
    cmd = _sq_prefix('05', reg)
    fields = {
        1: 1,
        2: {
            2: bytes.fromhex("01"), 3: int(mode), 4: TEAM_SIZE - 1, 5: "en",
            8: {1: "IDC3", 2: 123, 3: reg}, 9: 1,
            10: bytes.fromhex("01090a0b1219202729"), 11: 2, 13: int(match_mode),
            14: {
                1: "08FBA33B4BABE2790205390333330000009700050092005F72697EB2134DCBB2467625142201040e38e848dc0e748c3f6aa04d81000000ff1113090dcacfa16d",
                2: 478, 3: "7e585d55", 4: "y[Z]", 6: 12, 7: "15686677735a7506101c",
                8: str(game_version or "1.132.9"), 9: 3, 10: 1, 11: "03626253513637754174",
            },
            19: 329, 21: bytes.fromhex("374f521955"), 24: {1: 21},
            27: "a_6534489873065906362",
        },
    }
    return create_packet(create_proto(fields).hex(), cmd, key, iv)

def team_fresh(account_id, key, iv, region='BD'):
    cmd = _sq_prefix('05', region)
    return create_packet(create_proto({1: 72, 2: {1: int(account_id)}}).hex(), cmd, key, iv)

def invite_player_in_team(target_uid, key, iv, region='BD'):
    reg = str(region).upper() if region else 'BD'
    return create_packet(create_proto({1: 2, 2: {1: int(target_uid), 2: reg, 4: 1}}).hex(), _sq_prefix('05', region), key, iv)

def accept_team_invite(target_uid, group_id, key, iv, region='BD', game_version='1.132.21'):
    reg = str(region).upper() if region else 'BD'
    fields = {1: 4, 2: {1: int(target_uid), 3: int(target_uid), 4: bytes.fromhex('0107090a0b120f19202729'), 8: 1, 9: {1: '08FBA33B0522052002041B0222220007000C00010004000547E265AE1080779546762514110104076fa2e8770e748c3f6a68ed75000000ff08080500cacfa16d', 2: 235, 3: {14: 80, 11: 86}, 4: '{Y\\R', 6: 13, 7: {2: 4}, 8: str(game_version or '1.132.21'), 9: 2, 10: 1, 11: '0362625351'}, 10: str(group_id), 11: {'1': 'IDC3', '2': 107, '3': reg}, 13: 'en', 16: '374f5219', 20: {1: 21}, 23: 'a_6534489873065906362', 24: 'https://dl-sg-production.freefiremobile.com/', 27: {1: 2, 2: 4}}}
    return create_packet(create_proto(fields).hex(), _sq_prefix('05', region), key, iv)

def start_match_team(account_id, key, iv, region='BD', mode=15, match_mode=1):
    cmd = _sq_prefix('05', region)
    reg = str(region).upper() if region else 'BD'
    fields = {1: 9, 2: {1: int(account_id), 7: _cs_idc(reg)}}
    return create_packet(create_proto(fields).hex(), cmd, key, iv)

def ready_for_game(uid, key, iv, region='BD'):
    cmd = _sq_prefix('05', region)
    return create_packet(create_proto({1: 15, 2: {1: int(uid), 2: 1}}).hex(), cmd, key, iv)
REGION_PROFILES: Dict[str, Dict[str, Any]] = {'IND': {'pkg_name': 'com.garena.game.ffi', 'apk_hash': 'dd9d4c174e0472d34b7fd34bd5924bc9', 'app_dir': '/data/app/~~OlJmIW-Yzl-44x2WnJP4Nw==/com.garena.game.ffi-_eDk_pQQMiFk1YUeqwJBvQ==', 'lib_arch': 'arm64', 'lib_field_73': 3, 'lib_field_76': 3, 'cpu_arch_field_81': '64', 'cpu_details': 'ARM64 FP ASIMD AES | 2200 | 8', 'screen_w': 2340, 'screen_h': 1080, 'dpi': '295', 'mem_field_16': 5586, 'gpu_renderer': 'Mali-G57 MC2', 'gpu_version': 'OpenGL ES 3.2 v1.r38p1', 'model': 'samsung SM-A155F', 'os_version': 'Android OS 14 / API-34 (UP1A.231005.007/E156BXXS6AYD4)', 'carrier': 'airtel', 'net_type': 'CarrierDataNetwork', 'net_apn': 'airtel', 'net_gen': '4G', 'city': 'Coimbatore', 'state': 'TN', 'client_version_code': '2019121269', 'memory_sig_94': 'KqsHT54jON6bxITmlrRyOrXWBqKqZ4BoqPzT/mhtriAfRt2dt7gC8pnAJfj11alcEUA5sD8BshSYQhxXT9RFmU6YzcI1FKK4MwxJcF4+kvelPD1H', 'storage_95': 111207, 'hotfix_106': 'https://dl-tata.freefireind.in/live/ABHotUpdates/|https://core-tata.freefireind.in/live/ABHotUpdates/|dff941d41e6e3a9e76f05ed71fdc8d87', 'hotfix_hash_107': '1.6168622e0868ddbd', 'mem_60': 108009, 'mem_61': 3859, 'mem_62': 5023, 'mem_64': 3987, 'mem_65': 108009, 'mem_66': 3987, 'mem_67': 108009, 'field_70': 4, 'region_code_26': 'IND', 'field_104': 11921, 'default_client_version': '1.134.14', 'play_pkg': 'com.garena.game.ffi'}, 'DEFAULT': {'pkg_name': 'com.dts.freefireth', 'apk_hash': 'b8e0cd5e295eee42f5860d3c86e483dd', 'app_dir': '/data/app/~~yACsV8QOk9OexgajWQP30A==/com.dts.freefireth-Bi_wPVrrhYM2nYncc29q7Q==', 'lib_arch': 'arm', 'lib_field_73': 2, 'lib_field_76': 1, 'cpu_arch_field_81': '32', 'cpu_details': 'ARMv7 VFPv3 NEON | 2002 | 8', 'screen_w': 1672, 'screen_h': 750, 'dpi': '338', 'mem_field_16': 3702, 'gpu_renderer': 'Mali-G52', 'gpu_version': 'OpenGL ES 3.2 v1.r38p1-01bet0-mbs2v41_0.6d20ec041e51b2f2d25dfc265586ebe8', 'model': 'samsung SM-E135F', 'os_version': 'Android OS 14 / API-34 (UP1A.231005.007/E135FXXSEEZE2)', 'carrier': 'airtel', 'net_type': 'CarrierDataNetwork', 'net_apn': 'airtel', 'net_gen': 'Cellular', 'city': 'Khulna', 'state': 'D', 'client_version_code': '2019121229', 'memory_sig_94': 'KqsHT3Yeqo3RLRl8efNiL3aL/1SHwlSrtK0DwNAqdkNBQz70TeVy+icaIwuR3UK4b65Uf3IG5xBFEv0uu+jQZI+rOYCmNCsXjJT4QcZaYgoaaUGG', 'storage_95': 111107, 'hotfix_106': 'https://dl-bs.ggpolarbear.com/live/ABHotUpdates/|https://core-bs.ggpolarbear.com/live/ABHotUpdates/|6b2078db9d22dd98f8e9386a39af8462', 'hotfix_hash_107': 'c8e41b7a93f02d56e1a94c7b8203f5d1', 'mem_60': 52037, 'mem_61': 5355, 'mem_62': 3723, 'mem_64': 5483, 'mem_65': 52037, 'mem_66': 5483, 'mem_67': 52037, 'field_70': 2, 'region_code_26': 'ID', 'field_104': 53792, 'default_client_version': '1.132.21', 'play_pkg': 'com.dts.freefireth'}}

def _get_region_profile(region: str) -> Dict[str, Any]:
    return REGION_PROFILES.get((region or 'ID').upper(), REGION_PROFILES['DEFAULT'])

def get_app_version(region: str='ID') -> str:
    prof = _get_region_profile(region)
    try:
        return play_scraper(prof['play_pkg']).get('version') or prof['default_client_version']
    except Exception:
        return prof['default_client_version']
def _mini_random_ip(region="BD"):
    r = str(region).upper()
    if r in ("IND", "IN"):
        a, b = random.choice([(27, 56), (27, 61), (49, 36), (106, 200), (157, 48), (223, 178)])
    elif r == "ME":
        a, b = random.choice([(5, 62), (37, 210), (41, 224), (185, 97), (197, 2), (212, 102)])
    else:
        a, b = random.choice([(42, 0), (59, 152), (103, 108), (103, 230), (118, 179), (27, 147)])
    return f"{a}.{b}.{random.randint(1, 254)}.{random.randint(2, 253)}"


async def get_server_time_async():
    from datetime import timezone
    try:
        r = await client.head("https://www.google.com", timeout=3.0)
        sd = r.headers.get("Date")
        if sd:
            dt = datetime.strptime(sd, "%a, %d %b %Y %H:%M:%S GMT")
            return int(dt.replace(tzinfo=timezone.utc).timestamp()), dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        pass
    return int(time.time()), time.strftime("%Y-%m-%d %H:%M:%S")


_NEW_DEVICE_NAMES = [
    "samsung SM-S918B",
    "samsung SM-S908B",
    "OnePlus CPH2449",
    "Xiaomi 2210132G",
    "Google Pixel 7 Pro",
    "Nothing A065",
]

_NEW_ANDROID_OS = [
    "Android OS 11 / API-30 (RP1A.200720.012)",
    "Android OS 12 / API-31 (SP1A.210812.016)",
    "Android OS 13 / API-33 (TP1A.220624.014)",
    "Android OS 14 / API-34 (UP1A.231005.007)",
    "Android OS 15 / API-35 (AP3A.240905.015.A2)",
]


def _build_zx_login_dict(access_token, open_id, ts_str, rand_ad_id, rand_ip,
                             region="BD", client_ver=None):
    reg = str(region or "BD").upper()
    chosen_device = random.choice(_NEW_DEVICE_NAMES)
    chosen_os = random.choice(_NEW_ANDROID_OS)
    ZX_A9X = {}

    if reg in ("IND", "IN"):
        ZX_A9X[3] = ts_str
        ZX_A9X[4] = "free fire"
        ZX_A9X[5] = 1
        ZX_A9X[7] = str(client_ver or "1.134.21")
        ZX_A9X[8] = chosen_os
        ZX_A9X[9] = "Handheld"
        ZX_A9X[10] = "WIFI"
        ZX_A9X[11] = "WIFI"
        ZX_A9X[12] = 1610
        ZX_A9X[13] = 720
        ZX_A9X[14] = "272"
        ZX_A9X[15] = "ARM64 FP ASIMD AES | 5606 | 8"
        ZX_A9X[16] = 7659
        ZX_A9X[17] = "Adreno (TM) 610"
        ZX_A9X[18] = "OpenGL ES 3.2 V@0615.98 (GIT@0c393b63cf, I94e2bd5684, 1746191168) (Date:05/02/25)"
        ZX_A9X[19] = rand_ad_id
        ZX_A9X[20] = rand_ip
        ZX_A9X[21] = "en"
        ZX_A9X[22] = str(open_id)
        ZX_A9X[23] = "4"
        ZX_A9X[24] = "Handheld"
        ZX_A9X[25] = chosen_device
        ZX_A9X[26] = "IND"
        ZX_A9X[29] = str(access_token)
        ZX_A9X[30] = 1
        ZX_A9X[41] = "WIFI"
        ZX_A9X[42] = "WIFI"
        ZX_A9X[57] = "7428b253defc164018c604a1ebbfebdf"
        ZX_A9X[60] = 105308
        ZX_A9X[61] = 71063
        ZX_A9X[62] = 2425
        ZX_A9X[64] = 71191
        ZX_A9X[65] = 105308
        ZX_A9X[66] = 71191
        ZX_A9X[67] = 105308
        ZX_A9X[73] = 3
        ZX_A9X[74] = "/data/app/~~TLO6Vcw_gTgruDm7-RlXBw==/com.garena.game.ffi-xLdrCd1_-yHt8gZWu5hoYw==/lib/arm64"
        ZX_A9X[76] = 3
        ZX_A9X[77] = "dd9d4c174e0472d34b7fd34bd5924bc9|/data/app/~~TLO6Vcw_gTgruDm7-RlXBw==/com.garena.game.ffi-xLdrCd1_-yHt8gZWu5hoYw==/base.apk"
        ZX_A9X[78] = 3
        ZX_A9X[79] = 2
        ZX_A9X[81] = "64"
        ZX_A9X[83] = "2019121269"
        ZX_A9X[86] = "OpenGLES2"
        ZX_A9X[87] = 4095
        ZX_A9X[88] = 4
        ZX_A9X[92] = 23280
        ZX_A9X[93] = "android"
        ZX_A9X[94] = "KqsHT0cG8J6T3KEYS5LdBYzcF7/3nDqu2jkhBqo5qOU5dHm1PoLlrhou3p5Rei7YKosANKYYDfUDguXUGUyDaZPlgPtHI8h/8YUY6YVDwfkg1fQf"
        ZX_A9X[95] = 111207
        ZX_A9X[96] = '{"cur_rate":[60,90,120],"support_etc2":false}'
        ZX_A9X[97] = 1
        ZX_A9X[99] = "4"
        ZX_A9X[100] = "4"
        ZX_A9X[104] = 35985
        ZX_A9X[105] = 1
        ZX_A9X[106] = "https://dl-tata.freefireind.in/live/ABHotUpdates/|https://core-tata.freefireind.in/live/ABHotUpdates/|ac2c27398b1d5d95a4b6b6e04fa94066"
        ZX_A9X[107] = "1.1686d744a88f55b9"
    else:
        ZX_A9X[3] = ts_str
        ZX_A9X[4] = "free fire"
        ZX_A9X[5] = 1
        ZX_A9X[7] = str(client_ver or "1.132.21")
        ZX_A9X[8] = chosen_os
        ZX_A9X[9] = "Handheld"
        ZX_A9X[10] = "WIFI"
        ZX_A9X[11] = "WIFI"
        ZX_A9X[12] = 1610
        ZX_A9X[13] = 720
        ZX_A9X[14] = "272"
        ZX_A9X[15] = "ARM64 FP ASIMD AES | 5606 | 8"
        ZX_A9X[16] = 7659
        ZX_A9X[17] = "Adreno (TM) 610"
        ZX_A9X[18] = "OpenGL ES 3.2 V@0615.98 (GIT@0c393b63cf, I94e2bd5684, 1746191168) (Date:05/02/25)"
        ZX_A9X[19] = rand_ad_id
        ZX_A9X[20] = rand_ip
        ZX_A9X[21] = REGION_LANG.get(reg, "en")
        ZX_A9X[22] = str(open_id)
        ZX_A9X[23] = "4"
        ZX_A9X[24] = "Handheld"
        ZX_A9X[25] = chosen_device
        ZX_A9X[26] = reg
        ZX_A9X[29] = str(access_token)
        ZX_A9X[30] = 1
        ZX_A9X[41] = "WIFI"
        ZX_A9X[42] = "WIFI"
        ZX_A9X[57] = "7428b253defc164018c604a1ebbfebdf"
        ZX_A9X[60] = 105308
        ZX_A9X[61] = 71075
        ZX_A9X[62] = 2425
        ZX_A9X[64] = 71203
        ZX_A9X[65] = 105308
        ZX_A9X[66] = 71203
        ZX_A9X[67] = 105308
        ZX_A9X[73] = 2
        ZX_A9X[74] = "/data/app/~~vedwAbbHwtiShSYZg7WYSg==/com.dts.freefireth-wUl0d9zHDdl9ByuesHW2xQ==/lib/arm64"
        ZX_A9X[76] = 1
        ZX_A9X[77] = "b8e0cd5e295eee42f5860d3c86e483dd|/data/app/~~vedwAbbHwtiShSYZg7WYSg==/com.dts.freefireth-wUl0d9zHDdl9ByuesHW2xQ==/base.apk"
        ZX_A9X[78] = 3
        ZX_A9X[79] = 2
        ZX_A9X[81] = "64"
        ZX_A9X[83] = "2019121229"
        ZX_A9X[85] = 3
        ZX_A9X[86] = "OpenGLES2"
        ZX_A9X[87] = 4095
        ZX_A9X[88] = 4
        ZX_A9X[92] = 10123
        ZX_A9X[93] = "android"
        ZX_A9X[94] = "KqsHT/JBfwCTDMrgzKaDGNvGCbzfv1uZ2UygUeRU+Tgdrz78N42mIyaTLaKXIJ2Wx1WsVrUvLhxBcq2OO0dMoVwxYeruFFxb/8ByahXQZzVgE5Vq"
        ZX_A9X[95] = 111207
        ZX_A9X[96] = '{"cur_rate":[60,90,120],"support_etc2":false}'
        ZX_A9X[97] = 1
        ZX_A9X[99] = "4"
        ZX_A9X[100] = "4"
        ZX_A9X[102] = bytes.fromhex("43014246555d055663")
        ZX_A9X[103] = 1
        ZX_A9X[104] = 49863
        ZX_A9X[105] = 1
        ZX_A9X[106] = "https://dl-bs.ggpolarbear.com/live/ABHotUpdates/|https://core-bs.ggpolarbear.com/live/ABHotUpdates/|ac2c27398b1d5d95a4b6b6e04fa94066"
        ZX_A9X[107] = "1.7808b26c4b1c200c"

    return ZX_A9X


async def get_payload(access_token, open_id, platform, version,
                      lang_code="en", region="ID", uid_hint=None):
    _, server_time_str = await get_server_time_async()
    reg = str(region or "BD").upper()
    dev = get_device_for_account(str(uid_hint or open_id))
    rand_ip = dev.get("client_ip") or _mini_random_ip(reg)
    rand_ad_id = dev.get("unique_device_id") or f"Google|{uuid.uuid4()}"
    ZX_A9X = _build_zx_login_dict(
        access_token, open_id, server_time_str, rand_ad_id, rand_ip,
        region=reg, client_ver=version,
    )
    enc_payload = bytes.fromhex(encrypt_aes(create_proto(ZX_A9X).hex()))
    return enc_payload, enc_payload


async def build_majorlogin_payload(open_id, access_token, platform, client_version, dev, region="BD"):
    try:
        f = _build_real_login_fields(access_token, open_id, platform, client_version, dev=dev, region=region)
        return encrypt_api_bytes(_pb_encode_ordered(f))
    except Exception as e:
        print_error(f"build_majorlogin_payload: {e}"); return None


# ==================== GL Login HTTP (LEVEL-UP-OUT) ====================
async def gl_major_login(payload, login_url, release_version):
    url = f"{login_url.rstrip('/')}/MajorLogin"
    _ml_host = login_url.replace("https://", "").replace("http://", "").split("/")[0] or "loginbp.ppmainecoonghj.com"
    req_headers = {
        "Host": _ml_host,
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip",
        "Authorization": "Bearer ",
        "Content-Type": "application/x-www-form-urlencoded",
        "ReleaseVersion": f"{release_version}",
        "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "X-GA": "v1 1", "X-GA-SV": str(int(time.time())),
        "X-Unity-Version": "2018.4.12f1",
    }
    try:
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False; ssl_context.verify_mode = ssl.CERT_NONE
        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=15)) as session:
            async with session.post(url, headers=req_headers, data=payload, ssl=ssl_context) as response:
                response_content = await response.read()
                print_info(f"MAJOR-LOGIN status={response.status} len={len(response_content)}")
                if _check_majorlogin_ban(None, response_content):
                    return "BANNED"
                if response.status != 200 or len(response_content) < 40: return None
                best = None; best_score = -1; best_off = 0
                for offset in [0, 64, 48, 32, 80, 16, 128, 8, 96, 60, 56, 40, 24, 20, 12, 4]:
                    if offset >= len(response_content): continue
                    cb = response_content[offset:]
                    cand = None
                    try: cand = decode_protobuf_dict(cb)
                    except Exception: cand = None
                    if not cand:
                        try:
                            c2 = decode_protobuf_2(cb)
                            if c2: cand = {str(k): {"data": v} for k, v in c2.items()}
                        except Exception: cand = None
                    if not cand: continue
                    keys = set(cand.keys())
                    has_jwt = ("8" in keys) or (8 in keys)
                    has_url = ("10" in keys) or (10 in keys)
                    score = len(cand) + (100 if has_jwt else 0) + (50 if has_url else 0)
                    if score > best_score:
                        best = cand; best_score = score; best_off = offset
                    if has_jwt and has_url: break
                if not best or (("8" not in best) and (8 not in best)):
                    version_config_invalidate()
                    return None
                best["__RAW_HEX__"] = response_content.hex()
                best["__OFFSET__"] = best_off
                return best
    except Exception as e:
        print_error(f"MAJOR-LOGIN {e}"); return None

async def gl_get_login_data(payload, jwt_token, server_url, release_version):
    url = f"{server_url.rstrip('/')}/GetLoginData"
    _host = server_url.replace("https://","").replace("http://","").split("/")[0] or "clientbp.ppmainecoonghj.com"
    hdrs = {
        "Host": _host, "Accept": "*/*", "Accept-Encoding": "deflate, gzip",
        "Authorization": f"Bearer {jwt_token}",
        "Content-Type": "application/x-www-form-urlencoded",
        "ReleaseVersion": f"{release_version}",
        "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "X-GA": "v1 1", "X-GA-SV": str(int(time.time())),
        "X-Unity-Version": "2018.4.12f1",
    }
    try:
        import aiohttp, ssl
        ssl_ctx = ssl.create_default_context()
        ssl_ctx.check_hostname = False; ssl_ctx.verify_mode = ssl.CERT_NONE
        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=10)) as s:
            async with s.post(url, headers=hdrs, data=payload, ssl=ssl_ctx) as r:
                if r.status != 200: return None
                content = await r.read()
                for off in [0,64,48,32,80,16,128,8,96]:
                    if off >= len(content): continue
                    try:
                        from protobuf_decoder.protobuf_decoder import Parser
                        c = {str(f.id): f for f in Parser().parse(content[off:])}
                        if c and len(c) >= 3: return c
                    except Exception: pass
        return None
    except Exception: return None

def _check_majorlogin_ban(proto, raw_bytes: bytes = b"") -> bool:
    _BAN_STATUS = {2, 3, 8, 9, 10, 14, 15}
    status = getattr(proto, 'status', None) or getattr(proto, 'error_code', None)
    if status in _BAN_STATUS:
        return True
    _BAN_WORDS = ("protection bypass", "ban", "suspend", "frozen", "terminat", "block", "disabled", "restricted")
    msg = str(getattr(proto, 'error_msg', '') or getattr(proto, 'msg', '') or '').lower()
    if any(w in msg for w in _BAN_WORDS):
        return True
    if raw_bytes:
        low_raw = raw_bytes.decode("latin1", errors="ignore").lower()
        if any(w in low_raw for w in ("protection bypass", "suspended", "account banned", "frozen")):
            return True
    return False

async def send_majorlogin(data, release_version, server_url):
    try:
        url = f"{server_url}MajorLogin" if server_url.endswith('/') else f"{server_url}/MajorLogin"
        hdrs = headers.copy(); hdrs["ReleaseVersion"] = str(release_version)
        hdrs["X-GA-SV"] = str(int(time.time()))
        hdrs["Host"] = str(server_url).replace("https://", "").replace("http://", "").split("/")[0] or "loginbp.ppmainecoonghj.com"
        r = await client.post(url, headers=hdrs, data=data)
        if r.status_code != 200:
            print_error(f"[MAJORLOGIN] HTTP {r.status_code}"); return None
        c = r.content
        if _check_majorlogin_ban(None, c):
            return "BANNED"
        if len(c) < 40: return None
        for off in [0, 64] + list(range(128)):
            try:
                m = thunderFF_pb2.MajorLoginRes(); m.ParseFromString(c[off:])
                if _check_majorlogin_ban(m, c):
                    return "BANNED"
                if m.region and m.token: return m
            except Exception: continue
        version_config_invalidate()
        return None
    except Exception as e:
        print_error(f"[MAJORLOGIN] {e}")
        if "DecodeError" in repr(e):
            version_config_invalidate()
        return None

async def send_getlogin(data, base_url, token, release_version):
    try:
        url = f"{base_url.rstrip('/')}/GetLoginData"
        hdrs = headers.copy()
        hdrs["ReleaseVersion"] = release_version
        hdrs["X-GA-SV"] = str(int(time.time()))
        hdrs['Authorization'] = f"Bearer {token}"
        try:
            from urllib.parse import urlparse as _urlp
            hdrs['Host'] = (_urlp(base_url).hostname or "clientbp.ppmainecoonghj.com")
        except Exception:
            hdrs['Host'] = "clientbp.ppmainecoonghj.com"
        r = await client.post(url, headers=hdrs, data=data)
        if r.status_code != 200: return None
        c = r.content
        rp = thunderFF_pb2.GetLoginDataRes()
        ok = False
        try:
            rp.ParseFromString(c)
            if rp.functional_addrs or rp.informational_addrs: ok = True
        except Exception: pass
        if not ok:
            for off in range(min(128, len(c))):
                try:
                    cand = thunderFF_pb2.GetLoginDataRes(); cand.ParseFromString(c[off:])
                    if cand.functional_addrs or cand.informational_addrs:
                        rp = cand; break
                except Exception: continue
        dd = {}
        try:
            parsed = Parser().parse(c.hex())
            dd = await parse_results(parsed)
        except Exception: pass
        return rp, dd
    except Exception: return None


async def send_ping(account_id, token, release_version, ping_url=None):
    try:
        try:
            acc = int(account_id)
        except Exception:
            acc = 0
        now_ms = int(time.time() * 1000)
        payload = struct.pack('<Q', acc & 18446744073709551615) + struct.pack('<Q', now_ms & 18446744073709551615)
        req_id = secrets.token_urlsafe(18)[:22]
        hdrs = {'accept': '*/*', 'accept-encoding': 'deflate, gzip', 'authorization': f'Bearer {token}', 'content-type': 'application/x-www-form-urlencoded', 'releaseversion': release_version, 'user-agent': 'UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)', 'x-ga': 'v1 1', 'x-unity-version': '2018.4.12f1'}
        r = await client.post(str(ping_url or PING_URL), headers=hdrs, content=payload, timeout=PING_TIMEOUT)
        return r.status_code == 200
    except Exception:
        return False

async def ping_worker(account_id, token, release_version, region='ID', ping_url=None):
    if not ENABLE_HTTP_PING:
        return
    _purl = str(ping_url or PING_URL)
    uid_str = str(account_id)
    ok_count = 0
    fails = 0
    try:
        await asyncio.sleep(5.0 + random.uniform(0, 2.0))
        while True:
            ok = await send_ping(uid_str, token, release_version, _purl)
            if ok:
                ok_count += 1
                fails = 0
                if DEBUG_TEAM_PACKETS and ok_count % 10 == 0:
                    print_info(f'[PING] {uid_str} OK total={ok_count}')
            else:
                fails += 1
                if DEBUG_TEAM_PACKETS and fails <= 3:
                    print_warning(f'[PING] {uid_str} fail #{fails}')
            await asyncio.sleep(max(5.0, PING_INTERVAL + random.uniform(-3.0, 3.0)))
    except asyncio.CancelledError:
        pass
    finally:
        if DEBUG_TEAM_PACKETS:
            print_info(f'[PING] Stopped {uid_str} OK={ok_count}')

async def build_tcp_startup_packet(account_id, token, server_time, key, iv, region='ID', typ='OnLine'):
    if isinstance(key, str) and key:
        try:
            key = bytes.fromhex(key)
        except Exception:
            key = AES_KEY
    elif isinstance(key, dict) and '__bytes_hex__' in key:
        try:
            key = bytes.fromhex(key['__bytes_hex__'])
        except Exception:
            key = AES_KEY
    elif not isinstance(key, (bytes, bytearray)):
        key = AES_KEY
    if isinstance(iv, str) and iv:
        try:
            iv = bytes.fromhex(iv)
        except Exception:
            iv = AES_IV
    elif isinstance(iv, dict) and '__bytes_hex__' in iv:
        try:
            iv = bytes.fromhex(iv['__bytes_hex__'])
        except Exception:
            iv = AES_IV
    elif not isinstance(iv, (bytes, bytearray)):
        iv = AES_IV
    uid_hex = f'{int(account_id):016x}'
    ts_hex = f'{int(server_time):08x}'
    enc = (await aes_encrypt(token.encode(), key, iv)).hex()
    enc_len = f'{len(enc) // 2:08x}'
    reg = str(region).upper() if region else 'BD'
    if typ == 'OnLine':
        pfx = '7219' if reg in ('ID', 'BD') else '7214' if reg == 'IND' else '7215'
        return f'{pfx}{uid_hex}{ts_hex}00000000{enc_len}{enc}'
    pfx = '9219' if reg in ('ID', 'BD') else '9214' if reg == 'IND' else '9215'
    return f'{pfx}{uid_hex}{ts_hex}{enc_len}{enc}'

async def send_keep_alive(region='BD'):
    try:
        reg = str(region).upper() if region else 'BD'
        return bytes.fromhex('0219' if reg in ('ID', 'BD') else '0214' if reg == 'IND' else '0215')
    except Exception:
        return bytes.fromhex('0219')
def _udp_send(loop, sock_or_transport, data: bytes, addr):
    if hasattr(sock_or_transport, 'sendto') and (not isinstance(sock_or_transport, socket.socket)):
        sock_or_transport.sendto(data, addr)
        return None
    return loop.sock_sendto(sock_or_transport, data, addr)

def _sync_has_ssan_zig(n):
    z = n << 1 & 18446744073709551615
    out = bytearray()
    while z >= 128:
        out.append(z & 127 | 128)
        z >>= 7
    out.append(z)
    return bytes(out)

async def has_ssan_zig(n):
    return _sync_has_ssan_zig(n)

def _uleb_raw(n):
    out = bytearray()
    while True:
        b = n & 127
        n >>= 7
        if n:
            out.append(b | 128)
        else:
            out.append(b)
            break
    return bytes(out)
_ULEB_SMALL = tuple((_uleb_raw(i) for i in range(4096)))

def _sync_uleb_encode(n):
    if 0 <= n < 4096:
        return _ULEB_SMALL[n]
    return _uleb_raw(n)

async def uleb_encode(n):
    return _sync_uleb_encode(n)

def _sync_zigzag_encode_signed(n):
    try:
        n = int(n)
    except Exception:
        n = 0
    zz = n << 1 ^ n >> 63
    if zz < 0:
        zz = -zz
    out = bytearray()
    while True:
        b = zz & 127
        zz >>= 7
        if zz:
            b |= 128
        out.append(b)
        if not zz:
            break
    return bytes(out)

async def zigzag_encode_signed(n):
    return _sync_zigzag_encode_signed(n)

def _sync_tea_enc(v0, v1, k0, k1, k2, k3):
    s = 0
    delta = _DELTA
    for _ in range(_ROUNDS):
        s = s + delta & 4294967295
        v0 = v0 + ((v1 << 4 & 4294967295) + k0 & 4294967295 ^ v1 + s & 4294967295 ^ (v1 >> 5) + k1 & 4294967295) & 4294967295
        v1 = v1 + ((v0 << 4 & 4294967295) + k2 & 4294967295 ^ v0 + s & 4294967295 ^ (v0 >> 5) + k3 & 4294967295) & 4294967295
    return (v0, v1)

async def tea_enc(v0, v1, k0, k1, k2, k3):
    return _sync_tea_enc(v0, v1, k0, k1, k2, k3)

def _sync_tea_dec(v0, v1, k0, k1, k2, k3):
    delta = _DELTA
    s = delta * _ROUNDS & 4294967295
    for _ in range(_ROUNDS):
        v1 = v1 - ((v0 << 4 & 4294967295) + k2 & 4294967295 ^ v0 + s & 4294967295 ^ (v0 >> 5) + k3 & 4294967295) & 4294967295
        v0 = v0 - ((v1 << 4 & 4294967295) + k0 & 4294967295 ^ v1 + s & 4294967295 ^ (v1 >> 5) + k1 & 4294967295) & 4294967295
        s = s - delta & 4294967295
    return (v0, v1)

async def tea_dec(v0, v1, k0, k1, k2, k3):
    return _sync_tea_dec(v0, v1, k0, k1, k2, k3)

def _sync_tea_cbc_encrypt(padded, key_bytes):
    k0, k1, k2, k3 = struct.unpack_from('<4I', key_bytes, 0)
    n = len(padded)
    out = bytearray(n)
    unpack_2I = struct.unpack_from
    pack_2I = struct.pack_into
    pc0 = pc1 = 0
    pi0 = pi1 = 0
    delta = _DELTA
    rounds = _ROUNDS
    M = 4294967295
    for i in range(0, n, 8):
        p0, p1 = unpack_2I('<2I', padded, i)
        x0 = p0 ^ pc0
        x1 = p1 ^ pc1
        v0, v1 = (x0, x1)
        s = 0
        for _ in range(rounds):
            s = s + delta & M
            v0 = v0 + ((v1 << 4 & M) + k0 & M ^ v1 + s & M ^ (v1 >> 5) + k1 & M) & M
            v1 = v1 + ((v0 << 4 & M) + k2 & M ^ v0 + s & M ^ (v0 >> 5) + k3 & M) & M
        o0 = v0 ^ pi0
        o1 = v1 ^ pi1
        pack_2I('<2I', out, i, o0, o1)
        pc0, pc1 = (o0, o1)
        pi0, pi1 = (x0, x1)
    return bytes(out)

async def tea_cbc_encrypt(padded, key_bytes):
    return _sync_tea_cbc_encrypt(padded, key_bytes)

def _sync_tea_cbc_decrypt(body, key_bytes):
    k0, k1, k2, k3 = struct.unpack_from('<4I', key_bytes, 0)
    n = len(body)
    out = bytearray(n)
    unpack_2I = struct.unpack_from
    pack_2I = struct.pack_into
    pi0 = pi1 = 0
    pc0 = pc1 = 0
    delta = _DELTA
    rounds = _ROUNDS
    M = 4294967295
    s_init = delta * rounds & M
    for i in range(0, n, 8):
        b0, b1 = unpack_2I('<2I', body, i)
        v0 = b0 ^ pi0
        v1 = b1 ^ pi1
        s = s_init
        for _ in range(rounds):
            v1 = v1 - ((v0 << 4 & M) + k2 & M ^ v0 + s & M ^ (v0 >> 5) + k3 & M) & M
            v0 = v0 - ((v1 << 4 & M) + k0 & M ^ v1 + s & M ^ (v1 >> 5) + k1 & M) & M
            s = s - delta & M
        pack_2I('<2I', out, i, v0 ^ pc0, v1 ^ pc1)
        pc0, pc1 = (b0, b1)
        pi0, pi1 = (v0, v1)
    return bytes(out)

async def tea_cbc_decrypt(body, key_bytes):
    return _sync_tea_cbc_decrypt(body, key_bytes)

def _sync_build_padded(content):
    pad_len = (8 - (len(content) + 10) % 8) % 8
    return bytes([pad_len, 0, 0]) + b'\x00' * pad_len + content + b'\x00' * 7

async def build_padded(content):
    return _sync_build_padded(content)

def _sync_encode_header(layout, so, cmd, oid, flags, length, k, v80):
    out = bytearray()
    for code in layout:
        if code == 0:
            val = so
        elif code == 1:
            val = cmd
        elif code == 2:
            val = oid
        elif code == 3:
            val = flags
        else:
            val = length
        if _FIELD_SIZES[code] == 1:
            out.append(val & 255 ^ k)
        else:
            v = (val & 65535 ^ v80) & 65535
            out.append(v & 255)
            out.append(v >> 8 & 255)
    return bytes(out)

async def encode_header(layout, so, cmd, oid, flags, length, k, v80):
    return _sync_encode_header(layout, so, cmd, oid, flags, length, k, v80)

def _sync_crc7_buff(crc, buf):
    c = crc & 127
    tbl = CRC7_TABLE
    for b in buf:
        c = tbl[(c << 1 ^ b) & 255]
    return c & 127

async def crc7_buff(crc, buf):
    return _sync_crc7_buff(crc, buf)

def _sync_sv_frame(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    k = key[0]
    v80 = (k << 8 | k) & 65535
    body = _sync_tea_cbc_encrypt(_sync_build_padded(content), key) if encrypted else content
    hdr = _sync_encode_header(layout, so, cmd, oid, flags, len(body), k, v80)
    pkt = bytearray(2 + len(hdr) + len(body))
    pkt[0] = msg_key
    pkt[2:2 + len(hdr)] = hdr
    pkt[2 + len(hdr):] = body
    pkt[1] = _sync_crc7_buff(0, memoryview(pkt)[2:]) & 127
    return bytes(pkt)

async def sv_frame(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    return _sync_sv_frame(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=encrypted)

def _sync_build_packet(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    k = key[0]
    v80 = (k << 8 | k) & 65535
    body = _sync_tea_cbc_encrypt(_sync_build_padded(content), key) if encrypted else content
    hdr = _sync_encode_header(layout, so, cmd, oid, flags, len(body), k, v80)
    pkt = bytearray(2 + len(hdr) + len(body))
    pkt[0] = msg_key
    pkt[2:2 + len(hdr)] = hdr
    pkt[2 + len(hdr):] = body
    pkt[1] = _sync_crc7_buff(0, memoryview(pkt)[2:]) & 127
    return bytes(pkt)

async def build_packet(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    return _sync_build_packet(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=encrypted)
_LAYOUT_CACHE: Dict[str, Tuple[list, list]] = {}

def _sync_layouts_from_mask(mask):
    ms = str(mask).strip()
    cached = _LAYOUT_CACHE.get(ms)
    if cached is not None:
        return cached
    ru = [int(c) for c in ms]
    nr = [c for c in ru if c != 2]
    res = (ru, nr)
    if len(_LAYOUT_CACHE) < 1024:
        _LAYOUT_CACHE[ms] = res
    return res

async def layouts_from_mask(mask):
    return _sync_layouts_from_mask(mask)

def _sync_build_hello_packet(text, key, layout):
    data = text.encode('utf-8')
    if len(data) > 25:
        raise ValueError('too long')
    content = b'\x10\x00\x00\x00' + data + b'\x00' * (29 - 4 - len(data))
    k = key[0] if key else 10
    v80 = (k << 8 | k) & 65535
    layout = [int(c) for c in str(layout).strip()] if isinstance(layout, str) else list(layout)
    padded = _sync_build_padded(content)
    enc_body = _sync_tea_cbc_encrypt(padded, key)
    hdr = _sync_encode_header(layout, 1, 1, 0, 1, len(enc_body), k, v80)
    pkt = bytearray(2 + len(hdr) + len(enc_body))
    pkt[0] = 99
    pkt[2:2 + len(hdr)] = hdr
    pkt[2 + len(hdr):] = enc_body
    pkt[1] = _sync_crc7_buff(0, memoryview(pkt)[2:]) & 127
    return bytes(pkt).hex()

async def build_hello_packet(text, key, layout):
    return _sync_build_hello_packet(text, key, layout)

def _sync_classify(frame):
    cmd = frame['cmd']
    name = MESSAGE_ID_TO_NAME.get(cmd, f'UNKNOWN_{cmd}')
    if name == 'UDP_HELLO':
        return 'HELLO'
    if name == 'UDP_ACK':
        return 'ACK'
    if name == 'UDP_PING':
        return 'PING'
    if name == 'RUDP_JOIN_MATCH':
        return 'JOIN_MATCH'
    if name.startswith('RUDP_'):
        return name
    if name.startswith('UDP_'):
        return name
    return 'DATA'

async def classify(frame):
    return _sync_classify(frame)

def _sync_reply_for(frame, key, mask, ack_key=104, ping_key=109, hello_key=91, ack_style='short'):
    _, nr = _sync_layouts_from_mask(mask)
    typ = _sync_classify(frame)
    if typ == 'HELLO':
        if ack_style == 'echo':
            content = frame['content'] if frame['content'] else b'\x10\x00\x00\x00'
            return (typ, _sync_build_packet(hello_key, nr, 1, 1, None, 1, content, key))
        return (typ, _sync_build_packet(ack_key, nr, 0, 2, None, 1, b'\x01\x00', key))
    if typ == 'ACK':
        content = frame['content'] if frame['content'] else b'\x01\x00'
        return (typ, _sync_build_packet(ack_key, nr, 0, 2, None, 1, content, key))
    if typ == 'PING':
        c = frame['content']
        counter = c[:4] if len(c) >= 4 else c
        return (typ, _sync_build_packet(ping_key, nr, 0, 3, None, 0, counter + b'\x00\x00\x00', key, encrypted=False))
    if typ == 'JOIN_MATCH':
        return (typ, _sync_build_packet(ack_key, nr, 0, 2, None, 1, b'\x02\x00', key))
    return (typ, None)

async def reply_for(frame, key, mask, ack_key=104, ping_key=109, hello_key=91, ack_style='short'):
    return _sync_reply_for(frame, key, mask, ack_key=ack_key, ping_key=ping_key, hello_key=hello_key, ack_style=ack_style)
_PROC_T0 = time.monotonic()

async def keepalive_ping(sock, ip, port, key_bytes, mask, stop_event):
    nr = _sync_layouts_from_mask(mask)[1]
    ping_keys = [102, 109, 105, 108, 107, 110, 111, 112]
    loop = asyncio.get_running_loop()
    i = 0
    while not stop_event.is_set():
        pk = ping_keys[i % len(ping_keys)]
        counter = int((time.monotonic() - _PROC_T0) * 1000) + 120000 & 4294967295
        pkt = _sync_build_packet(pk, nr, 0, 3, None, 0, struct.pack('<I', counter) + b'\x00\x00', key_bytes, encrypted=False)
        try:
            res = _udp_send(loop, sock, pkt, (ip, port))
            if res is not None:
                await res
        except Exception:
            pass
        i += 1
        try:
            await asyncio.wait_for(stop_event.wait(), timeout=bypass_packet_jitter(3.0, 0.4))
        except asyncio.TimeoutError:
            pass

def _sync_try_header(buf, layout, k, v80):
    off = 2
    n = len(buf)
    out = {}
    for code in layout:
        size = _FIELD_SIZES[code]
        if off + size > n:
            return None
        out[_FIELD_NAMES[code]] = buf[off] ^ k if size == 1 else ((buf[off] | buf[off + 1] << 8) ^ v80) & 65535
        off += size
    out['headerLen'] = off
    return out

async def try_header(buf, layout, k, v80):
    return _sync_try_header(buf, layout, k, v80)

def _sync_oicq_unpad(padded):
    if not padded or len(padded) < 8:
        return None
    if padded[-7:] != b'\x00\x00\x00\x00\x00\x00\x00':
        return None
    pad_len = padded[0] & 7
    s = 3 + pad_len
    e = len(padded) - 7
    return padded[s:e] if s < e else b''

async def oicq_unpad(padded):
    return _sync_oicq_unpad(padded)

def _sync_decode_packet(packet, key, mask=None, needed_cmds=None):
    data = bytes(packet) if isinstance(packet, (bytes, bytearray, memoryview)) else bytes.fromhex(packet)
    n = len(data)
    if n < 8:
        return None
    k = key[0]
    v80 = (k << 8 | k) & 65535
    crc_ok = None
    candidates = []
    if mask:
        ru, nr = _sync_layouts_from_mask(mask)
        layouts = (('RUDP', ru), ('nonRUDP', nr))
    else:
        layouts = [('RUDP', list(p)) for p in itertools.permutations([0, 1, 2, 3, 4])]
        layouts += [('nonRUDP', list(p)) for p in itertools.permutations([0, 1, 3, 4])]
    for kind, layout in layouts:
        f = _sync_try_header(data, layout, k, v80)
        if not f:
            continue
        if f['flags'] > 7 or f['sendOption'] > 7:
            continue
        if f['flags'] & 4:
            if f['headerLen'] + 3 > n:
                continue
            ack_ext = 3 + (data[f['headerLen'] + 2] ^ k)
        else:
            ack_ext = 0
        hdr_len = f['headerLen'] + ack_ext
        if hdr_len + f['length'] != n:
            continue
        cmd = f['cmd']
        if needed_cmds is not None:
            if cmd not in needed_cmds:
                return {'kind': kind, 'layout': layout, 'headerLen': hdr_len, 'msgKey': data[0], 'cmd': cmd, 'flags': f['flags'], 'sendOption': f['sendOption'], 'orderId': f.get('orderId'), 'length': f['length'], 'content': b'', 'crcOk': True, 'score': 2, 'total': n}
            if cmd == MSG_PLAYER_STATE_SYNC and (not f['flags'] & 1):
                flen = f['length']
                if flen < 15 or data[hdr_len] != 0 or data[hdr_len + 1] != 2:
                    return {'kind': kind, 'layout': layout, 'headerLen': hdr_len, 'msgKey': data[0], 'cmd': cmd, 'flags': f['flags'], 'sendOption': f['sendOption'], 'orderId': f.get('orderId'), 'length': flen, 'content': b'', 'crcOk': True, 'score': 2, 'total': n}
        if crc_ok is None:
            crc_ok = data[1] & 127 == _sync_crc7_buff(0, memoryview(data)[2:])
        body = data[hdr_len:hdr_len + f['length']]
        if f['flags'] & 1:
            if needed_cmds is not None and cmd not in needed_cmds:
                content = b''
            else:
                if len(body) < 8 or len(body) % 8 != 0:
                    continue
                padded = _sync_tea_cbc_decrypt(body, key)
                content = _sync_oicq_unpad(padded)
                if content is None:
                    continue
        else:
            content = body
        score = (1 if crc_ok else 0) + (1 if content is not None else 0)
        cand = {'kind': kind, 'layout': layout, 'headerLen': hdr_len, 'msgKey': data[0], 'cmd': cmd, 'flags': f['flags'], 'sendOption': f['sendOption'], 'orderId': f.get('orderId'), 'length': f['length'], 'content': content, 'crcOk': crc_ok, 'score': score, 'total': n}
        if mask and crc_ok:
            return cand
        candidates.append(cand)
    if not candidates:
        return None
    if len(candidates) > 1:
        candidates.sort(key=lambda c: c['score'], reverse=True)
    return candidates[0]

async def decode_packet(packet, key, mask=None):
    return _sync_decode_packet(packet, key, mask=mask)

async def start_startup_safe(fn):
    try:
        await fn()
    except Exception:
        pass

def _get_region_from_jwt(jwt_token):
    try:
        p = jwt_token.split('.')[1]
        p += '=' * (-len(p) % 4)
        d = json.loads(base64.urlsafe_b64decode(p))
        return (d.get('lock_region') or d.get('noti_region') or 'ID').upper()
    except Exception:
        return 'ID'

def _get_region_url(region):
    r = str(region or '').upper()
    if r == 'IND':
        return 'https://clientbp.freefireind.in'
    if r in ('BR', 'US', 'NA'):
        return 'https://client.us.freefiremobile.com'
    return 'https://clientbp.ppmainecoonghj.com'

def _normalize_server_url(url, region=''):
    r = str(region or '').upper()
    u = str(url or '').strip().rstrip('/')
    if r == 'IND':
        if not u or 'client.ind.freefiremobile.com' in u or 'ppmainecoonghj.com' in u:
            return 'https://clientbp.freefireind.in'
    return u or _get_region_url(r)

def _create_clan_payload(clan_id):
    try:
        raw = encode_varint(8) + encode_varint(int(clan_id))
        return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(raw, AES.block_size))
    except Exception:
        return None


async def get_newbie_roles(jwt_token: str, server_url: str, release_version: str = 'OB55') -> bool:
    try:
        base = str(server_url or '').rstrip('/')
        url = f"{base}/GiveAccountNewbieRoles"
        payload = bytes.fromhex(encrypt_api(create_proto({'1': 1}).hex()))
        host = base.replace('https://', '').replace('http://', '').split('/')[0]
        hdrs = {
            'authorization': f'Bearer {jwt_token}',
            'host': host,
            'x-ga': 'v1 1',
            'content-type': 'application/x-www-form-urlencoded',
            'accept-encoding': 'deflate, gzip',
            'releaseversion': str(release_version or 'OB55'),
            'user-agent': 'UnityPlayer/2022.3.47f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)',
            'accept': '*/*',
            'x-unity-version': '2022.3.47f1',
        }
        r = await client.post(url, headers=hdrs, content=payload, timeout=8.0)
        if r.status_code == 200:
            print_success('[ROLE] GiveAccountNewbieRoles OK')
            return True
        print_warning(f'[ROLE] GiveAccountNewbieRoles HTTP {r.status_code}')
        return False
    except Exception as e:
        print_warning(f'[ROLE] GiveAccountNewbieRoles err: {e}')
        return False


async def set_newbie_roles(jwt_token: str, server_url: str, release_version: str = 'OB55') -> bool:
    try:
        base = str(server_url or '').rstrip('/')
        url = f"{base}/SelectPresetLoadout"
        fields = {
            '1': {'1': 102000037},
            '2': {'1': 102000037, '2': 50462976, '3': 414929892933512066, '4': 0},
            '6': {'1': {'1': 1, '2': 102000037, '3': {'1': 3, '2': SKILL_HOMOR}, '6': 'PRESET 1', '7': 1}},
            '11': 1,
        }
        payload = bytes.fromhex(encrypt_api(create_proto(fields).hex()))
        host = base.replace('https://', '').replace('http://', '').split('/')[0]
        hdrs = {
            'authorization': f'Bearer {jwt_token}',
            'host': host,
            'x-ga': 'v1 1',
            'content-type': 'application/x-www-form-urlencoded',
            'accept-encoding': 'deflate, gzip',
            'releaseversion': str(release_version or 'OB55'),
            'user-agent': 'UnityPlayer/2022.3.47f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)',
            'accept': '*/*',
            'x-unity-version': '2022.3.47f1',
        }
        r = await client.post(url, headers=hdrs, content=payload, timeout=8.0)
        if r.status_code == 200:
            print_success(f'[ROLE] SelectPresetLoadout OK (Homer skill={SKILL_HOMOR})')
            return True
        print_warning(f'[ROLE] SelectPresetLoadout HTTP {r.status_code}')
        return False
    except Exception as e:
        print_warning(f'[ROLE] SelectPresetLoadout err: {e}')
        return False


async def init_homor_roles(jwt_token: str, server_url: str, release_version: str = 'OB55') -> bool:
    ok1 = await get_newbie_roles(jwt_token, server_url, release_version)
    await asyncio.sleep(0.35)
    ok2 = await set_newbie_roles(jwt_token, server_url, release_version)
    return ok1 and ok2

async def join_clan(jwt_token, clan_id, region_hint=None, server_url=None):
    try:
        region = (str(region_hint or '').strip() or _get_region_from_jwt(jwt_token)).upper()
        base_url = _normalize_server_url(server_url or _get_region_url(region), region)
        payload = _create_clan_payload(clan_id)
        if not payload:
            return (False, 'payload build failed')
        hdrs = {'Expect': '100-continue', 'Authorization': f'Bearer {jwt_token}', 'X-Unity-Version': '2018.4.12f1', 'X-GA': 'v1 1', 'ReleaseVersion': 'OB55', 'Content-Type': 'application/octet-stream', 'User-Agent': 'UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)', 'Host': base_url.replace('https://', '').split('/')[0], 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
        r = await client.post(base_url.rstrip('/') + '/RequestJoinClan', headers=hdrs, content=payload, timeout=15.0)
        print_info(f'[CLAN] Join status: {r.status_code} | Region: {region} | Host: {base_url}')
        if r.status_code == 200:
            print_success(f'[CLAN] Join request sent for clan {clan_id}')
            return (True, '')
        return (False, r.text.strip()[:120])
    except Exception as e:
        print_error(f'[CLAN] Join error: {e}')
        return (False, str(e))

async def _process_social_packet(raw_bytes, account_data, tag='MAIN'):
    try:
        hex_data = raw_bytes.hex()
        candidates = []
        if len(raw_bytes) >= 6:
            plen = raw_bytes[4]
            if 0 < plen <= len(raw_bytes) - 5:
                try:
                    inner = bytes(raw_bytes[5:5 + plen])
                    d0 = decode_protobuf_dict_safe(inner) or _wrap_manual(inner)
                    if d0:
                        candidates.append((5, d0))
                except Exception:
                    pass
        for off in [5, 6, 10, 8, 12, 4, 0]:
            if off >= len(hex_data):
                continue
            try:
                inner = bytes.fromhex(hex_data[off:])
            except Exception:
                continue
            decoded = decode_protobuf_dict_safe(inner) or _wrap_manual(inner)
            if decoded:
                candidates.append((off, decoded))
        if not candidates:
            return
        candidates.sort(key=lambda x: len(x[1]) if isinstance(x[1], dict) else 0, reverse=True)
        best_off, decoded = candidates[0]

        def _v(c, k):
            if not isinstance(c, dict):
                return None
            v = c.get(k) if k in c else c.get(str(k))
            if isinstance(v, dict) and 'data' in v:
                return v['data']
            return v
        f5w = decoded.get('5') or decoded.get(5) if isinstance(decoded, dict) else None
        f5 = f5w['data'] if isinstance(f5w, dict) and 'data' in f5w else f5w
        target = None
        if isinstance(f5, dict):
            for fk in [1, 2, 3, 4, 6]:
                c = _v(f5, fk)
                if c and str(c).isdigit() and (6 <= len(str(c)) <= 15):
                    target = str(c)
                    break
        if not target:
            return
        own = str(account_data.get('account_id', '')) if account_data else ''
        if own and target == own:
            return
        if not _accept_friend_request or not account_data:
            return
        jwt = account_data.get('token')
        srv = account_data.get('server_url')
        rel = account_data.get('release_version')
        own_id = account_data.get('account_id')
        if not (jwt and srv and rel and own_id):
            return
        url = f"{srv.rstrip('/')}/ConfirmFriendRequest"
        fields = {'1': int(target), '2': int(own_id)}
        try:
            payload = bytes.fromhex(encrypt_api(create_proto(fields).hex()))
            hdrs = {'authorization': f'Bearer {jwt}', 'host': srv.replace('https://', '').replace('http://', '').split('/')[0], 'x-ga': 'v1 1', 'content-type': 'application/x-www-form-urlencoded', 'accept-encoding': 'deflate, gzip', 'releaseversion': f'{rel}', 'user-agent': 'UnityPlayer/2022.3.47f1', 'accept': '*/*', 'x-unity-version': '2022.3.47f1'}
            r = await client.post(url, headers=hdrs, content=payload, timeout=8.0)
            if r.status_code == 200 and len(r.content) > 0:
                print_success(f'[FRIEND-{tag}]  {target}')
        except Exception:
            pass
    except Exception:
        pass

def _wrap_manual(inner):
    try:
        alt = _decode_proto_manual(inner)
        if alt and len(alt) > 0:
            return {str(k): {'data': v} for k, v in alt.items()}
    except Exception:
        pass
    return None

def _raw_fields_multi(data: bytes) -> dict:
    out = {}
    offset = 0
    data_len = len(data)
    while offset < data_len:
        header = 0
        shift = 0
        while offset < data_len:
            b = data[offset]
            offset += 1
            header |= (b & 127) << shift
            if not b & 128:
                break
            shift += 7
            if shift > 28:
                break
        if header == 0:
            break
        fn = header >> 3
        wt = header & 7
        if wt == 0:
            v = 0
            shift = 0
            while offset < data_len:
                b = data[offset]
                offset += 1
                v |= (b & 127) << shift
                if not b & 128:
                    break
                shift += 7
        elif wt == 2:
            ln = 0
            shift = 0
            while offset < data_len:
                b = data[offset]
                offset += 1
                ln |= (b & 127) << shift
                if not b & 128:
                    break
                shift += 7
            if ln > data_len - offset:
                break
            v = bytes(data[offset:offset + ln])
            offset += ln
        elif wt == 5:
            v = bytes(data[offset:offset + 4])
            offset += 4
        elif wt == 1:
            v = bytes(data[offset:offset + 8])
            offset += 8
        else:
            break
        out.setdefault(fn, []).append(v)
    return out

def _parse_team_roster(inner: bytes):
    team_code = None
    uids = set()
    try:
        top = _raw_fields_multi(inner)
        subcmd = top.get(4, [None])[0]
        team_objs = []
        for f5 in top.get(5, []):
            if not isinstance(f5, (bytes, bytearray)):
                continue
            mf = _raw_fields_multi(bytes(f5))
            team_objs.append(mf)
            for f1 in mf.get(1, []):
                if isinstance(f1, (bytes, bytearray)):
                    sub_f1 = _raw_fields_multi(bytes(f1))
                    if subcmd == 12:
                        for v in sub_f1.get(1, []):
                            if isinstance(v, int) and v > 100000:
                                uids.add(str(v))
                    else:
                        team_objs.append(sub_f1)
        for obj in team_objs:
            for code_b in obj.get(11, []):
                if isinstance(code_b, (bytes, bytearray)):
                    s = bytes(code_b).decode('utf-8', 'ignore').strip()
                    if s.isdigit() and len(s) == 7:
                        team_code = s
            for m in obj.get(6, []):
                if isinstance(m, (bytes, bytearray)):
                    mm = _raw_fields_multi(bytes(m))
                    for v in mm.get(1, []):
                        if isinstance(v, int) and v > 100000:
                            uids.add(str(v))
                            break
    except Exception:
        pass
    return (team_code, uids)

async def _handle_team_invite(hex_data, pl, uid_str, current_account_data, current_key, current_iv, writer, ts=None):
    ts = ts or _team_state
    try:
        if DEBUG_TEAM_PACKETS:
            print_info(f'[TEAM-IN {uid_str}] len={pl} hex={hex_data[:80]}')
        try:
            for _roff in (10, 8, 6):
                if len(hex_data) <= _roff + 8:
                    continue
                try:
                    _tc, _uids = _parse_team_roster(bytes.fromhex(hex_data[_roff:]))
                except Exception:
                    continue
                if _tc:
                    async with ts['lock']:
                        if not ts.get('team_code'):
                            ts['team_code'] = _tc
                for _u in _uids:
                    await _team_member_join(_u, ts=ts, confirmed=True)
                if _tc or _uids:
                    break
        except Exception:
            pass
        candidates = []
        for off in [10, 8, 6, 12, 14, 4, 16, 0, 20, 2]:
            if off >= len(hex_data) or len(hex_data) - off < 4:
                continue
            try:
                inner = bytes.fromhex(hex_data[off:])
            except Exception:
                continue
            alt = _decode_proto_manual(inner)
            if alt and len(alt) >= 2:
                candidates.append((off, 'manual', {str(k): {'data': v} for k, v in alt.items()}))
                break
            dec = decode_protobuf_dict_safe(inner)
            if dec and isinstance(dec, dict) and (len(dec) > 0):
                candidates.append((off, 'parser', dec))
                if len(dec) >= 2:
                    break
        if not candidates:
            return False
        candidates.sort(key=lambda x: len(x[2]) if isinstance(x[2], dict) else 0, reverse=True)
        best_off, decoder, dec = candidates[0]
        if DEBUG_TEAM_PACKETS:
            print_info(f'[TEAM-IN {uid_str}] decoded@{best_off}/{decoder} fields={list(dec.keys())[:20]}')

        def _unwrap(d, keys):
            if not isinstance(d, dict):
                return None
            for k in keys:
                v = d.get(k) if k in d else d.get(str(k))
                if isinstance(v, dict) and 'data' in v:
                    return v['data']
                if isinstance(v, dict):
                    return v
            return None
        target_dict = None
        for kp in [['5'], ['4'], ['6'], ['2'], ['1']]:
            u = _unwrap(dec, kp)
            if isinstance(u, dict) and len(u) >= 3:
                target_dict = u
                if DEBUG_TEAM_PACKETS:
                    print_info(f'[TEAM-IN {uid_str}] nested@{kp[0]}')
                break
        if target_dict is None:
            target_dict = dec

        def _g(d, k):
            if not isinstance(d, dict):
                return None
            v = d.get(k) if k in d else d.get(str(k))
            if isinstance(v, dict) and 'data' in v:
                return v['data']
            if isinstance(v, dict):
                for kk in ['1', '2', '3', '4', '5', '6', '7', '8']:
                    vv = v.get(kk) if kk in v else v.get(int(kk))
                    if isinstance(vv, dict) and 'data' in vv:
                        return vv['data']
            return v
        async with ts['members_lock']:
            confirmed_in_team = uid_str in ts.get('confirmed_members', set())

        def _is_valid_group_id(val):
            if not isinstance(val, str):
                return False
            s = val.strip()
            if not 16 <= len(s) <= 48:
                return False
            if s.startswith(('a_', 'http', 'OB', 'IDC', 'com.')):
                return False
            return True
        group_id = None
        for k in list(target_dict.keys()):
            c = _g(target_dict, k)
            if _is_valid_group_id(c):
                group_id = c
                if DEBUG_TEAM_PACKETS or not confirmed_in_team:
                    print_success(f'[TEAM-IN {uid_str}]  group_id@f{k}: {c[:24]}...')
                break
        if not group_id:
            for k in list(dec.keys()):
                c = _g(dec, k)
                if _is_valid_group_id(c):
                    group_id = c
                    if DEBUG_TEAM_PACKETS or not confirmed_in_team:
                        print_success(f'[TEAM-IN {uid_str}]  group_id@root.f{k}: {c[:24]}...')
                    break
        all_f = list(target_dict.keys()) + list(dec.keys())
        tc = None
        for k in all_f:
            c = _g(target_dict, k) or _g(dec, k)
            if c and str(c).isdigit() and (len(str(c)) == 7):
                tc = str(c)
                break
        if tc:
            async with ts['lock']:
                prev_tc = ts.get('team_code')
                ts['team_code'] = tc
            if prev_tc != tc or DEBUG_TEAM_PACKETS:
                print_success(f'[TEAM-IN {uid_str}]  Team Code: {tc}')
        own_acc = str(current_account_data.get('account_id')) if current_account_data else None
        async with ts['lock']:
            known_peers = set(ts.get('peers', {}).keys()) | set(ts.get('known_uids', set()))
            ldr_uid = ts.get('leader_uid')
        inviter = None
        candidates_uid = []
        for k in all_f:
            c = _g(target_dict, k) or _g(dec, k)
            cs = str(c) if c is not None else ''
            if cs.isdigit() and 8 <= len(cs) <= 15 and (cs != uid_str) and (cs != own_acc) and (cs != tc):
                candidates_uid.append(cs)
        if ldr_uid and ldr_uid in candidates_uid:
            inviter = ldr_uid
        else:
            for cs in candidates_uid:
                if cs in known_peers:
                    inviter = cs
                    break
        if not inviter and ldr_uid and (ldr_uid != uid_str):
            inviter = ldr_uid
        elif not inviter and candidates_uid:
            inviter = candidates_uid[0]
        is_member = ldr_uid != uid_str
        if inviter and group_id and is_member:
            if confirmed_in_team:
                return True
            cur_ep = int(ts.get('epoch', 0))
            last_map = ts.setdefault('last_accept', {})
            prev_ts = last_map.get((uid_str, cur_ep, group_id), 0.0)
            if time.time() - prev_ts < 2.5:
                return True
            last_map[uid_str, cur_ep, group_id] = time.time()
            print_success(f'[TEAM-IN {uid_str}]  ACCEPT: inviter={inviter} group={group_id[:16]}...')
            accepted = False
            _reg = str(current_account_data.get('region', 'BD')) if isinstance(current_account_data, dict) else 'BD'
            _gv = str(current_account_data.get('client_version', '1.132.21')) if isinstance(current_account_data, dict) else '1.132.21'
            for attempt in range(3):
                try:
                    acc = accept_team_invite(int(inviter), group_id, current_key, current_iv, region=_reg, game_version=_gv)
                    if writer and (not writer.is_closing()):
                        writer.write(acc)
                        await writer.drain()
                        try:
                            own_id = current_account_data.get('account_id', uid_str) if isinstance(current_account_data, dict) else uid_str
                            rdy = ready_for_game(int(own_id), current_key, current_iv, region=_reg)
                            writer.write(rdy)
                            await writer.drain()
                        except Exception:
                            pass
                        print_success(f'[SQUAD] {uid_str} accepted invite')
                        accepted = True
                        break
                except Exception as e:
                    print_warning(f'[SQUAD] {uid_str} accept err #{attempt + 1}: {e}')
                await asyncio.sleep(0.1)
            if accepted:
                await _team_member_join(uid_str, ts=ts, confirmed=False)
            return True
        return False
    except Exception as e:
        print_warning(f'[TEAM-IN {uid_str}] error: {e}')
        return False

async def _close_writer_fast(writer):
    if not writer:
        return
    try:
        writer.close()
        await asyncio.wait_for(writer.wait_closed(), timeout=0.35)
    except Exception:
        pass


# ==================== CS RANKED MATCH ENTRY & UDP (from app.py) ====================
CS_AUTH_AES_KEY = bytes([0x19, 0x47, 0xB9, 0x74, 0xD9, 0x73, 0xF3, 0x7F,
                         0x42, 0x06, 0x01, 0x38, 0x42, 0x00, 0x10, 0x30])
CS_AUTH_AES_IV = bytes([0x28, 0x7F, 0xCA, 0x7A, 0xF9, 0x67, 0xF3, 0x7A,
                        0x65, 0x02, 0x01, 0x10, 0x40, 0x40, 0x00, 0x30])
CS_AUTH_CMD = 0x65

CS_MOVE_HZ = 10.0
CS_MOVE_INTERVAL = 1.0 / CS_MOVE_HZ
CS_DASH_VEL = 515
CS_STEP_PER_TICK = 515.0
CS_STICK_DIST = 150.0
CS_CHASE_Y_LERP = 0.5
CS_POSE_STANDING = 0
CS_POSE_DASHING = 2
CS_CMD_PLAYER_STATE_UPLOAD = 2001
CS_CHAT_FOLLOW_TRIGGERS = (1, 2)
CS_STUCK_TRIGGER = 2.0
CS_BLOCKED_TICKS = 4
CS_SIDESTEP_DIST = 180.0
CS_SIDESTEP_HOLD = 0.8
CS_REGROUP_RADIUS = 700.0
CS_REGROUP_WEIGHT = 0.6
CS_JHUND_MAX_AGE = 10.0
CS_JHUND_DASH_DIST = 6000.0
CS_JHUND_SLOT_MIN = 120.0
CS_JHUND_SLOT_MAX = 260.0
CS_LEADER_DEADZONE = 220.0
CS_HDR_RELIABLE = 10
CS_UDP_HEAD_AND_ENCRY_SIZE = 40
CS_MTU_LIMIT = 1300


def _cs_auth_region_byte(region):
    reg = str(region or "IND").upper()
    if reg == "IND":
        return 0x14
    if reg == "BD":
        return 0x19
    return 0x15


async def cs_build_auth_datagram(token, account_id, region="BD"):
    payload = token.encode("utf-8") if isinstance(token, str) else token
    p = 16 - (len(payload) % 16)
    data = AES.new(CS_AUTH_AES_KEY, AES.MODE_CBC, CS_AUTH_AES_IV).encrypt(
        payload + bytes([p]) * p
    )
    out = bytearray()
    out.append(CS_AUTH_CMD & 0xFF)
    out.append(_cs_auth_region_byte(region) & 0xFF)
    out += struct.pack(">Q", int(account_id) & 0xFFFFFFFFFFFFFFFF)
    out += struct.pack(">I", int(time.time()) & 0xFFFFFFFF)
    out += struct.pack(">i", len(data))
    out += data
    return bytes(out)


def _cs_put_varint(out, v):
    v = int(v)
    while v >= 0x80:
        out.append((v & 0x7F) | 0x80)
        v >>= 7
    out.append(v & 0x7F)


def _cs_put_zigvarint(out, v):
    z = (int(v) << 1) ^ (int(v) >> 63)
    _cs_put_varint(out, z & 0xFFFFFFFFFFFFFFFF)


def _cs_put_string(out, s):
    raw = s.encode("utf-8") if isinstance(s, str) else s
    _cs_put_zigvarint(out, len(raw))
    out += raw


def _cs_put_float(o, f):
    bits = struct.unpack("<I", struct.pack("<f", f))[0]
    _cs_put_varint(o, bits)


def _cs_rd_varint(b, p):
    v = i = 0
    while True:
        c = b[p + i]
        v |= (c & 0x7F) << (7 * i)
        i += 1
        if not c & 0x80:
            return v, p + i


def _cs_zag(v):
    return (v >> 1) ^ -(v & 1)


def _cs_tea_encrypt_len(n):
    t = 1 + 2 + n + 7
    r = t % 8
    return t + (8 - r if r else 0)


def _cs_dg_size(token_len, reliable=True):
    zv = bytearray()
    _cs_put_zigvarint(zv, token_len)
    body = len(zv) + token_len
    return (CS_HDR_RELIABLE if reliable else 8) + _cs_tea_encrypt_len(body)


def cs_split_token_bytes(token_bytes):
    n = len(token_bytes)
    raw = int(n * 0.85)
    p1 = raw - (raw % 40)
    while CS_UDP_HEAD_AND_ENCRY_SIZE + _cs_dg_size(p1) > CS_MTU_LIMIT and p1 > 40:
        p1 -= 40
    return token_bytes[:p1], token_bytes[p1:]


def cs_build_join_info_head(account_id, game_mode=15, match_mode=1, map_id=1,
                            country="IN", client_version="1.132.21",
                            client_version_code="2019121229",
                            client_url=("csoversea.stronghold.freefiremobile.com;"
                                        "0.0.0.0;34.126.76.45;34.87.177.14;"
                                        "34.87.170.230;35.185.183.57"),
                            room_id=0, match_id=0,
                            drift_bottle_owner_id=0, drift_bottle_owner_name="",
                            enable_antihack_tick=1, friend_count=0,
                            client_ip="", client_fingerprint="",
                            session_tag=0, is_emulator=1):
    room = int(match_id or room_id)
    b = bytearray()
    _cs_put_varint(b, int(account_id))
    _cs_put_varint(b, room)
    b.append(1)
    b.append(int(game_mode) & 0xFF)
    _cs_put_varint(b, room)
    b.append(int(map_id) & 0xFF)
    b.append(0)
    _cs_put_varint(b, 0)
    _cs_put_varint(b, 0)
    b.append(0)
    b.append(int(is_emulator) & 0xFF)
    b.append(0)
    b.append(1)
    b.append(2)
    b.append(3)
    b.append(int(enable_antihack_tick) & 0xFF)
    b.append(1)
    _cs_put_string(b, country)
    _cs_put_varint(b, 0)
    b.append(1)
    b.append(int(map_id) & 0xFF)
    b.append(0)
    b.append(int(game_mode) & 0xFF)
    b.append(1)
    b.append(0)
    b.append(4)
    _cs_put_string(b, client_version)
    _cs_put_string(b, client_version_code)
    _cs_put_string(b, client_url)
    b.append(0)
    b.append(0)
    _cs_put_varint(b, int(friend_count))
    b.append(0)
    _cs_put_varint(b, int(drift_bottle_owner_id))
    _cs_put_string(b, drift_bottle_owner_name or "")
    b.append(1)
    _cs_put_string(b, "")
    _cs_put_string(b, "")
    b.append(0)
    _cs_put_varint(b, 0)
    _cs_put_varint(b, 0)
    b.append(0)
    b.append(0)
    b.append(0)
    _cs_put_varint(b, 0)
    _cs_put_string(b, "")
    _cs_put_varint(b, 0)
    b.append(0)
    b.append(1)
    b.append(0)
    b.append(0)
    _cs_put_varint(b, 0)
    _cs_put_varint(b, 0)
    b.append(0)
    b.append(1)
    _cs_put_string(b, "")
    _cs_put_varint(b, 0)
    b.append(0)
    b.append(0)
    b.append(0)
    b.append(int(match_mode) & 0xFF)
    b.append(0)
    _cs_put_varint(b, int(session_tag))
    b.append(2)
    b.append(0)
    _cs_put_string(b, client_ip or "")
    _cs_put_string(b, client_fingerprint or "")
    return bytes(b)


def cs_build_join_post_body(account_id, token_part2, **kw):
    body = bytearray()
    body += cs_build_join_info_head(account_id, **kw)
    _cs_put_string(body, token_part2)
    return bytes(body)


async def cs_build_join_match_startup(join_token, udp_key, match_code, account_id, block_val,
                                      server_ip="", region="BD",
                                      client_version="1.132.21",
                                      client_version_code="2019121229",
                                      access_token="",
                                      match_id=0, country="IN",
                                      map_id=1, game_mode=15, match_mode=1,
                                      session_tag=1278589413835197280,
                                      client_fingerprint="9d67415eabba1e0ef26058ca1019e5e2b95bf69004bca58391aeac64dcde6026"):
    join_token = join_token.strip()
    udp_key_b = bytes.fromhex(udp_key)
    match_code_l = [int(c) for c in str(match_code).strip()]
    enc_token = join_token.encode("utf-8") if isinstance(join_token, str) else join_token
    part1, part2 = cs_split_token_bytes(enc_token)
    prepare_body = bytearray()
    _cs_put_string(prepare_body, part1)
    prepare_pkt = _sync_build_packet(0x5E, match_code_l, 2, 447, 0, 1,
                                     bytes(prepare_body), udp_key_b).hex()
    post_body = cs_build_join_post_body(
        account_id, part2,
        game_mode=game_mode, match_mode=match_mode, map_id=map_id,
        country=country,
        client_version=client_version,
        client_version_code=client_version_code,
        match_id=int(match_id or block_val),
        client_ip=server_ip.split(":")[0] if server_ip else "127.0.0.1",
        session_tag=session_tag,
        client_fingerprint=client_fingerprint,
    )
    post_pkt = _sync_build_packet(0x5A, match_code_l, 2, 448, 1, 1, post_body, udp_key_b)
    return [prepare_pkt], post_pkt.hex()


def _cs_decode_other_states(body):
    players = {}
    if body is None or len(body) < 4:
        return players
    try:
        count = struct.unpack_from(">H", body, 0)[0]
    except struct.error:
        return players
    if count == 0 or count > 64:
        return players
    p = 2
    for _ in range(count):
        if p >= len(body):
            break
        try:
            sid = body[p]; p += 1
            x, p = _cs_rd_varint(body, p); y, p = _cs_rd_varint(body, p); z, p = _cs_rd_varint(body, p)
            vx, p = _cs_rd_varint(body, p); vy, p = _cs_rd_varint(body, p); vz, p = _cs_rd_varint(body, p)
            yr = body[p]; p += 1; ay = body[p]; p += 1; axz = body[p]; p += 1
            ps = body[p]; p += 1; pp = body[p]; p += 1
            plat, p = _cs_rd_varint(body, p); cus = body[p]; p += 1
        except (IndexError, ValueError):
            break
        pos = (_cs_zag(x), _cs_zag(y), _cs_zag(z))
        if not (1 <= sid <= 64) or any(abs(v) > 4000000 for v in pos):
            break
        players[sid] = {
            "pos": pos,
            "vel": (_cs_zag(vx), _cs_zag(vy), _cs_zag(vz)),
            "yrot": yr, "aim_y": ay, "aim_xz": axz,
            "physx_state": ps, "physx_pose": pp,
            "platform": plat, "custom": cus,
        }
    return players


def _cs_decode_my_state(body):
    if body is None or len(body) < 4:
        return None
    try:
        if body[:2] == b"\x00\x02":
            p = 3
        else:
            p = 0
            _pid, p = _cs_rd_varint(body, p)
        x, p = _cs_rd_varint(body, p)
        y, p = _cs_rd_varint(body, p)
        z, p = _cs_rd_varint(body, p)
    except (IndexError, ValueError):
        return None
    return (_cs_zag(x), _cs_zag(y), _cs_zag(z))


def _cs_decode_player_join(body):
    if body is None or len(body) < 4:
        return None
    try:
        p = 0
        uid, p = _cs_rd_varint(body, p); _s, p = _cs_rd_varint(body, p)
        pid, p = _cs_rd_varint(body, p); rl, p = _cs_rd_varint(body, p)
        n = _cs_zag(rl)
        name = body[p:p + n].decode("utf-8", "replace")
    except (IndexError, ValueError):
        return None
    return uid, pid, name


def _cs_decode_quick_chat(body):
    if body is None or len(body) < 3:
        return None
    try:
        p = 0
        cid, p = _cs_rd_varint(body, p)
        _iid, p = _cs_rd_varint(body, p)
        sender, p = _cs_rd_varint(body, p)
    except (IndexError, ValueError):
        return None
    return cid, sender & 0xFF, sender


def _cs_build_player_state(pid, pos, rot, tdir, vel, aim, ps=0, pp=0, plat=0, ping=0):
    o = bytearray()
    _cs_put_varint(o, pid)
    _cs_put_zigvarint(o, pos[0]); _cs_put_zigvarint(o, pos[1]); _cs_put_zigvarint(o, pos[2])
    _cs_put_zigvarint(o, rot[0]); _cs_put_zigvarint(o, rot[1]); _cs_put_zigvarint(o, rot[2])
    _cs_put_zigvarint(o, tdir[0]); _cs_put_zigvarint(o, tdir[1])
    _cs_put_zigvarint(o, vel[0]); _cs_put_zigvarint(o, vel[1]); _cs_put_zigvarint(o, vel[2])
    o.append(ps & 0xFF); o.append(pp & 0xFF)
    _cs_put_float(o, aim[0]); _cs_put_float(o, aim[1]); _cs_put_float(o, aim[2])
    _cs_put_varint(o, plat); o.append(0); _cs_put_varint(o, ping)
    o.append(0); _cs_put_varint(o, 0); o.append(0)
    return bytes(o)


def _cs_build_c2s_state(pid, pos, rot, tdir, vel, aim, server_time, ps=0, pp=0, ping=0):
    o = bytearray()
    o += _cs_build_player_state(pid, pos, rot, tdir, vel, aim, ps=ps, pp=pp, ping=ping)
    _cs_put_varint(o, server_time & 0xFFFFFFFF)
    return bytes(o)


async def _cs_send_position(loop, sock, remote, udp_key_b, nr, pid, old_pos, new_pos,
                            server_time, aim_yaw=0.0, speed=500, ping=90,
                            order_id=0, encrypted=True):
    new_pos = (int(new_pos[0]), int(new_pos[1]), int(new_pos[2]))
    old_pos = (int(old_pos[0]), int(old_pos[1]), int(old_pos[2]))
    dx = new_pos[0] - old_pos[0]; dz = new_pos[2] - old_pos[2]
    dist = math.sqrt(dx * dx + dz * dz)
    if dist >= 1:
        ux, uz = dx / dist, dz / dist
        velocity = (int(ux * speed), 0, int(uz * speed))
        heading = math.degrees(math.atan2(ux, uz))
        heading = ((heading + 180.0) % 360.0) - 180.0
        rot_c = int(heading * 100)
        tdir = (int(ux * 100), int(uz * 100))
        aim = (ux, 0.0, uz)
        pose = CS_POSE_DASHING
    else:
        velocity = (0, 0, 0)
        rad = math.radians(aim_yaw)
        fx, fz = math.sin(rad), math.cos(rad)
        heading = ((aim_yaw + 180.0) % 360.0) - 180.0
        rot_c = int(heading * 100)
        tdir = (int(fx * 100), int(fz * 100))
        aim = (fx, 0.0, fz)
        pose = CS_POSE_STANDING
    rotation = (rot_c, 0, 0)
    body = _cs_build_c2s_state(pid, new_pos, rotation, tdir, velocity, aim,
                               server_time, ps=0, pp=pose, ping=ping)
    flags = 1 if encrypted else 0
    pkt = _sync_build_packet(0x6A, nr, 0, CS_CMD_PLAYER_STATE_UPLOAD, order_id, flags,
                             body, udp_key_b, encrypted=encrypted)
    try:
        await loop.sock_sendto(sock, pkt, remote)
    except Exception:
        pass



# ═══════════════════════════════════════════════════════════════════
# SKILLUSE.PY INTEGRATION — CS MOVEMENT (INSIDE + ORBIT) & HOMER SKILL
# ═══════════════════════════════════════════════════════════════════
SK_SEND_HZ = 20.0
SK_MOVE_INTERVAL = 1.0 / SK_SEND_HZ
SK_WALK_SPEED = 9000.0
SK_STEP_PER_TICK = SK_WALK_SPEED / SK_SEND_HZ
SK_ZONE_RADIUS_SCALE = 1000.0
SK_ORBIT_RADIUS = 350.0
SK_ORBIT_SPEED = 3.0
SK_ORBIT_START_DIST = 500.0

SK_CMD_PLAYER_JOIN = 101
SK_CMD_DEAD = 107
SK_CMD_SAFE_ZONE = 117
SK_CMD_USE_ACTIVE_SKILL = 248
SK_CMD_QUICK_CHAT = 551
SK_CMD_GRI_SYNC = 1901
SK_CMD_SERVER_TIME = 2000
SK_CMD_MY_STATE = 2001
SK_CMD_OTHER_STATES = 2012
SK_CMD_OTHER_STATES_2014 = 2014

SK_SKILL_ID_CANDIDATES = [5506, 706, 5505, 5507, 1250]
SK_SKILL_COOLDOWN_SEC = 2.0
SK_SKILL_FIRST_DELAY = 0.8


def _sk_uleb(n):
    if n < 0:
        n &= 0xFFFFFFFFFFFFFFFF
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            break
    return bytes(out)


def _sk_sint16(v):
    v = int(v) & 0xFFFF
    if v > 0x7FFF:
        v -= 0x10000
    return v.to_bytes(2, "little", signed=True)


def _sk_crc16(data):
    crc = 0xFFFF
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) if (crc & 0x8000) else (crc << 1)
            crc &= 0xFFFF
    return crc


class HomorSkill:
    def __init__(self, skill_id=None, cooldown=SK_SKILL_COOLDOWN_SEC, first_delay=SK_SKILL_FIRST_DELAY):
        self.skill_id = int(skill_id) if skill_id else SK_SKILL_ID_CANDIDATES[0]
        self.cooldown = float(cooldown)
        self.first_delay = float(first_delay)
        self._last_cast = 0.0
        self._candidate_idx = 0
        self._accepted_skill = None
        self.target_id = 0
        self._aim = {"x": 0, "y": 0, "z": 0}
        self.fire_count = 0
        self.skill_used = {}

    def rotate_skill_id(self):
        if self._accepted_skill:
            self.skill_id = self._accepted_skill
            return
        self._candidate_idx = (self._candidate_idx + 1) % len(SK_SKILL_ID_CANDIDATES)
        self.skill_id = SK_SKILL_ID_CANDIDATES[self._candidate_idx]

    def mark_accepted(self, skill_id=None):
        if skill_id:
            self._accepted_skill = int(skill_id)
            self.skill_id = int(skill_id)
        else:
            self._accepted_skill = int(self.skill_id)

    def set_aim(self, x=None, y=None, z=None):
        if x is not None:
            self._aim["x"] = int(x)
        if y is not None:
            self._aim["y"] = int(y)
        if z is not None:
            self._aim["z"] = int(z)

    def build_packet_body(self, player_id, tick=0, target_id=0):
        body = bytearray()
        body += _sk_uleb(int(player_id))
        body += _sk_uleb(int(self.skill_id))
        body += _sk_uleb(int(self._aim["x"]))
        body += _sk_uleb(int(self._aim["y"]))
        body += _sk_uleb(int(self._aim["z"]))
        body += _sk_sint16(0)
        body += _sk_sint16(0)
        body += _sk_sint16(0)
        tid = int(target_id) if target_id else int(self.target_id or 0)
        body += _sk_uleb(tid)
        body += _sk_crc16(bytes(body)).to_bytes(2, "big")
        return bytes(body)

    def should_cast(self, now, joined_at):
        if joined_at is None:
            return False
        if (now - joined_at) < self.first_delay:
            return False
        if (now - self._last_cast) < self.cooldown:
            return False
        return True

    def mark_cast(self, now, sid=None):
        self._last_cast = now
        self.fire_count += 1
        if sid:
            self.skill_used[sid] = self.skill_used.get(sid, 0) + 1
        if not self._accepted_skill:
            self.rotate_skill_id()


def _sk_put_varint(out, v):
    v = int(v)
    while v >= 0x80:
        out.append((v & 0x7F) | 0x80)
        v >>= 7
    out.append(v & 0x7F)


def _sk_put_zigvarint(out, v):
    z = (int(v) << 1) ^ (int(v) >> 63)
    _sk_put_varint(out, z & 0xFFFFFFFFFFFFFFFF)


def _sk_put_float_bits(out, f):
    _sk_put_varint(out, struct.unpack("<I", struct.pack("<f", float(f)))[0])


def _sk_rd_varint(b, p):
    v = i = 0
    while True:
        c = b[p + i]
        v |= (c & 0x7F) << (7 * i)
        i += 1
        if not c & 0x80:
            return v, p + i


def _sk_zag(v):
    return (v >> 1) ^ -(v & 1)


def _sk_build_player_state_upload(pid, pos, rot, tdir, vel, aim, st,
                                  ps=0, pp=0, plat=0, lg=0, ping=0,
                                  jump=0, slide=0, custom=0):
    o = bytearray()
    _sk_put_varint(o, int(pid))
    _sk_put_zigvarint(o, pos[0]); _sk_put_zigvarint(o, pos[1]); _sk_put_zigvarint(o, pos[2])
    _sk_put_zigvarint(o, rot[0]); _sk_put_zigvarint(o, rot[1]); _sk_put_zigvarint(o, rot[2])
    _sk_put_zigvarint(o, tdir[0]); _sk_put_zigvarint(o, tdir[1])
    _sk_put_zigvarint(o, vel[0]); _sk_put_zigvarint(o, vel[1]); _sk_put_zigvarint(o, vel[2])
    o.append(ps & 0xFF); o.append(pp & 0xFF)
    _sk_put_float_bits(o, aim[0]); _sk_put_float_bits(o, aim[1]); _sk_put_float_bits(o, aim[2])
    _sk_put_varint(o, plat); o.append(1 if lg else 0)
    _sk_put_varint(o, ping); o.append(jump & 0xFF)
    _sk_put_varint(o, slide); o.append(custom & 0xFF)
    _sk_put_varint(o, st & 0xFFFFFFFF)
    return bytes(o)


def _sk_parse_player_join(body):
    if body is None or len(body) < 4:
        return None
    try:
        p = 0
        uid, p = _sk_rd_varint(body, p); _s, p = _sk_rd_varint(body, p)
        pid, p = _sk_rd_varint(body, p); rl, p = _sk_rd_varint(body, p)
        n = _sk_zag(rl)
        name = body[p:p + n].decode("utf-8", "replace")
    except (IndexError, ValueError):
        return None
    return uid, pid, name


def _sk_decode_my_state(body):
    if body is None or len(body) < 6:
        return None
    try:
        p = 0
        _mt, p = _sk_rd_varint(body, p); _c, p = _sk_rd_varint(body, p); p += 1
        x, p = _sk_rd_varint(body, p); y, p = _sk_rd_varint(body, p); z, p = _sk_rd_varint(body, p)
    except (IndexError, ValueError):
        return None
    return (_sk_zag(x), _sk_zag(y), _sk_zag(z))


def _sk_decode_players_v2(body):
    players = {}
    if body is None or len(body) < 4:
        return players
    p = 2
    while p < len(body) - 1:
        try:
            sid = body[p]; p += 1
            x, p = _sk_rd_varint(body, p); y, p = _sk_rd_varint(body, p); z, p = _sk_rd_varint(body, p)
            vx, p = _sk_rd_varint(body, p); vy, p = _sk_rd_varint(body, p); vz, p = _sk_rd_varint(body, p)
            yr = body[p]; p += 1
            ay = body[p]; p += 1
            axz = body[p]; p += 1
            ps = body[p]; p += 1
            pp = body[p]; p += 1
            _pl, p = _sk_rd_varint(body, p)
            _c = body[p]; p += 1
        except (IndexError, ValueError):
            break
        pos = (_sk_zag(x), _sk_zag(y), _sk_zag(z))
        if not (1 <= sid <= 64):
            break
        if any(abs(v) > 4000000 for v in pos):
            break
        players[sid] = {
            "pos": pos, "vel": (_sk_zag(vx), _sk_zag(vy), _sk_zag(vz)),
            "yrot": yr, "aim_y": ay, "aim_xz": axz,
            "physx_state": ps, "physx_pose": pp,
        }
    return players


def _sk_decode_server_time(body):
    if not body:
        return None
    try:
        tick, p = _sk_rd_varint(body, 0)
        phase = body[p] if p < len(body) else 0
    except (IndexError, ValueError):
        return None
    return tick, phase


def _sk_read_vec2pos(b, p):
    x, p = _sk_rd_varint(b, p); z, p = _sk_rd_varint(b, p)
    return (_sk_zag(x), _sk_zag(z)), p


def _sk_decode_safezone(body):
    if not body:
        return None
    try:
        p = 0
        stage = body[p]; p += 1
        oc, p = _sk_read_vec2pos(body, p); orad, p = _sk_rd_varint(body, p)
        ic, p = _sk_read_vec2pos(body, p); irad, p = _sk_rd_varint(body, p)
        _t, p = (body[p] if p < len(body) else 0), p + 1
        st, p = _sk_rd_varint(body, p); et, p = _sk_rd_varint(body, p)
    except (IndexError, ValueError):
        return None
    return {"stage": stage, "outer_center": oc, "outer_radius": orad,
            "inner_center": ic, "inner_radius": irad, "start": st, "end": et}


def _sk_parse_gri_block(body):
    if body is None or len(body) < 2:
        return {}
    try:
        bl = struct.unpack_from("<H", body, 0)[0]
    except struct.error:
        return {}
    p = 2
    end = min(2 + bl, len(body))
    fields = {}
    while p < end:
        fid = body[p]; p += 1
        if p >= end:
            break
        try:
            v, p = _sk_rd_varint(body, p)
        except (IndexError, ValueError):
            break
        fields[fid] = v
    return fields


def _sk_get_match_phase(body):
    fields = _sk_parse_gri_block(body)
    if 3 not in fields:
        return None
    v = fields[3]
    if v < 0x10000:
        return None
    return (v >> 16) & 0xFFFF, fields.get(2), (v >> 32) & 0xFFFFFFFF, v & 0xFFFF


class MovementState:
    def __init__(self, aid, team_uids=None, bot_index=0):
        self.account_id = int(aid)
        self.bot_index = int(bot_index)
        self.team_uids = set(int(x) for x in (team_uids or []) if int(x) != int(aid))
        self.my_id = None
        self.my_short = None
        self.my_pos = None
        self.target_pos = None
        self.target_fid = 0
        self.target_sid = 0
        self.target_uid = 0
        self.target_name = "?"
        self.zone_center = None
        self.zone_radius = 0.0
        self.phase = None
        self.round_no = None
        self.server_tick = None
        self.tick_local = None
        self.tick_rate = 30.0
        self.joined_at = None
        self.homer = HomorSkill()
        self._fallback_pid = (int(aid) & 0xFFFF) | 0x10000000
        self._movement_offset = [0.0, 0.0, 0.0]
        self.players_by_short = {}
        self.enemies_seen = set()
        self.team_skipped = 0
        self.target_changes = 0
        self.stuck_count = 0
        self.orbit_angle = random.uniform(0, 2 * math.pi)
        self.orbit_active = False

    def set_identity(self, fid):
        self.my_id = int(fid)
        self.my_short = self.my_id & 0xFF
        if self.joined_at is None:
            self.joined_at = time.time()

    def add_player(self, fid, uid, name):
        self.players_by_short[int(fid) & 0xFF] = {"fid": int(fid), "uid": int(uid), "name": name}

    def is_teammate(self, rec):
        if rec is None:
            return False
        if rec["uid"] in self.team_uids:
            return True
        if self.my_id is not None:
            if ((rec["fid"] >> 24) & 0xFF) == ((self.my_id >> 24) & 0xFF):
                return True
        return False

    def seed_my_pos(self, pos):
        if self.my_pos is None:
            self.my_pos = pos
        else:
            self.my_pos = (int(pos[0]), int(pos[1]), int(pos[2]))
        self._movement_offset = [0.0, 0.0, 0.0]

    def advance_pos(self, dx, dz):
        if self.my_pos is None:
            return
        self._movement_offset[0] += dx
        self._movement_offset[2] += dz

    def get_render_pos(self):
        if self.my_pos is None:
            return None
        bx, by, bz = self.my_pos
        ox, oy, oz = self._movement_offset
        return (int(bx + ox), int(by + oy), int(bz + oz))

    def sync_clock(self, tick, now):
        if self.server_tick is not None and self.tick_local is not None:
            dt = now - self.tick_local
            dtick = tick - self.server_tick
            if dt > 0.5 and 0 < dtick < 10000:
                self.tick_rate = self.tick_rate * 0.7 + (dtick / dt) * 0.3
        self.server_tick = tick
        self.tick_local = now

    def server_time(self, now):
        if self.server_tick is None:
            if self.joined_at is None:
                return 0
            return int((now - self.joined_at) * 1000.0) & 0xFFFFFFFF
        elapsed = now - self.tick_local
        ticks = self.server_tick + elapsed * self.tick_rate
        return int(ticks * 1000.0 / self.tick_rate) & 0xFFFFFFFF

    def effective_pid(self):
        return self.my_id if self.my_id is not None else self._fallback_pid


class MovementPlanner:
    def __init__(self):
        self.step = float(SK_STEP_PER_TICK)
        self.max_step = float(SK_STEP_PER_TICK * 1.5)
        self._heading = random.uniform(0, 360)
        self._time_offset = random.uniform(0, 1000)
        self._stuck_until = 0.0
        self._stuck_heading = None
        self._last_pos = None
        self._last_pos_time = 0.0

    def next_yaw(self):
        self._heading = (self._heading + 30.0) % 360.0
        return self._heading

    def plan(self, st, now):
        pos = st.get_render_pos()
        if pos is None:
            pos = (128749, 15456, 590657)
            st.my_pos = pos

        if self._last_pos is not None and (now - self._last_pos_time) >= 1.0:
            moved = math.hypot(pos[0] - self._last_pos[0], pos[2] - self._last_pos[2])
            if moved < 40.0:
                st.stuck_count += 1
                self._stuck_until = now + 1.2
                self._stuck_heading = random.uniform(0, 360)
                st._movement_offset[0] += random.uniform(-800, 800)
                st._movement_offset[2] += random.uniform(-800, 800)
        self._last_pos = pos
        self._last_pos_time = now

        if now < self._stuck_until and self._stuck_heading is not None:
            angle = math.radians(self._stuck_heading)
            step = self.step * 1.2
            ddx = step * math.cos(angle)
            ddz = step * math.sin(angle)
            self._heading = self._stuck_heading
            return (int(pos[0] + ddx), pos[1], int(pos[2] + ddz)), ddx, ddz, 0.0

        if st.target_pos is not None:
            dx = st.target_pos[0] - pos[0]
            dz = st.target_pos[2] - pos[2]
            dist = math.sqrt(dx * dx + dz * dz)

            if dist > SK_ORBIT_START_DIST:
                st.orbit_active = False
                step = self.max_step
                move = min(step, dist)
                ux = dx / dist
                uz = dz / dist
                ddx = ux * move
                ddz = uz * move
                self._heading = math.degrees(math.atan2(dz, dx)) % 360.0
                return (int(pos[0] + ddx), pos[1], int(pos[2] + ddz)), ddx, ddz, dist
            else:
                st.orbit_active = True
                st.orbit_angle += SK_ORBIT_SPEED * (1.0 / SK_SEND_HZ)
                orbit_x = st.target_pos[0] + SK_ORBIT_RADIUS * math.cos(st.orbit_angle)
                orbit_z = st.target_pos[2] + SK_ORBIT_RADIUS * math.sin(st.orbit_angle)
                odx = orbit_x - pos[0]
                odz = orbit_z - pos[2]
                odist = math.sqrt(odx * odx + odz * odz)
                if odist > 1.0:
                    step = min(self.max_step, odist)
                    ux = odx / odist
                    uz = odz / odist
                    ddx = ux * step
                    ddz = uz * step
                    self._heading = math.degrees(math.atan2(odz, odx)) % 360.0
                    return (int(pos[0] + ddx), pos[1], int(pos[2] + ddz)), ddx, ddz, dist
                return (int(pos[0]), pos[1], int(pos[2])), 0.0, 0.0, dist

        aim = None
        if st.zone_center is not None and st.zone_radius > 0:
            dx = pos[0] - st.zone_center[0]
            dz = pos[2] - st.zone_center[2]
            if math.sqrt(dx * dx + dz * dz) > st.zone_radius * 0.85:
                aim = st.zone_center

        if aim is None:
            angle = (now * 60.0 + self._time_offset) % 360.0
            rad = math.radians(angle)
            radius = 3500.0
            aim = (pos[0] + radius * math.cos(rad), pos[1], pos[2] + radius * math.sin(rad))

        dx = aim[0] - pos[0]
        dz = aim[2] - pos[2]
        dist = math.sqrt(dx * dx + dz * dz)
        if dist < 100.0:
            angle = random.uniform(0, 2 * math.pi)
            step = self.step * random.uniform(0.6, 1.0)
            ddx = step * math.cos(angle)
            ddz = step * math.sin(angle)
            self._heading = math.degrees(angle) % 360.0
            return (int(pos[0] + ddx), pos[1], int(pos[2] + ddz)), ddx, ddz, dist

        step = self.max_step if dist > 10000.0 else self.step
        move = min(step, dist)
        ux = dx / dist
        uz = dz / dist
        ddx = ux * move
        ddz = uz * move
        self._heading = math.degrees(math.atan2(dz, dx)) % 360.0
        return (int(pos[0] + ddx), pos[1], int(pos[2] + ddz)), ddx, ddz, dist


def _sk_build_position_body(pid, new_pos, yaw, st, ddx, ddz, jump=0, slide=0):
    rad = math.radians(yaw)
    sx, sz = math.sin(rad), math.cos(rad)
    aim = (sx, 0.0, sz)
    rot = (int(sx * 100), 0, int(sz * 100))
    dist = math.sqrt(ddx * ddx + ddz * ddz)
    if dist >= 0.5:
        ux, uz = ddx / dist, ddz / dist
        vel = (int(ux * 900), 0, int(uz * 900))
        tdir = (int(ux * 100), int(uz * 100))
        pose = 2
    else:
        vel = (0, 0, 0)
        tdir = (int(sx * 100), int(sz * 100))
        pose = 0
    return _sk_build_player_state_upload(pid, new_pos, rot, tdir, vel, aim, st,
                                         ps=0, pp=pose, ping=50, jump=jump, slide=slide, custom=0)


def sk_dispatch_incoming(cmd, body, st, tag=""):
    if body is None:
        return
    if cmd == SK_CMD_PLAYER_JOIN:
        info = _sk_parse_player_join(body)
        if info is None:
            return
        uid, fid, name = info
        if uid == st.account_id:
            st.set_identity(fid)
        else:
            st.add_player(fid, uid, name)
    elif cmd == SK_CMD_MY_STATE:
        pos = _sk_decode_my_state(body)
        if pos is not None:
            st.seed_my_pos(pos)
    elif cmd in (SK_CMD_OTHER_STATES, SK_CMD_OTHER_STATES_2014):
        players = _sk_decode_players_v2(body)
        if not players:
            return
        my = st.get_render_pos() or (0, 0, 0)
        best_sid = None
        best_d2 = float("inf")
        best_info = None
        for sid, pinfo in players.items():
            if sid == st.my_short:
                continue
            rec = st.players_by_short.get(sid)
            if st.is_teammate(rec):
                st.team_skipped += 1
                continue
            st.enemies_seen.add(sid)
            p = pinfo["pos"]
            dx = p[0] - my[0]
            dz = p[2] - my[2]
            d2 = dx * dx + dz * dz
            if d2 < best_d2:
                best_d2 = d2
                best_sid = sid
                best_info = pinfo
        if best_info is not None and best_sid is not None:
            rec = st.players_by_short.get(best_sid)
            old_fid = st.target_fid
            st.target_pos = best_info["pos"]
            if rec:
                st.target_fid = rec["fid"]
                st.target_uid = rec["uid"]
                st.target_name = rec["name"]
                st.homer.target_id = rec["fid"]
            else:
                st.target_fid = (best_sid & 0xFF) | 0x01000000
                st.target_uid = 0
                st.target_name = f"unknown_{best_sid}"
                st.homer.target_id = st.target_fid
            st.target_sid = int(best_sid)
            if old_fid != st.target_fid:
                st.target_changes += 1
    elif cmd == SK_CMD_SERVER_TIME:
        parsed = _sk_decode_server_time(body)
        if parsed is not None:
            st.sync_clock(parsed[0], time.time())
    elif cmd == SK_CMD_GRI_SYNC:
        parsed = _sk_get_match_phase(body)
        if parsed is not None:
            st.phase = parsed[0]
            st.round_no = parsed[1]
    elif cmd == SK_CMD_SAFE_ZONE:
        zone = _sk_decode_safezone(body)
        if zone:
            c = zone.get("inner_center") or zone.get("outer_center")
            r = zone.get("inner_radius") or zone.get("outer_radius") or 0
            if c and r > 0:
                st.zone_center = (c[0], 0, c[1])
                st.zone_radius = r * SK_ZONE_RADIUS_SCALE


async def sk_movement_loop(loop, sock, remote, ukb, nr, state, stop_evt, tag=""):
    planner = MovementPlanner()
    next_tick = time.time()
    state.my_pos = (128749, 15456, 590657)
    last_skill_log = 0.0

    while not stop_evt.is_set():
        now = time.time()
        if now < next_tick:
            try:
                await asyncio.wait_for(stop_evt.wait(), timeout=next_tick - now)
                break
            except asyncio.TimeoutError:
                pass
            continue
        next_tick += SK_MOVE_INTERVAL
        if next_tick < now:
            next_tick = now + SK_MOVE_INTERVAL

        # ---- HOMER SKILL (skilluse.py instant cast) ----
        try:
            cur = state.get_render_pos()
            if state.target_pos is not None and cur is not None:
                dx = state.target_pos[0] - cur[0]
                dz = state.target_pos[2] - cur[2]
                dist = math.sqrt(dx * dx + dz * dz)
                if state.homer.should_cast(now, state.joined_at):
                    st_tick = state.server_time(now)
                    state.homer.set_aim(
                        x=state.target_pos[0],
                        y=state.target_pos[1],
                        z=state.target_pos[2],
                    )
                    cast_pid = state.effective_pid()
                    body = state.homer.build_packet_body(cast_pid, st_tick, target_id=state.target_fid)
                    for cmd in (1412, 1414, SK_CMD_USE_ACTIVE_SKILL, 250):
                        pkt = _sync_build_packet(0x6B, nr, 0, cmd, None, 1, body, ukb, True)
                        await loop.sock_sendto(sock, pkt, remote)
                    state.homer.mark_cast(now, state.homer.skill_id)
                    if now - last_skill_log > 2.0:
                        last_skill_log = now
                        print_info(f'[HOMER-NEW {tag}] SKILL#{state.homer.fire_count} id={state.homer.skill_id} -> ENEMY sid={state.target_sid} d={int(dist)}u')
        except asyncio.CancelledError:
            raise
        except Exception:
            pass

        # ---- MOVEMENT (skilluse.py fast + INSIDE + orbit) ----
        try:
            _new_pos, ddx, ddz, _dist = planner.plan(state, now)
            state.advance_pos(ddx, ddz)
            st = state.server_time(now)
            yaw = planner.next_yaw()
            pid = state.effective_pid()
            render = state.get_render_pos()
            body = _sk_build_position_body(pid, render, yaw, st, ddx, ddz)
            pkt = _sync_build_packet(0x6B, nr, 0, SK_CMD_MY_STATE, None, 1, body, ukb, True)
            await loop.sock_sendto(sock, pkt, remote)
        except asyncio.CancelledError:
            raise
        except Exception:
            pass


class _CSBotBrain:
    def __init__(self, pid, squad_ids, squad_count):
        self.pid = pid
        self.squad_ids = set(squad_ids)
        self.squad_count = max(1, squad_count)
        self.slot_index = 0
        idx = 0
        for sid in sorted(self.squad_ids):
            if sid == pid:
                self.slot_index = idx
                break
            idx += 1
        slot_ang = (2 * math.pi / self.squad_count) * self.slot_index
        er = random.uniform(CS_JHUND_SLOT_MIN, CS_JHUND_SLOT_MAX)
        self.enemy_off = (math.cos(slot_ang) * er, math.sin(slot_ang) * er)
        lead_ang = (2 * math.pi / self.squad_count) * self.slot_index + math.pi
        lr = random.uniform(120.0, 260.0)
        self.leader_off = (math.cos(lead_ang) * lr, math.sin(lead_ang) * lr)
        self.my_pos = None
        self.server_time_ms = 0
        self.server_kts = 0
        self.joined_at = time.time()
        self.target_short = None
        self.target_pos = None
        self.target_vel = (0.0, 0.0)
        self.target_seen = 0.0
        self.teammates = {}
        self.enemies = {}
        self.yaw = 0.0
        self.my_short = pid & 0xFF
        self.my_team = (pid >> 24) & 0xFF
        self.random_goal = None
        self.random_until = 0.0
        self.leader_pos = None
        self.identity_set = False

    def set_identity(self, full_id):
        self.my_short = full_id & 0xFF
        self.my_team = (full_id >> 24) & 0xFF
        self.pid = int(full_id)
        self.identity_set = True

    def is_teammate(self, short_id, roster):
        if short_id == self.my_short:
            return False
        ent = roster.get(short_id)
        if not ent:
            return False
        return ((ent[0] >> 24) & 0xFF) == self.my_team

    def update_positions(self, players, roster):
        self.teammates.clear()
        self.enemies.clear()
        for sid, info in players.items():
            if sid == self.my_short:
                continue
            pos = info.get("pos")
            if not pos:
                continue
            if self.is_teammate(sid, roster):
                self.teammates[sid] = pos
            else:
                if info.get("physx_pose") != 8:
                    self.enemies[sid] = pos
        if self.teammates:
            sx = sz = sy = 0.0
            n = 0
            for p in self.teammates.values():
                sx += p[0]; sy += p[1]; sz += p[2]
                n += 1
            if self.my_pos is not None:
                sx += self.my_pos[0]; sy += self.my_pos[1]; sz += self.my_pos[2]
                n += 1
            self.leader_pos = (int(sx / n), int(sy / n), int(sz / n)) if n > 0 else None
        else:
            self.leader_pos = None

    def set_target(self, short_id):
        if short_id == self.my_short:
            return
        if short_id != self.target_short:
            self.target_pos = None
            self.target_seen = 0.0
            self.target_vel = (0.0, 0.0)
        self.target_short = short_id

    def clear_target(self):
        self.target_short = None
        self.target_pos = None
        self.target_seen = 0.0
        self.target_vel = (0.0, 0.0)

    def update_target_pos(self, info, now):
        prev = self.target_pos
        prev_seen = self.target_seen
        self.target_pos = info["pos"]
        self.target_seen = now
        if prev is not None and prev_seen > 0:
            dt = now - prev_seen
            if 0.01 < dt < 2.0:
                vx = (info["pos"][0] - prev[0]) / dt
                vz = (info["pos"][2] - prev[2]) / dt
                if abs(vx) < 30000 and abs(vz) < 30000:
                    self.target_vel = (vx, vz)

    def nearest_enemy(self):
        if self.my_pos is None or not self.enemies:
            return None
        my = self.my_pos
        best_sid = None
        best_d = 1e18
        for sid, pos in self.enemies.items():
            dx = pos[0] - my[0]; dz = pos[2] - my[2]
            d = dx * dx + dz * dz
            if d < best_d:
                best_d = d
                best_sid = sid
        return best_sid

    def nearest_enemy_distance(self, max_age=3.0):
        if self.my_pos is None:
            return None, None
        my = self.my_pos
        best_sid = None
        best_d2 = 1e18
        for sid, pos in list(self.enemies.items()):
            dx = pos[0] - my[0]; dz = pos[2] - my[2]
            d2 = dx * dx + dz * dz
            if d2 < best_d2:
                best_d2 = d2
                best_sid = sid
        if best_sid is not None:
            return best_sid, math.sqrt(best_d2)
        if self.target_short is not None and self.target_pos is not None and (time.time() - self.target_seen) <= max_age:
            dx = self.target_pos[0] - my[0]; dz = self.target_pos[2] - my[2]
            return self.target_short, math.sqrt(dx * dx + dz * dz)
        return None, None

    def server_time_now(self, now):
        if self.server_kts:
            return (self.server_kts + int((now - self.joined_at) * 1000.0)) & 0xFFFFFFFF
        if self.server_time_ms:
            return (self.server_time_ms + int((now - self.joined_at) * 1000.0)) & 0xFFFFFFFF
        return int((now - self.joined_at) * 1000.0) & 0xFFFFFFFF

    def plan(self, now):
        if self.my_pos is None:
            return None
        my = self.my_pos
        eox, eoz = self.enemy_off
        lox, loz = self.leader_off
        if (self.target_short is None or self.target_pos is None or (now - self.target_seen) > CS_JHUND_MAX_AGE):
            auto = self.nearest_enemy()
            if auto is not None:
                self.set_target(auto)
        if (self.target_short is not None and self.target_pos is not None and (now - self.target_seen) <= CS_JHUND_MAX_AGE):
            tx, ty, tz = self.target_pos
            age = now - self.target_seen
            if 0.05 < age < 1.0:
                vx, vz = self.target_vel
                tx += vx * age
                tz += vz * age
            tx += eox; tz += eoz
            dx = tx - my[0]; dz = tz - my[2]
            dist = math.sqrt(dx * dx + dz * dz)
            new_y = int(my[1] + (ty - my[1]) * CS_CHASE_Y_LERP)
            if dist <= CS_STICK_DIST:
                orbit_ang = (now * 2.4 + self.slot_index * 1.57) % (2 * math.pi)
                ox = int(tx + math.cos(orbit_ang) * 140.0)
                oz = int(tz + math.sin(orbit_ang) * 140.0)
                odx = ox - my[0]; odz = oz - my[2]
                self.yaw = math.degrees(math.atan2(odx, odz)) if (odx or odz) else self.yaw
                return (ox, new_y, oz), dist, True
            step = CS_STEP_PER_TICK
            if dist > CS_JHUND_DASH_DIST:
                step = CS_DASH_VEL * (CS_MOVE_INTERVAL / 0.1)
            move = step if dist > step else dist
            self.yaw = math.degrees(math.atan2(dx, dz))
            return (int(my[0] + dx / dist * move), new_y, int(my[2] + dz / dist * move)), dist, True
        if self.leader_pos is not None:
            cx, cy, cz = self.leader_pos
            tx = cx + lox; tz = cz + loz; ty = cy
            dx = tx - my[0]; dz = tz - my[2]
            dist = math.sqrt(dx * dx + dz * dz)
            if dist > CS_REGROUP_RADIUS:
                new_y = int(my[1] + (ty - my[1]) * CS_CHASE_Y_LERP)
                step = CS_STEP_PER_TICK
                move = step if step < dist else dist
                self.yaw = math.degrees(math.atan2(dx, dz))
                return (int(my[0] + dx / dist * move), new_y, int(my[2] + dz / dist * move)), dist, True
            if dist > CS_LEADER_DEADZONE:
                pull = dist * CS_REGROUP_WEIGHT
                step = min(CS_STEP_PER_TICK, pull)
                new_y = int(my[1] + (ty - my[1]) * CS_CHASE_Y_LERP)
                self.yaw = math.degrees(math.atan2(dx, dz))
                return (int(my[0] + dx / dist * step), new_y, int(my[2] + dz / dist * step)), dist, True
            orbit_ang = (now * 2.0 + self.slot_index * 1.57) % (2 * math.pi)
            ox = int(cx + math.cos(orbit_ang) * 180.0)
            oz = int(cz + math.sin(orbit_ang) * 180.0)
            odx = ox - my[0]; odz = oz - my[2]
            self.yaw = math.degrees(math.atan2(odx, odz)) if (odx or odz) else self.yaw
            return (ox, int(my[1] + (ty - my[1]) * CS_CHASE_Y_LERP), oz), dist, True
        if self.random_goal is None or now >= self.random_until:
            ang = random.uniform(0, 2 * math.pi)
            r = random.uniform(1500.0, 3000.0)
            self.random_goal = (int(my[0] + math.cos(ang) * r), my[1], int(my[2] + math.sin(ang) * r))
            self.random_until = now + random.uniform(1.0, 2.0)
        tx, ty, tz = self.random_goal
        dx = tx - my[0]; dz = tz - my[2]
        dist = math.sqrt(dx * dx + dz * dz)
        if dist < 50.0:
            self.random_goal = None
            return (my[0], my[1], my[2]), 0.0, False
        step = CS_STEP_PER_TICK
        move = step if dist > step else dist
        self.yaw = math.degrees(math.atan2(dx, dz))
        return (int(my[0] + dx / dist * move), my[1], int(my[2] + dz / dist * move)), dist, True



def _cs_parse_gri_phase(body):
    if not body or len(body) < 2:
        return None
    try:
        block_len = struct.unpack_from('<H', body, 0)[0]
        p = 2
        end = min(2 + block_len, len(body))
        fields = {}
        while p < end:
            fid = body[p]; p += 1
            if p >= end:
                break
            val, p = _cs_rd_varint(body, p)
            fields[fid] = val
        val = fields.get(3)
        if val is None or val < 0x10000:
            return None
        phase = (val >> 16) & 0xFFFF
        round_no = fields.get(2)
        return phase, round_no
    except Exception:
        return None


def _cs_decode_server_time(body):
    if not body:
        return None
    try:
        tick, _ = _cs_rd_varint(body, 0)
        return tick
    except Exception:
        return None


_POST_MATCH_COOLDOWN_UNTIL = {}
_BOT_COMPLETED_MATCHES = {}


def _record_post_match_cooldown(uid_str, completed=True):
    now = time.time()
    if completed:
        cnt = _BOT_COMPLETED_MATCHES.get(uid_str, 0) + 1
        _BOT_COMPLETED_MATCHES[uid_str] = cnt
        if MATCHES_BEFORE_REST > 0 and cnt % MATCHES_BEFORE_REST == 0:
            rest = random.uniform(REST_AFTER_5_MATCHES_MIN, REST_AFTER_5_MATCHES_MAX)
            _POST_MATCH_COOLDOWN_UNTIL[uid_str] = max(_POST_MATCH_COOLDOWN_UNTIL.get(uid_str, 0.0), now + rest)
            print_info(f'[REST] {uid_str} completed {cnt} matches -> resting {int(rest)}s')
            return
    gap = random.uniform(SAFE_GAP_MIN, SAFE_GAP_MAX)
    _POST_MATCH_COOLDOWN_UNTIL[uid_str] = max(_POST_MATCH_COOLDOWN_UNTIL.get(uid_str, 0.0), now + gap)


def _get_post_match_wait(uids):
    now = time.time()
    rem = 0.0
    for u in uids:
        t = _POST_MATCH_COOLDOWN_UNTIL.get(str(u), 0.0) - now
        if t > rem:
            rem = t
    return max(0.0, rem)


async def _cs_homer_skill_worker(loop, sock, remote, udp_key_b, ru_mask, stop_event, fight_event, brain=None, tag='[?]'):
    cast_count = 0
    order_counter = 0
    last_cast_t = 0.0
    try:
        try:
            await asyncio.wait_for(stop_event.wait(), timeout=ACTIVE_SKILL_START_DELAY)
            return
        except asyncio.TimeoutError:
            pass
        while not stop_event.is_set():
            try:
                now = time.time()
                cooldown = max(15.0, ACTIVE_SKILL_INTERVAL + random.uniform(-ACTIVE_SKILL_JITTER, ACTIVE_SKILL_JITTER))
                if (now - last_cast_t) >= cooldown:
                    in_range = False
                    dist_val = None
                    if brain is not None:
                        _sid, dist_val = brain.nearest_enemy_distance(max_age=3.0)
                        if dist_val is not None and dist_val <= HOMER_TRIGGER_DIST:
                            in_range = True
                    if in_range:
                        proto_body = create_proto({1: int(ACTIVE_SKILL_SLOT)})
                        order_counter = (order_counter + 1) & 0xFFFF
                        pkt_use = _sync_build_packet(0x68, ru_mask, 7, CMD_USE_ACTIVE_SKILL,
                                                     order_counter, 1, proto_body, udp_key_b)
                        await loop.sock_sendto(sock, pkt_use, remote)
                        try:
                            await asyncio.wait_for(stop_event.wait(), timeout=random.uniform(0.12, 0.18))
                            return
                        except asyncio.TimeoutError:
                            pass
                        order_counter = (order_counter + 1) & 0xFFFF
                        pkt_stop = _sync_build_packet(0x68, ru_mask, 7, CMD_STOP_ACTIVE_SKILL,
                                                      order_counter, 1, proto_body, udp_key_b)
                        await loop.sock_sendto(sock, pkt_stop, remote)
                        last_cast_t = time.time()
                        cast_count += 1
                        print_info(f'[HOMER {tag}] Enemy nearby ({int(dist_val)}u) -> cast #{cast_count} USE+STOP')
            except asyncio.CancelledError:
                raise
            except Exception:
                pass
            try:
                await asyncio.wait_for(stop_event.wait(), timeout=0.5)
                return
            except asyncio.TimeoutError:
                pass
    except asyncio.CancelledError:
        pass


async def _cs_anti_afk_fire_worker(loop, sock, remote, udp_key_b, nr_mask, account_id, stop_event, tag='[?]'):
    try:
        await asyncio.sleep(bypass_jitter(6.0, 0.8))
        while not stop_event.is_set():
            try:
                pid = int(account_id)
            except Exception:
                pid = 0
            try:
                ts = int(time.time() * 1000) & 0xFFFFFFFF
                wid = random.choice([101, 102, 103, 201, 202])
                fire = struct.pack('<IIHB', pid & 0xFFFFFFFF, ts, wid, 1)
                fp = _sync_build_packet(104, nr_mask, 0, 104, None, 0, fire, udp_key_b, encrypted=False)
                await loop.sock_sendto(sock, fp, remote)
                await asyncio.sleep(bypass_jitter(random.uniform(0.15, 0.25), 0.04))
                stop = struct.pack('<IIHB', pid & 0xFFFFFFFF, ts + 200, wid, 0)
                sp = _sync_build_packet(104, nr_mask, 0, 105, None, 0, stop, udp_key_b, encrypted=False)
                await loop.sock_sendto(sock, sp, remote)
            except asyncio.CancelledError:
                raise
            except Exception:
                pass
            w = bypass_packet_jitter(random.uniform(ANTI_AFK_MIN_INTERVAL, ANTI_AFK_MAX_INTERVAL), 0.25)
            try:
                await asyncio.wait_for(stop_event.wait(), timeout=w)
                return
            except asyncio.TimeoutError:
                pass
    except asyncio.CancelledError:
        pass

_LIVE_UDP_GAMES = 0


async def cs_play_game_idle(server_ip_port, prepare_packets, post_packet, udp_key, match_code,
                            account_id, player_region, client_version, match_index=1,
                            account_jwt="", sleep_ms=0, on_match_complete=None, bot_uid=None,
                            squad_ids=None, server_kts=0):
    global _LIVE_UDP_GAMES
    _LIVE_UDP_GAMES += 1
    match_start = time.time()
    ping_task = hello_task = move_task = sk_move_task = skill_task = afk_task = sock = None
    ping_stop = asyncio.Event()
    fight_event = asyncio.Event()
    stat_uid = str(bot_uid or account_id)
    brain = _CSBotBrain(int(account_id),
                        squad_ids or [int(account_id)],
                        len(squad_ids or [int(account_id)]))
    sk_state = MovementState(int(account_id), team_uids=squad_ids, bot_index=0)
    if server_kts:
        brain.server_kts = int(server_kts)
        brain.server_time_ms = int(server_kts)
        sk_state.sync_clock(int(int(server_kts) * 30.0 / 1000.0), time.time())
    roster = {}
    probe = {"mode": None}
    completed = False

    try:
        ip, port = server_ip_port.split(":")
        port = int(port)
        resolved_ip = await resolve_host_cloudflare(ip)
        loop = asyncio.get_running_loop()
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        optimize_udp_socket(sock)
        sock.setblocking(False)
        udp_key_b = bytes.fromhex(udp_key)
        remote = (resolved_ip, port)
        gap = sleep_ms / 1000.0 if sleep_ms else 0.02

        if account_jwt:
            auth_pkt = await cs_build_auth_datagram(account_jwt, account_id, region=player_region)
            await loop.sock_sendto(sock, auth_pkt, remote)

        hello_hex = _sync_build_hello_packet(f"{account_id}_2585", udp_key_b, match_code)
        hello_bytes = bytes.fromhex(hello_hex)
        await loop.sock_sendto(sock, hello_bytes, remote)
        print_info(f'[MATCH #{match_index}] CS UDP Handshake -> {server_ip_port}')

        ack_state = "waiting_for_hello_reply"
        startup_sent = False
        local_closed = False
        send_lock = asyncio.Lock()
        ru_mask, nr = _sync_layouts_from_mask(match_code)
        ack_state_dict = {"last_ack_t": time.time()}

        async def ka_loop():
            pklist = [0x66, 0x6D, 0x69, 0x6C, 0x6B, 0x6E, 0x6F, 0x70]
            i = 0
            while not ping_stop.is_set():
                if ack_state != "waiting_for_hello_reply":
                    break
                try:
                    await asyncio.wait_for(ping_stop.wait(), timeout=0.1)
                except asyncio.TimeoutError:
                    pass
            while not ping_stop.is_set():
                pk = pklist[i % len(pklist)]
                cnt = int(time.time() * 1000) & 0xFFFFFFFF
                pkt = _sync_build_packet(pk, nr, 0, 3, None, 0,
                                         cnt.to_bytes(4, "little") + b"\x00\x00\x00",
                                         udp_key_b, encrypted=False)
                try:
                    await loop.sock_sendto(sock, pkt, remote)
                except Exception:
                    pass
                i += 1
                try:
                    await asyncio.wait_for(ping_stop.wait(), timeout=3.0)
                except asyncio.TimeoutError:
                    pass

        async def hello_retry_loop():
            for _ in range(8):
                if ping_stop.is_set() or ack_state != "waiting_for_hello_reply":
                    return
                try:
                    await asyncio.wait_for(ping_stop.wait(), timeout=0.8)
                except asyncio.TimeoutError:
                    pass
                if ping_stop.is_set() or ack_state != "waiting_for_hello_reply":
                    return
                try:
                    await loop.sock_sendto(sock, hello_bytes, remote)
                except Exception:
                    pass

        async def move_loop():
            start_t = time.time()
            next_tick = time.time()
            ticks = 0
            order_id = 0
            probe_done = False
            anchor_every = 15
            last_seen_pos = None
            last_change_t = time.time()
            blocked_ticks = 0
            sidestep_dir = 1
            sidestep_until = 0.0
            cur_hz = 10.0
            MIN_HZ = 2.0
            MAX_HZ = 10.0
            RAMP_STEP = 0.5
            RAMP_AFTER = 5.0
            ramp_t = time.time()
            last_progress_t = time.time()
            forced_plain = False
            WATCHDOG_SEC = 15.0

            while not ping_stop.is_set():
                try:
                    now = time.time()
                    cur = brain.my_pos
                    if cur is not None:
                        if last_seen_pos is None:
                            last_seen_pos = cur
                            last_change_t = now
                            last_progress_t = now
                            ramp_t = now
                        elif cur != last_seen_pos:
                            last_seen_pos = cur
                            last_change_t = now
                            last_progress_t = now
                            blocked_ticks = 0
                            if now - ramp_t > RAMP_AFTER and cur_hz < MAX_HZ:
                                cur_hz = min(MAX_HZ, cur_hz + RAMP_STEP)
                                ramp_t = now
                        else:
                            blocked_ticks += 1
                            if (now - last_change_t) > CS_STUCK_TRIGGER:
                                if cur_hz > MIN_HZ:
                                    cur_hz = max(MIN_HZ, cur_hz - RAMP_STEP)
                                last_change_t = now
                                order_id = 0
                            if (now - last_progress_t) > 10.0 and not forced_plain:
                                probe["mode"] = "plain"
                                forced_plain = True
                            if (now - last_progress_t) > WATCHDOG_SEC:
                                try:
                                    await loop.sock_sendto(sock, hello_bytes, remote)
                                    if account_jwt:
                                        auth_pkt2 = await cs_build_auth_datagram(account_jwt, account_id, region=player_region)
                                        await loop.sock_sendto(sock, auth_pkt2, remote)
                                except Exception:
                                    pass
                                last_progress_t = now
                                order_id = 0
                    if time.time() - ack_state_dict["last_ack_t"] > 4.0:
                        order_id = 0
                        ack_state_dict["last_ack_t"] = time.time()
                    interval = 1.0 / cur_hz
                    if now < next_tick:
                        await asyncio.sleep(min(0.02, next_tick - now))
                        continue
                    next_tick += interval
                    if next_tick < now:
                        next_tick = now + interval
                    if brain.my_pos is None and (now - start_t) > 20.0:
                        brain.my_pos = (100000, 0, 100000)
                    planned = brain.plan(now)
                    if planned is None:
                        continue
                    new_pos, _dist, moving = planned
                    old_pos = brain.my_pos
                    if old_pos is None:
                        brain.my_pos = new_pos
                        continue
                    if blocked_ticks >= CS_BLOCKED_TICKS and now >= sidestep_until:
                        if (blocked_ticks // CS_BLOCKED_TICKS) % 2 == 1:
                            sidestep_dir = -sidestep_dir
                        sidestep_until = now + CS_SIDESTEP_HOLD
                        blocked_ticks = 0
                    if now < sidestep_until:
                        new_pos = (int(new_pos[0] + sidestep_dir * CS_SIDESTEP_DIST), new_pos[1], int(new_pos[2]))
                    brain.my_pos = new_pos
                    speed = CS_DASH_VEL if moving else 0
                    if not probe_done:
                        probe_done = True
                        await _cs_send_position(
                            loop, sock, remote, udp_key_b, nr, brain.pid,
                            old_pos, new_pos, brain.server_time_now(now),
                            aim_yaw=brain.yaw, speed=speed, ping=90,
                            order_id=order_id, encrypted=True,
                        )
                        order_id = (order_id + 1) & 0xFFFF
                        await asyncio.sleep(0.15)
                        await _cs_send_position(
                            loop, sock, remote, udp_key_b, nr, brain.pid,
                            old_pos, new_pos, brain.server_time_now(now),
                            aim_yaw=brain.yaw, speed=speed, ping=90,
                            order_id=order_id, encrypted=False,
                        )
                        order_id = (order_id + 1) & 0xFFFF
                        continue
                    enc_flag = (probe["mode"] != "plain")
                    if ticks % anchor_every == 0:
                        await _cs_send_position(
                            loop, sock, remote, udp_key_b, nr, brain.pid,
                            new_pos, new_pos, brain.server_time_now(now),
                            aim_yaw=brain.yaw, speed=0, ping=90,
                            order_id=order_id, encrypted=enc_flag,
                        )
                    else:
                        await _cs_send_position(
                            loop, sock, remote, udp_key_b, nr, brain.pid,
                            old_pos, new_pos, brain.server_time_now(now),
                            aim_yaw=brain.yaw, speed=speed, ping=90,
                            order_id=order_id, encrypted=enc_flag,
                        )
                    order_id = (order_id + 1) & 0xFFFF
                    ticks += 1
                except Exception:
                    await asyncio.sleep(0.5)

        ping_task = asyncio.create_task(ka_loop())
        hello_task = asyncio.create_task(hello_retry_loop())
        move_task = asyncio.create_task(move_loop())
        sk_move_task = asyncio.create_task(sk_movement_loop(loop, sock, remote, udp_key_b, nr, sk_state, ping_stop, stat_uid))
        if ENABLE_USE_ACTIVE_SKILL:
            skill_task = asyncio.create_task(_cs_homer_skill_worker(loop, sock, remote, udp_key_b, ru_mask, ping_stop, fight_event, brain=brain, tag=stat_uid))
        if ENABLE_ANTI_AFK_FIRE:
            afk_task = asyncio.create_task(_cs_anti_afk_fire_worker(loop, sock, remote, udp_key_b, nr, account_id, ping_stop, tag=stat_uid))
        last_activity = time.time()

        async def send_join_match():
            nonlocal ack_state, startup_sent
            if startup_sent:
                return
            async with send_lock:
                if startup_sent:
                    return
                for p in prepare_packets:
                    await loop.sock_sendto(sock, bytes.fromhex(p), remote)
                    await asyncio.sleep(gap)
                await asyncio.sleep(gap)
                await loop.sock_sendto(sock, bytes.fromhex(post_packet), remote)
                startup_sent = True
                ack_state = "startup_sent"
                print_success(f'[MATCH #{match_index}] CS Match Prepared & Joined')

        while not local_closed:
            if time.time() - match_start > MAX_MATCH_DURATION:
                break
            if bot_state.is_paused(stat_uid):
                break
            try:
                resp, sa = await asyncio.wait_for(loop.sock_recvfrom(sock, 65535), timeout=1.5)
                if resp:
                    last_activity = time.time()
                    frame = _sync_decode_packet(resp, udp_key_b, match_code)
                    if frame:
                        cmd = frame.get('cmd')
                        oid = frame.get('orderId')
                        msg_key = frame.get('msgKey', 0)
                        content = frame.get('content')
                        if content and cmd in (2001, SK_CMD_USE_ACTIVE_SKILL, SK_CMD_PLAYER_JOIN,
                                               SK_CMD_OTHER_STATES, SK_CMD_OTHER_STATES_2014,
                                               SK_CMD_SERVER_TIME, SK_CMD_GRI_SYNC, SK_CMD_SAFE_ZONE,
                                               SK_CMD_QUICK_CHAT, SK_CMD_DEAD):
                            sk_dispatch_incoming(cmd, content, sk_state, stat_uid)
                        if cmd == SK_CMD_USE_ACTIVE_SKILL and content:
                            try:
                                sk_state.homer.mark_accepted()
                            except Exception:
                                pass
                        if cmd == 4:
                            local_closed = True
                        if cmd == 2:
                            ack_state_dict["last_ack_t"] = time.time()
                        if msg_key < 100 and oid is not None:
                            da = _sync_build_packet(0x68, nr, 0, 2, None, 1,
                                                    ((oid + 1) & 0xFFFF).to_bytes(2, "little"),
                                                    udp_key_b)
                            await loop.sock_sendto(sock, da, sa)
                        if cmd == 1:
                            if ack_state == "waiting_for_hello_reply":
                                ack_state = "ready_to_send_startup"
                        elif cmd == 3:
                            c = content or b""
                            cnt = c[:4] if len(c) >= 4 else c
                            rp = _sync_build_packet(0x6D, nr, 0, 3, None, 0,
                                                    cnt + b"\x00\x00\x00", udp_key_b,
                                                    encrypted=False)
                            await loop.sock_sendto(sock, rp, sa)
                        elif cmd == 101:
                            info = _cs_decode_player_join(content)
                            if info:
                                uid_j, full_id, pname = info
                                roster[full_id & 0xFF] = (full_id, pname)
                                if uid_j == int(account_id):
                                    brain.set_identity(full_id)
                        elif cmd == 2000:
                            st_tick = _cs_decode_server_time(content)
                            if st_tick is not None:
                                brain.server_kts = int(st_tick * 1000.0 / 30.0)
                                brain.joined_at = time.time()
                                ack_b = bytearray()
                                _cs_put_varint(ack_b, st_tick & 0xFFFFFFFF)
                                st_pkt = _sync_build_packet(0x68, nr, 0, 2000, None, 1, bytes(ack_b), udp_key_b)
                                await loop.sock_sendto(sock, st_pkt, sa)
                        elif cmd == 1901:
                            gp = _cs_parse_gri_phase(content)
                            if gp and gp[0] == 3:
                                fight_event.set()
                        elif cmd == 2001:
                            mp = _cs_decode_my_state(content)
                            if mp is not None:
                                brain.my_pos = mp
                                if probe["mode"] is None:
                                    probe["mode"] = "enc"
                        elif cmd in (2012, 2014):
                            players = _cs_decode_other_states(content)
                            if players:
                                brain.update_positions(players, roster)
                                if brain.target_short is not None and brain.target_short not in brain.enemies:
                                    brain.clear_target()
                                if brain.target_short is None:
                                    auto = brain.nearest_enemy()
                                    if auto is not None:
                                        brain.set_target(auto)
                                if brain.target_short is not None:
                                    if brain.target_short in brain.enemies:
                                        brain.update_target_pos(players[brain.target_short], time.time())
                                    else:
                                        brain.clear_target()
                        elif cmd == 551:
                            qc = _cs_decode_quick_chat(content)
                            if qc:
                                cid, sid, _raw = qc
                                if cid in CS_CHAT_FOLLOW_TRIGGERS:
                                    brain.set_target(sid)
                        elif cmd == 130:
                            print_success(f'[MATCH #{match_index}] Bot In CS Match ({stat_uid})')
                        elif cmd == 103:
                            print_success(f'[MATCH #{match_index}] CS Match Ended ({stat_uid})')
                            completed = True
                            local_closed = True
            except asyncio.TimeoutError:
                pass
            except Exception:
                await asyncio.sleep(0.5)
            if ack_state == "ready_to_send_startup" and not startup_sent:
                await send_join_match()
            elif ack_state == "startup_sent" and (time.time() - last_activity) > 120:
                if time.time() - match_start >= 25.0:
                    completed = True
                break
        if completed:
            try:
                await add_glory(1)
            except Exception:
                pass
        return f'cs match #{match_index} finished'
    except Exception as e:
        print_error(f'[MATCH #{match_index}] {e}')
        return f'cs match #{match_index} error'
    finally:
        _LIVE_UDP_GAMES = max(0, _LIVE_UDP_GAMES - 1)
        ping_stop.set()
        for t in (ping_task, hello_task, move_task, sk_move_task, skill_task, afk_task):
            if t and not t.done():
                t.cancel()
        if sock:
            try:
                sock.close()
            except Exception:
                pass
        if completed:
            try:
                bot_state.increment_match(stat_uid)
            except Exception:
                pass
            if on_match_complete:
                try:
                    asyncio.create_task(on_match_complete())
                except Exception:
                    pass
        _record_post_match_cooldown(stat_uid, completed=completed)
        rem = await _dec_match(stat_uid)
        try:
            bot_state.update_status(stat_uid, 'IN_MATCH' if rem > 0 else 'ONLINE', rem)
        except Exception:
            pass


async def functional_battle_royale(addrs, starter_packet, account_region, client_version, key, iv, account_id='', account_data=None, account_level=2, max_reconnects=10, group_id=None):
    ts = _get_team_state(group_id)
    reconnects = 0
    if not addrs or ':' not in str(addrs):
        addrs = '202.81.106.94:39699'
    ip, port = addrs.split(':')
    play_matches: List[asyncio.Task] = []
    no_response_count = 0
    search_attempts = 0
    last_start_time = 0.0
    uid_str = str(account_id)
    current_level = int(account_level or 2)
    consecutive_parse_failures = 0
    current_token = starter_packet
    current_key = key
    current_iv = iv
    current_account_data = account_data
    reconnect_count_total = 0
    region_index = 0
    current_search_region = str(account_region or 'BD').upper()
    _writer_ref = {'w': None}
    _team_active = {'flag': True}
    _search_started_at = {'t': None}
    session_loaded_at = time.time()
    instant_drops = 0
    conn_opened_at = 0.0
    _tcp_pkt_cache = None
    _tcp_pkt_bytes = bytes.fromhex(current_token) if current_token else b''
    _last_pm_refresh = {'t': 0.0}

    async def trigger_post_match_refresh():
        try:
            now_r = time.time()
            if now_r - _last_pm_refresh['t'] < 15.0:
                return
            _last_pm_refresh['t'] = now_r
            await asyncio.sleep(4.0)
            cd = bot_state.account_credentials.get(uid_str)
            if cd:
                await refresh_account_profile(cd)
            cb = getattr(bot_state, 'on_match_complete_cb', None)
            if cb:
                try:
                    await cb(uid_str)
                except Exception:
                    pass
        except Exception:
            pass

    async def _team_coordinator(my_epoch: int):
        try:
            wait_log_at = time.time()
            while _team_active['flag']:
                if bot_state.is_paused(uid_str) or ts.get('epoch') != my_epoch:
                    return
                async with ts['lock']:
                    n = len(ts['peers'])
                    is_leader = ts['leader_uid'] == uid_str
                if is_leader and n >= TEAM_BOTS:
                    await asyncio.sleep(0.1)
                    async with ts['lock']:
                        n = len(ts['peers'])
                        is_leader = ts['leader_uid'] == uid_str
                    if is_leader and n >= TEAM_BOTS:
                        break
                elif is_leader and time.time() - wait_log_at >= 15.0:
                    print_info(f'[SQUAD] Waiting for full squad ({n}/{TEAM_BOTS} online) before creating team...')
                    wait_log_at = time.time()
                await asyncio.sleep(0.05 if is_leader else 0.1)
            if not _team_active['flag'] or ts.get('epoch') != my_epoch:
                return
            hold_logged = False
            while MAX_CONCURRENT_MATCHES > 0 and _team_active['flag'] and (ts.get('epoch') == my_epoch):
                if bot_state.is_paused(uid_str):
                    return
                async with ts['lock']:
                    is_leader = ts['leader_uid'] == uid_str
                if not is_leader:
                    await asyncio.sleep(1.5)
                    continue
                _am = await _get_match_count(uid_str)
                async with ts['lock']:
                    _all_uids = list(ts['peers'].keys()) or [uid_str]
                _cd_wait = _get_post_match_wait(_all_uids)
                if _am < MAX_CONCURRENT_MATCHES and _cd_wait <= 0.0:
                    sync_wait_end = time.time() + 4.0
                    while _team_active['flag'] and ts.get('epoch') == my_epoch and (time.time() < sync_wait_end):
                        async with ts['lock']:
                            peer_ids = [p for p in ts['peers'].keys() if p != uid_str]
                        if not peer_ids:
                            break
                        all_peers_ready = True
                        for _p in peer_ids:
                            if await _get_match_count(_p) >= MAX_CONCURRENT_MATCHES:
                                all_peers_ready = False
                                break
                        if all_peers_ready:
                            break
                        await asyncio.sleep(0.4)
                    break
                if _cd_wait > 0.0 and not hold_logged:
                    print_info(f'[SETTLE] Waiting {int(_cd_wait)}s before next match (Glory/Score settle)...')
                    hold_logged = True
                if not hold_logged:
                    print_info(f'[SQUAD] {uid_str} in match ({_am}/{MAX_CONCURRENT_MATCHES}) -> waiting for match end...')
                    hold_logged = True
                await asyncio.sleep(0.5)
            if not _team_active['flag'] or ts.get('epoch') != my_epoch:
                return
            async with ts['lock']:
                n = len(ts['peers'])
                if ts['leader_uid'] != uid_str or n < TEAM_BOTS:
                    return
            await asyncio.sleep(TEAM_READY_DELAY)
            print_info(f'[SQUAD] Forming team ({n}/{TEAM_BOTS} online) · Leader: {uid_str}')
            async with ts['lock']:
                ts['team_code'] = None
                ts['pk_code'] = None
                ts['searching'] = False
                ts['search_started_at'] = None
                ts['last_accept'] = {}
            own_id_num = None
            if current_account_data:
                own_id_num = current_account_data.get('account_id')
            if not own_id_num:
                try:
                    own_id_num = int(uid_str)
                except Exception:
                    own_id_num = 0
            try:
                pkt = create_team(current_key, current_iv, region=account_region, game_version=client_version)
                if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                    _writer_ref['w'].write(pkt)
                    await _writer_ref['w'].drain()
                    await _team_member_reset(keep_leader=False, ts=ts)
                    await _team_member_join(uid_str, ts=ts, confirmed=True)
            except Exception as e:
                print_error(f'[SQUAD] create_team error: {e}')
            _cw_deadline = time.time() + 1.0
            await asyncio.sleep(0.15)
            while time.time() < _cw_deadline:
                if not _team_active['flag'] or ts.get('epoch') != my_epoch:
                    break
                async with ts['lock']:
                    if ts.get('team_code'):
                        break
                await asyncio.sleep(0.05)
            heartbeat_stop = asyncio.Event()
            ready_ev = asyncio.Event()
            ts['ready_event'] = ready_ev

            async def heartbeat_loop():
                while not heartbeat_stop.is_set():
                    try:
                        if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                            pkt = team_fresh(int(own_id_num), current_key, current_iv, region=account_region)
                            _writer_ref['w'].write(pkt)
                            await _writer_ref['w'].drain()
                    except Exception:
                        pass
                    try:
                        await asyncio.wait_for(heartbeat_stop.wait(), timeout=TEAM_HEARTBEAT_INTERVAL)
                    except asyncio.TimeoutError:
                        pass
            hb_task = asyncio.create_task(heartbeat_loop())
            invite_start = time.time()
            cycle = 0
            while time.time() - invite_start < TEAM_INVITE_MAX_TIME:
                if not _team_active['flag'] or ts.get('epoch') != my_epoch or bot_state.is_paused(uid_str):
                    break
                cnt = await _team_member_count(ts=ts)
                if cnt >= TEAM_SIZE:
                    print_success(f'[SQUAD] Full team ({cnt}/{TEAM_SIZE}) ready!')
                    break
                async with ts['lock']:
                    live_peers = dict(ts['peers'])
                invite_targets = []
                for peer_uid, info in live_peers.items():
                    if peer_uid == uid_str:
                        continue
                    pa = None
                    try:
                        pa = info['data'].get('account_id')
                    except Exception:
                        pass
                    invite_targets.append(int(pa or peer_uid))
                if USER_GAME_UID:
                    invite_targets.append(int(USER_GAME_UID))
                cycle += 1
                sent_any = False
                for tuid in invite_targets:
                    async with ts['members_lock']:
                        joined = str(tuid) in ts.get('confirmed_members', set()) or (str(tuid) in ts['members'] and cycle == 1)
                    if joined:
                        continue
                    try:
                        inv = invite_player_in_team(tuid, current_key, current_iv, region=account_region)
                        if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                            _writer_ref['w'].write(inv)
                            await _writer_ref['w'].drain()
                            sent_any = True
                    except Exception as e:
                        if DEBUG_TEAM_PACKETS:
                            print_warning(f'[SQUAD] invite err: {e}')
                    await asyncio.sleep(0.02)
                if sent_any and (cycle == 1 or cycle % 4 == 0):
                    print_info(f'[SQUAD] Sent invites -> {cnt}/{TEAM_SIZE} joined (cycle #{cycle})')
                try:
                    await asyncio.wait_for(ready_ev.wait(), timeout=TEAM_INVITE_CYCLE_WAIT)
                except asyncio.TimeoutError:
                    pass
                if heartbeat_stop.is_set():
                    break
            final_cnt = await _team_member_count(ts=ts)
            heartbeat_stop.set()
            try:
                hb_task.cancel()
                await asyncio.gather(hb_task, return_exceptions=True)
            except Exception:
                pass
            if final_cnt < TEAM_SIZE:
                if _team_active['flag'] and ts.get('epoch') == my_epoch:
                    await _trigger_squad_restart(ts, f'Incomplete squad ({final_cnt}/{TEAM_SIZE}) -> auto-rebuilding team')
                return
            await asyncio.sleep(TEAM_FINAL_WAIT)
            search_logged = False
            incomplete_since = None
            last_start_sent_at = 0.0
            while _team_active['flag'] and ts.get('epoch') == my_epoch:
                try:
                    if bot_state.is_paused(uid_str):
                        break
                    if MAX_CONCURRENT_MATCHES > 0 and await _get_match_count(uid_str) >= MAX_CONCURRENT_MATCHES:
                        _search_started_at['t'] = None
                        search_logged = False
                        last_start_sent_at = 0.0
                        await asyncio.sleep(1.0)
                        continue
                    async with ts['lock']:
                        if ts['leader_uid'] != uid_str:
                            break
                    _tcnt = await _team_member_count(ts=ts)
                    if _tcnt < TEAM_SIZE:
                        if incomplete_since is None:
                            incomplete_since = time.time()
                        elif time.time() - incomplete_since >= 2.0:
                            await _trigger_squad_restart(ts, f'Member dropped ({_tcnt}/{TEAM_SIZE}) -> auto-rebuilding team')
                            break
                        await asyncio.sleep(0.5)
                        continue
                    incomplete_since = None
                    now_t = time.time()
                    if not ts.get('searching') or now_t - last_start_sent_at >= 12.0:
                        oid = current_account_data.get('account_id', own_id_num) if current_account_data else own_id_num
                        try:
                            rdy = ready_for_game(int(oid), current_key, current_iv, region=account_region)
                            if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                                _writer_ref['w'].write(rdy)
                                await _writer_ref['w'].drain()
                        except Exception as e:
                            if DEBUG_TEAM_PACKETS:
                                print_warning(f'[SQUAD] ready err: {e}')
                        await asyncio.sleep(0.15)
                        if await _team_member_count(ts=ts) < TEAM_SIZE:
                            continue
                        sm = start_match_team(int(oid), current_key, current_iv, region=account_region)
                        if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                            _writer_ref['w'].write(sm)
                            await _writer_ref['w'].drain()
                            last_start_sent_at = time.time()
                            now_s = asyncio.get_running_loop().time()
                            if _search_started_at['t'] is None:
                                _search_started_at['t'] = now_s
                            async with ts['lock']:
                                ts['searching'] = True
                                if ts.get('search_started_at') is None:
                                    ts['search_started_at'] = now_s
                            if not search_logged:
                                print_info(f'[SEARCH] Searching CS Ranked match ({current_search_region}, 4/4 squad, {int(MATCH_SEARCH_TIMEOUT)}s timeout)...')
                                search_logged = True
                            try:
                                for _puid in list(ts['peers'].keys()):
                                    _pam = await _get_match_count(_puid)
                                    if MAX_CONCURRENT_MATCHES <= 0 or _pam < MAX_CONCURRENT_MATCHES:
                                        bot_state.update_status(_puid, 'SEARCHING', _pam)
                            except Exception:
                                pass
                except Exception as e:
                    if DEBUG_TEAM_PACKETS:
                        print_warning(f'[SQUAD] start err: {e}')
                await asyncio.sleep(0.5)
        except asyncio.CancelledError:
            raise
        except Exception as e:
            print_error(f'[SQUAD] coordinator error: {e}')

    async def _member_match_trigger(my_epoch: int):
        try:
            await asyncio.sleep(TEAM_READY_DELAY + TEAM_MEMBER_START_DELAY)
            while _team_active['flag'] and ts.get('epoch') == my_epoch:
                async with ts['lock']:
                    is_ldr = ts['leader_uid'] == uid_str
                _am = await _get_match_count(uid_str)
                if not is_ldr and (MAX_CONCURRENT_MATCHES <= 0 or _am < MAX_CONCURRENT_MATCHES):
                    break
                await asyncio.sleep(0.2 if is_ldr else 0.3)
            if not _team_active['flag'] or ts.get('epoch') != my_epoch:
                return
            my_id = current_account_data.get('account_id', uid_str) if current_account_data else uid_str
            last_ready_sent_at = 0.0
            while _team_active['flag'] and ts.get('epoch') == my_epoch:
                try:
                    if bot_state.is_paused(uid_str):
                        break
                    async with ts['lock']:
                        if ts['leader_uid'] == uid_str:
                            await asyncio.sleep(0.5)
                            continue
                    if MAX_CONCURRENT_MATCHES > 0 and await _get_match_count(uid_str) >= MAX_CONCURRENT_MATCHES:
                        _search_started_at['t'] = None
                        last_ready_sent_at = 0.0
                        await asyncio.sleep(0.5)
                        continue
                    if await _team_member_count(ts=ts) < TEAM_SIZE:
                        last_ready_sent_at = 0.0
                        await asyncio.sleep(0.25)
                        continue
                    now_m = time.time()
                    if not ts.get('searching') and last_ready_sent_at == 0.0 or now_m - last_ready_sent_at >= 12.0:
                        if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                            try:
                                rdy = ready_for_game(int(my_id), current_key, current_iv, region=account_region)
                                _writer_ref['w'].write(rdy)
                                await _writer_ref['w'].drain()
                                last_ready_sent_at = now_m
                                if ts.get('searching') and ts.get('search_started_at'):
                                    _search_started_at['t'] = ts.get('search_started_at')
                                try:
                                    bot_state.update_status(uid_str, 'SEARCHING', await _get_match_count(uid_str))
                                except Exception:
                                    pass
                            except Exception as e:
                                if DEBUG_TEAM_PACKETS:
                                    print_warning(f'[SQUAD] member ready err: {e}')
                except Exception:
                    pass
                await asyncio.sleep(0.5)
        except asyncio.CancelledError:
            raise
        except Exception:
            pass
    try:
        while True:
            writer = None
            gateway_ping_task = None
            team_coord_task = None
            member_trigger_task = None
            try:
                if bot_state.is_paused(uid_str):
                    try:
                        bot_state.update_status(uid_str, 'PAUSED', await _get_match_count(uid_str))
                    except Exception:
                        pass
                    await asyncio.sleep(2.0)
                    continue
                if current_account_data:
                    fresh = None
                    lookup_uid = str(current_account_data.get('auth_uid') or current_account_data.get('uid') or '')
                    if lookup_uid:
                        fresh = cache_get(lookup_uid)
                    if not fresh and current_account_data.get('auth_token'):
                        fresh = cache_get(f"tok_{current_account_data['auth_token'][:20]}")
                    if not fresh and current_account_data.get('account_id'):
                        fresh = cache_get(str(current_account_data['account_id']))
                    if fresh:
                        if time.time() - session_loaded_at >= TOKEN_CACHE_TTL:
                            print_warning(f'[FUNC] Session age >{TOKEN_CACHE_TTL}s for {uid_str} -> forcing fresh MajorLogin')
                            try:
                                if current_account_data.get('auth_uid'):
                                    cache_invalidate(str(current_account_data['auth_uid']))
                                if current_account_data.get('auth_token'):
                                    cache_invalidate(f"tok_{current_account_data['auth_token'][:20]}")
                                if current_account_data.get('account_id'):
                                    cache_invalidate(str(current_account_data['account_id']))
                            except Exception:
                                pass
                            raise ConnectionError('Cache expired')
                        current_account_data = fresh
                        if fresh.get('functional_addrs') and ':' in str(fresh['functional_addrs']):
                            ip, port = str(fresh['functional_addrs']).split(':', 1)
                        current_key = fresh['aes_ak']
                        current_iv = fresh['iv_i']
                        _pkt_k = (str(fresh['account_id']), str(fresh['token']), int(fresh['server_time']), bytes(current_key), bytes(current_iv), str(fresh.get('region', account_region)))
                        if _tcp_pkt_cache and _tcp_pkt_cache[0] == _pkt_k:
                            current_token = _tcp_pkt_cache[1]
                            _tcp_pkt_bytes = _tcp_pkt_cache[2]
                        else:
                            current_token = await build_tcp_startup_packet(fresh['account_id'], fresh['token'], fresh['server_time'], current_key, current_iv, region=fresh.get('region', account_region), typ='OnLine')
                            _tcp_pkt_bytes = bytes.fromhex(current_token)
                            _tcp_pkt_cache = (_pkt_k, current_token, _tcp_pkt_bytes)
                        session_loaded_at = time.time()
                        try:
                            lv = int(fresh.get('level', current_level) or current_level)
                            if lv != current_level:
                                current_level = lv
                        except Exception:
                            pass
                    elif not current_token or (reconnect_count_total > 0 and time.time() - session_loaded_at >= TOKEN_CACHE_TTL):
                        print_warning(f'[FUNC] Cache miss/expired {uid_str} -> re-login')
                        try:
                            if current_account_data.get('auth_uid'):
                                cache_invalidate(str(current_account_data['auth_uid']))
                            if current_account_data.get('auth_token'):
                                cache_invalidate(f"tok_{current_account_data['auth_token'][:20]}")
                        except Exception:
                            pass
                        raise ConnectionError('Cache expired')
                try:
                    if uid_str in bot_state.accounts:
                        ll = int(bot_state.accounts[uid_str].get('level', current_level) or current_level)
                        if ll != current_level:
                            print_info(f'[LEVEL] {uid_str}: {current_level} -> {ll}')
                            current_level = ll
                except Exception:
                    pass
                rip = await resolve_host_cloudflare(ip, fallback_tcp=True)
                reader, writer = await asyncio.wait_for(asyncio.open_connection(rip, int(port), family=socket.AF_INET), timeout=8.0)
                conn_opened_at = time.time()
                _writer_ref['w'] = writer
                raw_sock = writer.get_extra_info('socket')
                if raw_sock:
                    optimize_tcp_socket(raw_sock)
                await asyncio.sleep(bypass_hello_delay())
                writer.write(_tcp_pkt_bytes or bytes.fromhex(current_token))
                await writer.drain()
                try:
                    ka = await send_keep_alive(account_region)
                    if ka and (not writer.is_closing()):
                        writer.write(ka)
                        await asyncio.wait_for(writer.drain(), timeout=3)
                except Exception:
                    pass

                async def func_gateway_keepalive():
                    ka_bytes = await send_keep_alive(account_region)
                    while True:
                        await asyncio.sleep(bypass_ka_jitter(3.0))
                        try:
                            if writer and (not writer.is_closing()):
                                writer.write(ka_bytes)
                                await writer.drain()
                        except Exception:
                            break
                gateway_ping_task = asyncio.create_task(func_gateway_keepalive())
                connection_start_time = asyncio.get_running_loop().time()
                last_watchdog_check = connection_start_time
                _search_started_at['t'] = None
                search_attempts = 0
                if account_region:
                    current_search_region = str(account_region).upper()
                elif reconnect_count_total > 0 and reconnect_count_total % REGION_ROTATE_EVERY_N == 0:
                    region_index = (region_index + 1) % len(REGION_ROTATION_LIST)
                    current_search_region = REGION_ROTATION_LIST[region_index]
                    print_warning(f'[REGION ROTATE] {uid_str} -> {current_search_region}')
                else:
                    current_search_region = REGION_ROTATION_LIST[region_index]
                async with ts['lock']:
                    my_epoch = int(ts.get('epoch', 0))
                    ts['peers'][uid_str] = {'writer': writer, 'data': current_account_data, 'key': current_key, 'iv': current_iv}
                    ts.setdefault('known_uids', set()).add(uid_str)
                    if len(ts['known_uids']) >= TEAM_BOTS:
                        ts['fixed_leader'] = min(ts['known_uids'])
                        ts['leader_uid'] = ts['fixed_leader']
                    elif ts.get('fixed_leader'):
                        ts['leader_uid'] = ts['fixed_leader']
                    elif ts['leader_uid'] is None or uid_str < str(ts['leader_uid']):
                        ts['leader_uid'] = uid_str
                print_success(f'[ONLINE] {uid_str} connected (Lv.{current_level} · {current_search_region})')
                if TEAM_MODE:
                    team_coord_task = asyncio.create_task(_team_coordinator(my_epoch))
                    member_trigger_task = asyncio.create_task(_member_match_trigger(my_epoch))
                else:
                    while (MAX_CONCURRENT_MATCHES > 0 and await _get_match_count(uid_str) >= MAX_CONCURRENT_MATCHES) or _get_post_match_wait([uid_str]) > 0.0:
                        if bot_state.is_paused(uid_str):
                            break
                        await asyncio.sleep(1.0)
                    _solo_ct = create_team(current_key, current_iv, region=current_search_region, game_version=client_version, mode=15, match_mode=1)
                    writer.write(_solo_ct)
                    await writer.drain()
                    await asyncio.sleep(0.25)
                    _solo_oid = current_account_data.get('account_id', uid_str) if current_account_data else uid_str
                    _solo_sm = start_match_team(int(_solo_oid), current_key, current_iv, region=current_search_region, mode=15, match_mode=1)
                    writer.write(_solo_sm)
                    await writer.drain()
                    _search_started_at['t'] = asyncio.get_running_loop().time()
                    print_info(f'[SEARCH] Solo Clash Squad Normal searching ({current_search_region})...')
                recv_buf = bytearray()

                async def _read_next_frame():
                    while True:
                        if len(recv_buf) >= 5:
                            if recv_buf[1] == 0:
                                flen = int.from_bytes(recv_buf[2:5], 'big')
                                total_len = 5 + flen
                                if 0 < flen <= 65536:
                                    while len(recv_buf) < total_len:
                                        more = await asyncio.wait_for(reader.read(8192), timeout=2.0)
                                        if not more:
                                            raise ConnectionError('closed')
                                        recv_buf.extend(more)
                                    frame = bytes(recv_buf[:total_len])
                                    del recv_buf[:total_len]
                                    return frame
                            frame = bytes(recv_buf)
                            recv_buf.clear()
                            return frame
                        if recv_buf:
                            try:
                                more = await asyncio.wait_for(reader.read(8192), timeout=0.15)
                                if not more:
                                    raise ConnectionError('closed')
                                recv_buf.extend(more)
                                continue
                            except asyncio.TimeoutError:
                                frame = bytes(recv_buf)
                                recv_buf.clear()
                                return frame
                        chunk = await asyncio.wait_for(reader.read(8192), timeout=1.0)
                        if not chunk:
                            raise ConnectionError('closed')
                        recv_buf.extend(chunk)
                while True:
                    if TEAM_MODE and int(ts.get('epoch', 0)) != my_epoch:
                        raise ConnectionError('Squad cycle restart')
                    play_matches[:] = [m for m in play_matches if not m.done()]
                    active = await _get_match_count(uid_str)
                    if bot_state.is_paused(uid_str):
                        try:
                            bot_state.update_status(uid_str, 'PAUSED', active)
                        except Exception:
                            pass
                        await asyncio.sleep(1.0)
                        last_watchdog_check = asyncio.get_running_loop().time()
                        no_response_count = 0
                        continue
                    holding_max = MAX_CONCURRENT_MATCHES > 0 and active >= MAX_CONCURRENT_MATCHES
                    forming_team = TEAM_MODE and await _team_member_count(ts=ts) < TEAM_SIZE
                    if TEAM_MODE and (not forming_team) and ts.get('searching') and (_search_started_at['t'] is None):
                        _search_started_at['t'] = ts.get('search_started_at') or asyncio.get_running_loop().time()
                    if holding_max:
                        st_label = 'IN_MATCH'
                    elif _search_started_at['t'] is not None or (TEAM_MODE and ts.get('searching') and (not forming_team)):
                        st_label = 'SEARCHING'
                    elif active > 0:
                        st_label = 'IN_MATCH'
                    elif TEAM_MODE and forming_team:
                        st_label = 'IN_TEAM'
                    else:
                        st_label = 'ONLINE'
                    try:
                        bot_state.update_status(uid_str, st_label, active)
                    except Exception:
                        pass
                    now = asyncio.get_running_loop().time()
                    any_peer_holding = False
                    if MAX_CONCURRENT_MATCHES > 0 and TEAM_MODE and (forming_team or _search_started_at['t'] is None) and (not holding_max):
                        try:
                            async with ts['lock']:
                                _pids = list(ts['peers'].keys())
                            for _pid in _pids:
                                if await _get_match_count(_pid) >= MAX_CONCURRENT_MATCHES:
                                    any_peer_holding = True
                                    break
                        except Exception:
                            pass
                    waiting_peers = TEAM_MODE and len(ts['peers']) < TEAM_BOTS
                    _resting_now = _get_post_match_wait([uid_str] + (list(ts['peers'].keys()) if TEAM_MODE else [])) > 0.0
                    if holding_max or any_peer_holding or waiting_peers or _resting_now:
                        connection_start_time = now
                        last_watchdog_check = now
                        no_response_count = 0
                    elif forming_team or _search_started_at['t'] is None:
                        no_response_count = 0
                        if now - connection_start_time >= MATCH_SEARCH_TIMEOUT + 30.0:
                            await _trigger_squad_restart(ts, f'Team wait >{int(MATCH_SEARCH_TIMEOUT + 30)}s -> restarting squad')
                            raise ConnectionError('Team wait restart')
                    elif now - last_watchdog_check >= MATCH_WATCHDOG_CHECK:
                        last_watchdog_check = now
                        search_attempts += 1
                        s_start = ts.get('search_started_at') if TEAM_MODE and ts.get('searching') else _search_started_at['t']
                        sd = now - s_start if s_start is not None else 0.0
                        is_leader_now = not TEAM_MODE or ts.get('leader_uid') == uid_str
                        if sd >= MATCH_SEARCH_TIMEOUT and is_leader_now:
                            print_info(f'[SEARCH] Still searching {int(sd)}s / {int(MATCH_SEARCH_TIMEOUT)}s...')
                        if is_leader_now and (sd >= MATCH_SEARCH_TIMEOUT or search_attempts >= MAX_SEARCH_ATTEMPTS) or (not is_leader_now and sd >= MATCH_SEARCH_TIMEOUT + 15.0):
                            if active > 0:
                                print_info(f'[SEARCH] Server full ({active} live matches) -> waiting 5s for slot before next search')
                                async with ts['lock']:
                                    ts['consecutive_search_timeouts'] = 0
                                    ts['search_started_at'] = now
                                _search_started_at['t'] = now
                                search_attempts = 0
                                await asyncio.sleep(5.0)
                                continue
                            async with ts['lock']:
                                ts['consecutive_search_timeouts'] = int(ts.get('consecutive_search_timeouts', 0)) + 1
                                c_timeouts = ts['consecutive_search_timeouts']
                            if c_timeouts >= 8:
                                print_warning(f'[SEARCH] {c_timeouts}x search timeouts -> refreshing login session for squad')
                                async with ts['lock']:
                                    ts['consecutive_search_timeouts'] = 0
                                    for _pinfo in ts['peers'].values():
                                        _pd = _pinfo.get('data') or {}
                                        for _ck in (_pd.get('auth_uid'), _pd.get('account_id')):
                                            if _ck:
                                                cache_invalidate(str(_ck))
                                if current_account_data:
                                    for _ck in (current_account_data.get('auth_uid'), current_account_data.get('account_id')):
                                        if _ck:
                                            cache_invalidate(str(_ck))
                                await _trigger_squad_restart(ts, f'No match in {int(MATCH_SEARCH_TIMEOUT)}s x{c_timeouts} -> refreshing session')
                                raise ConnectionError('Cache expired')
                            await _trigger_squad_restart(ts, f'No match in {int(MATCH_SEARCH_TIMEOUT)}s -> restarting search')
                            raise ConnectionError('Search timeout 90s - restart')
                    try:
                        data = await _read_next_frame()
                    except asyncio.TimeoutError:
                        if not holding_max and (not forming_team) and (_search_started_at['t'] is not None):
                            no_response_count += 1
                            if TEAM_MODE:
                                if no_response_count > max(30, int(TEAM_IDLE_ITERS_TEAM * 0.3)):
                                    raise ConnectionError('Team idle timeout')
                            elif no_response_count > 36:
                                raise ConnectionError('idle')
                        continue
                    if not data:
                        raise ConnectionError('closed')
                    hex_data = data.hex()
                    pl = len(data)
                    no_response_count = 0
                    if DEBUG_TEAM_PACKETS and (not hex_data.startswith('0300')) and (not hex_data.startswith('0600')):
                        print_info(f'[RAW-IN {uid_str}] len={pl} prefix={hex_data[:24]}')
                    if hex_data.startswith('0600') and pl > 20:
                        await _process_social_packet(data, current_account_data, tag='MAIN')
                        continue
                    if hex_data.startswith('05') and pl > 10:
                        await _handle_team_invite(hex_data, pl, uid_str, current_account_data, current_key, current_iv, writer, ts=ts)
                        continue
                    if hex_data.startswith('0300') and 10 < pl < 30:
                        continue
                    if hex_data.startswith('0300') and pl >= 150:
                        print_success(f'[MATCH FOUND] {uid_str} ({current_search_region}) -> connecting UDP...')
                        async with ts['lock']:
                            ts['searching'] = False
                            ts['search_started_at'] = None
                            ts['consecutive_search_timeouts'] = 0
                        _search_started_at['t'] = None
                        for tk in (team_coord_task, member_trigger_task):
                            if tk and (not tk.done()):
                                tk.cancel()
                        team_coord_task = None
                        member_trigger_task = None
                        _team_active['flag'] = False
                        try:
                            res = {}
                            try:
                                res = decode_protobuf_dict_safe(hex_data[10:])
                            except Exception:
                                res = {}
                            if not isinstance(res, dict) or ('5' not in res and '42' not in res):
                                for _moff in (10, 8, 6, 12, 4, 0):
                                    if _moff >= len(hex_data):
                                        continue
                                    try:
                                        _cand = decode_protobuf_dict_safe(hex_data[_moff:])
                                        if not (isinstance(_cand, dict) and ('5' in _cand or '42' in _cand)):
                                            _cand = _recursive_dict(Parser().parse(hex_data[_moff:]))
                                        if isinstance(_cand, dict) and ('5' in _cand or '42' in _cand):
                                            res = _cand
                                            break
                                    except Exception:
                                        pass
                            token = udp_key = match_code = server_ip_port = None
                            match_account_id = block_val = None
                            if '42' in res and 'data' in res['42']:
                                match_code = res['42']['data']
                            if '5' in res and 'data' in res['5']:
                                r5 = res['5']['data']
                                server_ip_port = r5.get('2', {}).get('data')
                                udp_key = r5.get('3', {}).get('data')
                                token = r5.get('4', {}).get('data')
                                if '42' in r5:
                                    match_code = r5['42']['data']
                            if '1' in res and 'data' in res['1']:
                                match_account_id = res['1']['data']
                            if '5' in res and 'data' in res['5']:
                                block_val = res['5']['data'].get('1', {}).get('data')
                            effective = match_account_id or account_id or 'BD_BOT'
                            if token and udp_key and match_code and server_ip_port:
                                try:
                                    async with ts['lock']:
                                        ts['pk_code'] = str(match_code)
                                        ts['team_code'] = str(match_code)
                                    if DEBUG_TEAM_PACKETS:
                                        print_colored(f'[PK] Room={match_code} Server={server_ip_port} Key={udp_key}', Colors.MAGENTA)
                                except Exception:
                                    pass
                                acc_tok = current_account_data.get('access_token', '') if current_account_data else ''
                                _r5d = res.get('5', {}).get('data', {}) if isinstance(res.get('5'), dict) else {}
                                def _cs_u(v, d=0):
                                    if isinstance(v, dict) and 'data' in v:
                                        return v['data']
                                    return v if v is not None else d
                                real_match_id = _cs_u(_r5d.get('1'), block_val or 0) or (block_val or 0)
                                real_map_id = _cs_u(_r5d.get('6'), 1) or 1
                                real_game_mode = _cs_u(_r5d.get('7'), 15) or 15
                                real_match_mode = _cs_u(_r5d.get('8'), 1) or 1
                                real_sleep_ms = _cs_u(_r5d.get('5'), 0) or 0
                                prepare_packets, post_packet = await cs_build_join_match_startup(
                                    token, udp_key, match_code, effective, real_match_id,
                                    server_ip=server_ip_port, region=current_search_region,
                                    client_version=client_version, access_token=acc_tok,
                                    match_id=real_match_id, country=current_search_region,
                                    map_id=real_map_id, game_mode=real_game_mode, match_mode=real_match_mode,
                                )
                                match_index = await _inc_match(uid_str)
                                try:
                                    bot_state.increment_match_started()
                                except Exception:
                                    pass
                                async with ts['lock']:
                                    _sq_ids = [int((p.get('data') or {}).get('account_id') or k) for k, p in ts['peers'].items() if str((p.get('data') or {}).get('account_id') or k).isdigit()]
                                if not _sq_ids and str(effective).isdigit():
                                    _sq_ids = [int(effective)]
                                _srv_kts = int(current_account_data.get('server_time', 0) or 0) if current_account_data else 0
                                new_match = asyncio.create_task(cs_play_game_idle(
                                    server_ip_port, prepare_packets, post_packet, udp_key, match_code,
                                    effective, current_search_region, client_version,
                                    match_index=match_index, account_jwt=token,
                                    sleep_ms=real_sleep_ms, on_match_complete=trigger_post_match_refresh,
                                    bot_uid=uid_str, squad_ids=_sq_ids, server_kts=_srv_kts,
                                ))
                                register_match_task(uid_str, new_match)
                                if current_account_data and current_account_data.get('auth_uid'):
                                    register_match_task(str(current_account_data['auth_uid']), new_match)
                                play_matches.append(new_match)
                                consecutive_parse_failures = 0
                                active_now = match_index
                                try:
                                    bot_state.update_status(uid_str, 'IN_MATCH', active_now)
                                except Exception:
                                    pass
                                _mcap = f'{active_now}/{MAX_CONCURRENT_MATCHES}' if MAX_CONCURRENT_MATCHES > 0 else f'{active_now} live'
                                print_success(f'[MATCH FOUND] {uid_str} ({current_search_region}) -> {server_ip_port} | Match #{match_index} ({_mcap}) · Instant reconnect')
                                async with ts['lock']:
                                    ts['peers'].pop(uid_str, None)
                                await _team_member_leave(uid_str, ts=ts)
                                await _close_writer_fast(writer)
                                await asyncio.sleep(NEW_MATCH_DELAY)
                                reconnects = 0
                                reconnect_count_total += 1
                                break
                            else:
                                consecutive_parse_failures += 1
                                print_warning(f'[FUNC] Non-match big pkt #{consecutive_parse_failures}')
                                if consecutive_parse_failures >= MAX_CONSECUTIVE_PARSE_FAILURES:
                                    consecutive_parse_failures = 0
                                await _close_writer_fast(writer)
                                await asyncio.sleep(NON_MATCH_RECONNECT_DELAY)
                                break
                        except Exception as e:
                            print_error(f'[FUNC] Match parse: {e}')
                            consecutive_parse_failures += 1
                            await _close_writer_fast(writer)
                            await asyncio.sleep(NON_MATCH_RECONNECT_DELAY)
                            break
                    if 30 <= pl <= 40:
                        continue
            except asyncio.CancelledError:
                print_warning(f'[FUNC] Cancelled — cancel {len(play_matches)} UDP')
                for m in play_matches:
                    if not m.done():
                        m.cancel()
                if play_matches:
                    await asyncio.gather(*play_matches, return_exceptions=True)
                play_matches.clear()
                if gateway_ping_task:
                    gateway_ping_task.cancel()
                async with ts['lock']:
                    ts['peers'].pop(uid_str, None)
                    if not ts.get('fixed_leader') and ts['leader_uid'] == uid_str:
                        ts['leader_uid'] = min(ts['peers'].keys()) if ts['peers'] else None
                        if DEBUG_TEAM_PACKETS and ts['leader_uid']:
                            print_info(f"[TEAM] new leader: {ts['leader_uid']}")
                await _team_member_leave(uid_str, ts=ts)
                raise
            except Exception as e:
                if gateway_ping_task:
                    gateway_ping_task.cancel()
                err_s = str(e)
                is_clean_restart = 'restart' in err_s.lower() or 'search timeout' in err_s.lower()
                if not is_clean_restart:
                    print_warning(f'[RECONNECT] {uid_str}: {err_s}')
                play_matches[:] = [m for m in play_matches if not m.done()]
                await _close_writer_fast(writer)
                if 'Cache expired' in err_s:
                    print_warning(f'[LOGIN] Refreshing session for {uid_str}')
                    break
                if conn_opened_at and time.time() - conn_opened_at < 4.0 and (not is_clean_restart):
                    instant_drops += 1
                    if instant_drops >= 3:
                        print_warning(f'[LOGIN] {uid_str} dropped immediately {instant_drops}x -> invalidating cache & re-logging in')
                        try:
                            if current_account_data:
                                for ck in (current_account_data.get('auth_uid'), current_account_data.get('account_id')):
                                    if ck:
                                        cache_invalidate(str(ck))
                        except Exception:
                            pass
                        break
                elif conn_opened_at and time.time() - conn_opened_at >= 10.0:
                    instant_drops = 0
                if is_clean_restart:
                    reconnects = 0
                    await asyncio.sleep(0.1)
                    continue
                reconnect_count_total += 1
                reconnects += 1
                if reconnects > max_reconnects:
                    reconnects = 0
                    await asyncio.sleep(0.5)
                    continue
                await asyncio.sleep(bypass_human_reconnect_delay(reconnects))
            finally:
                _team_active['flag'] = False
                for tk in (team_coord_task, member_trigger_task):
                    if tk and (not tk.done()):
                        tk.cancel()
                        try:
                            await tk
                        except (asyncio.CancelledError, Exception):
                            pass
                if gateway_ping_task:
                    gateway_ping_task.cancel()
                await _close_writer_fast(writer)
                async with ts['lock']:
                    ts['peers'].pop(uid_str, None)
                    if not ts.get('fixed_leader') and ts['leader_uid'] == uid_str:
                        ts['leader_uid'] = min(ts['peers'].keys()) if ts['peers'] else None
                        if DEBUG_TEAM_PACKETS and ts['leader_uid']:
                            print_info(f"[TEAM] new leader: {ts['leader_uid']}")
                await _team_member_leave(uid_str, ts=ts)
                _team_active['flag'] = True
    except asyncio.CancelledError:
        for m in play_matches:
            if not m.done():
                m.cancel()
        if play_matches:
            await asyncio.gather(*play_matches, return_exceptions=True)
        play_matches.clear()
        raise


build_auth_datagram = cs_build_auth_datagram
build_join_info_head = cs_build_join_info_head
build_join_post_body = cs_build_join_post_body
build_join_match_startup = cs_build_join_match_startup
play_game_idle = cs_play_game_idle
functional_cs_ranked = functional_battle_royale

async def informational(addrs, starter_packet, key, iv, region='ID', max_reconnects=3):
    reconnects = 0
    if not addrs or ':' not in str(addrs):
        return
    ip, port = addrs.split(':')
    if str(port) == '39699':
        return
    while True:
        writer = None
        ping_task = None
        try:
            rip = await resolve_host_cloudflare(ip, fallback_tcp=True)
            reader, writer = await asyncio.wait_for(asyncio.open_connection(rip, int(port), family=socket.AF_INET), timeout=8.0)
            rs = writer.get_extra_info('socket')
            if rs:
                optimize_tcp_socket(rs)
            writer.write(bytes.fromhex(starter_packet))
            await writer.drain()
            reconnects = 0
            try:
                ka = await send_keep_alive(region)
                if ka and (not writer.is_closing()):
                    writer.write(ka)
                    await asyncio.wait_for(writer.drain(), timeout=3)
            except Exception:
                pass

            async def info_ka():
                ka = await send_keep_alive(region)
                while True:
                    await asyncio.sleep(bypass_ka_jitter(8.0))
                    try:
                        if writer and (not writer.is_closing()):
                            writer.write(ka)
                            await writer.drain()
                    except Exception:
                        break
            ping_task = asyncio.create_task(info_ka())
            while True:
                data = await reader.read(8192)
                if not data:
                    raise ConnectionError('closed')
        except asyncio.CancelledError:
            if ping_task:
                ping_task.cancel()
            if writer:
                try:
                    writer.close()
                    await writer.wait_closed()
                except Exception:
                    pass
            raise
        except Exception:
            if ping_task:
                ping_task.cancel()
            if writer:
                try:
                    writer.close()
                    await writer.wait_closed()
                except Exception:
                    pass
            reconnects += 1
            if reconnects > max_reconnects:
                await asyncio.sleep(3)
                reconnects = 0
            else:
                await asyncio.sleep(1)

def _register_credentials(ad):
    try:
        acc_id = str(ad['account_id'])
        bot_state.account_credentials[acc_id] = ad
        if ad.get('auth_uid'):
            bot_state.account_credentials[str(ad['auth_uid'])] = ad
        if ad.get('auth_token'):
            bot_state.account_credentials[f"tok_{ad['auth_token'][:20]}"] = ad
    except Exception:
        pass

async def refresh_account_profile(ad_or_uid):
    try:
        if isinstance(ad_or_uid, str):
            uid = str(ad_or_uid)
            ad = bot_state.account_credentials.get(uid)
        else:
            ad = ad_or_uid
            uid = str(ad.get('account_id')) if ad else '?'
        if not ad:
            return
        url = ad.get('server_url')
        token = ad.get('token')
        rel = ad.get('release_version')
        payload = ad.get('login_payload_data')
        if not (url and token and rel and payload):
            return
        res = await send_getlogin(payload, url, token, rel)
        if not res:
            return
        rp, dd = res

        def _si(v, d):
            try:
                if v is None or v == '':
                    return d
                return int(v)
            except Exception:
                return d
        level = _si(get_proto_field(dd, 6, None), None)
        exp = _si(get_proto_field(dd, 7, None), None)
        likes = _si(get_proto_field(dd, 8, None), None)
        try:
            nick = rp.nickname or get_proto_field(dd, 4, '') or ''
        except Exception:
            nick = ''
        if level is None and exp is None:
            return
        level = level if level is not None else 1
        exp = exp if exp is not None else 0
        likes = likes if likes is not None else 0
        acc_id = str(ad['account_id'])
        old_lv = 0
        old_ex = 0
        try:
            if acc_id in bot_state.accounts:
                old_lv = int(bot_state.accounts[acc_id].get('level', 0) or 0)
                old_ex = int(bot_state.accounts[acc_id].get('exp', 0) or 0)
        except Exception:
            pass
        try:
            bot_state.update_exp(acc_id, exp, level)
        except Exception:
            pass
        if likes > 0 and acc_id in bot_state.accounts:
            bot_state.accounts[acc_id]['likes'] = likes
        if nick and acc_id in bot_state.accounts:
            bot_state.accounts[acc_id]['nickname'] = nick
        _update_cache_profile(ad, level, exp)
        ad['level'] = level
        ad['exp'] = exp
        if likes > 0:
            ad['likes'] = likes
        if nick:
            ad['nickname'] = nick
        pass
    except Exception:
        pass

GETLOGINDATA_GATEWAY_URL = "https://get-login-data-zx-omega.vercel.app/getlogindata"


def _parse_gateway_account_obj(raw: dict, uid: str, password: str, region_hint: str = "BD") -> Optional[Any]:
    if not isinstance(raw, dict):
        return None
    err_s = str(raw.get("error") or raw.get("message") or raw.get("msg") or "").lower()
    if raw.get("banned") is True or any(w in err_s for w in ("ban", "suspend", "frozen", "protection bypass")):
        return "BANNED"
    d = raw.get("data") if isinstance(raw.get("data"), dict) else raw
    if isinstance(d.get("result"), dict):
        d = d["result"]
    elif isinstance(d.get("login_data"), dict):
        merged = dict(d)
        merged.update(d["login_data"])
        d = merged

    jwt_tok = d.get("token") or d.get("jwt") or d.get("jwt_token") or d.get("bearer_token")
    if not jwt_tok or not isinstance(jwt_tok, str) or len(jwt_tok) < 20:
        return None

    acc_id = d.get("account_id") or d.get("acc_id") or d.get("game_uid") or d.get("external_id")
    if not acc_id:
        try:
            pb_part = jwt_tok.split(".")[1]
            dj = json.loads(base64.urlsafe_b64decode(pb_part + "=" * (-len(pb_part) % 4)))
            acc_id = dj.get("account_id") or dj.get("external_id") or dj.get("uid")
        except Exception:
            acc_id = uid
    acc_id = str(acc_id or uid)

    def _to_16_bytes(val, fallback):
        if isinstance(val, (bytes, bytearray)) and len(val) == 16:
            return bytes(val)
        if isinstance(val, str) and val:
            try:
                b = bytes.fromhex(val)
                if len(b) == 16:
                    return b
            except Exception:
                pass
            if len(val) == 16:
                return val.encode("latin1")
        return fallback

    ak = _to_16_bytes(d.get("aes_ak") or d.get("aes_key") or d.get("key"), AES_KEY)
    iv = _to_16_bytes(d.get("iv_i") or d.get("aes_iv") or d.get("iv"), AES_IV)

    srv_url = str(d.get("server_url") or d.get("url") or d.get("client_url") or "https://clientbp.ppmainecoonghj.com").strip()
    if srv_url and not srv_url.startswith(("http://", "https://")):
        srv_url = "https://" + srv_url

    func_addrs = str(d.get("functional_addrs") or d.get("gateway") or d.get("ip_port") or d.get("ip") or "202.81.106.94:39699").strip()
    if func_addrs and ":" not in func_addrs:
        func_addrs = f"{func_addrs}:39699"
    info_addrs = str(d.get("informational_addrs") or d.get("chat_addrs") or "202.81.106.13:39801").strip()

    try:
        lvl = int(d.get("level") or 2)
    except Exception:
        lvl = 2
    try:
        exp_v = int(d.get("exp") or 48)
    except Exception:
        exp_v = 48
    try:
        likes_v = int(d.get("likes") or 0)
    except Exception:
        likes_v = 0
    try:
        st_v = int(d.get("server_time") or d.get("timestamp") or time.time())
    except Exception:
        st_v = int(time.time())

    nick = str(d.get("nickname") or d.get("name") or f"BZ_{str(uid)[-4:]}")
    reg = str(d.get("region") or d.get("lock_region") or region_hint or "BD").upper()

    return {
        "uid": str(uid),
        "password": str(password),
        "account_id": int(acc_id) if acc_id.isdigit() else acc_id,
        "nickname": nick,
        "region": reg,
        "level": lvl,
        "exp": exp_v,
        "likes": likes_v,
        "open_id": str(d.get("open_id") or ""),
        "access_token": str(d.get("access_token") or jwt_tok[:32]),
        "platform": str(d.get("platform") or "4"),
        "token": jwt_tok,
        "server_time": st_v,
        "aes_ak": ak,
        "iv_i": iv,
        "functional_addrs": func_addrs,
        "informational_addrs": info_addrs,
        "release_version": str(d.get("release_version") or "OB55"),
        "client_version": str(d.get("client_version") or "1.132.21"),
        "server_url": srv_url,
        "login_host": str(d.get("login_host") or "https://loginbp.ppmainecoonghj.com/"),
        "login_payload_data": b"",
        "auth_type": "guest",
        "auth_uid": str(uid),
        "auth_password": str(password),
    }


async def fetch_getlogindata_gateway_single(uid: str, password: str, region_hint: str = "BD") -> Optional[Any]:
    try:
        r = await client.get(
            GETLOGINDATA_GATEWAY_URL,
            params={"uid": str(uid), "pass": str(password)},
            timeout=15.0,
        )
        if r.status_code == 200:
            j = r.json()
            if isinstance(j, dict):
                parsed = _parse_gateway_account_obj(j, str(uid), str(password), region_hint=region_hint)
                if parsed:
                    return parsed
    except Exception:
        pass
    return None


async def fetch_getlogindata_gateway_batch(accounts: list, region_hint: str = "BD") -> Dict[str, Any]:
    results_map: Dict[str, Any] = {}
    if not accounts:
        return results_map
    payload_list = []
    pwd_map: Dict[str, str] = {}
    for a in accounts:
        if not isinstance(a, dict):
            continue
        u = str(a.get("uid") or "").strip()
        p = str(a.get("password") or a.get("pass") or "").strip()
        if u and p:
            payload_list.append({"uid": u, "pass": p})
            pwd_map[u] = p
    if not payload_list:
        return results_map
    try:
        r = await client.post(
            GETLOGINDATA_GATEWAY_URL,
            json={"accounts": payload_list},
            timeout=25.0,
        )
        if r.status_code == 200:
            j = r.json()
            items = []
            if isinstance(j, list):
                items = j
            elif isinstance(j, dict):
                for key in ("results", "accounts", "data", "items"):
                    if isinstance(j.get(key), list):
                        items = j[key]
                        break
                if not items and (j.get("uid") or j.get("token") or j.get("jwt") or j.get("jwt_token")):
                    items = [j]
            for idx, item in enumerate(items):
                if not isinstance(item, dict):
                    continue
                u_item = str(item.get("uid") or (item.get("data", {}).get("uid") if isinstance(item.get("data"), dict) else "") or (payload_list[idx]["uid"] if idx < len(payload_list) else "")).strip()
                p_item = pwd_map.get(u_item) or str(item.get("pass") or item.get("password") or "")
                if not u_item:
                    continue
                parsed = _parse_gateway_account_obj(item, u_item, p_item, region_hint=region_hint)
                if parsed:
                    results_map[u_item] = parsed
                    if isinstance(parsed, dict):
                        _register_credentials(parsed)
                        cache_set(u_item, parsed)
    except Exception:
        pass
    return results_map

async def process_account_uid_pass(uid, password, region_hint=None):
    cached = cache_get(uid)
    if cached and cached.get('token') and cached.get('access_token'):
        if DEBUG_TEAM_PACKETS: print_success(f"[CACHE] {uid} loaded")
        acc_id = str(cached['account_id'])
        bot_state.register_account(
            uid=acc_id,
            nickname=cached.get('nickname', f"Player_{acc_id}"),
            region=cached.get('region', 'BD'),
            level=cached.get('level', 1),
            exp=cached.get('exp', 0),
            likes=cached.get('likes', 0),
            token=cached.get('token'),
            auth_uid=str(uid),
        )
        _register_credentials(cached); return cached
    print_info(f"[LOGIN] UID {uid} via ZX GetLoginData Gateway...")
    try:
        region_hint = str(region_hint or "BD").upper()
        gw_res = await fetch_getlogindata_gateway_single(str(uid), str(password), region_hint=region_hint)
        if gw_res == "BANNED":
            return "BANNED"
        if isinstance(gw_res, dict) and gw_res.get("token"):
            acc_id = str(gw_res["account_id"])
            bot_state.register_account(
                uid=acc_id, nickname=gw_res["nickname"], region=gw_res["region"],
                level=gw_res["level"], exp=gw_res["exp"], likes=gw_res["likes"],
                token=gw_res["token"], auth_uid=str(uid),
            )
            print_success(f"[GATEWAY OK] {acc_id} | {gw_res['nickname']} | Lvl{gw_res['level']} | CS RANKED")
            _register_credentials(gw_res)
            cache_set(str(uid), gw_res)
            return gw_res
        lang_hint = REGION_LANG.get(region_hint, "en")
        vc = await version_config(region_hint)
        if not vc: return None
        # version_config returns (latest_release_version, remote_version,
        #                        server_url, gop_1, app_version)
        rel, cv, su, _gop_1, _app_ver = vc
        tg = await get_access_token(uid, password)
        if tg == "BANNED": return "BANNED"
        if not tg: return None
        oid, at, pf = tg
        dev = get_device_for_account(uid)
        lpd_gl = None
        try:
            ml_payload, gl_payload = await get_payload(at, oid, str(pf), cv, lang_code=lang_hint, region=region_hint, uid_hint=uid)
            lpd = ml_payload
            lpd_gl = gl_payload
        except Exception:
            lpd = await build_majorlogin_payload(oid, at, pf, cv, dev, region=region_hint)
        if not lpd: return None
        mresp = await send_majorlogin(lpd, rel, su)
        if mresp == "BANNED": return "BANNED"
        if mresp is None: return None
        eff_region = mresp.region or region_hint or 'BD'
        eff_srv_url = _normalize_server_url(mresp.url, eff_region)
        gl = await send_getlogin(lpd_gl or lpd, eff_srv_url, mresp.token, rel)
        if gl is None: return None
        rp, dd = gl
        acc_id = str(mresp.account_id)
        level = int(get_proto_field(dd, 6, 1) or 1)
        exp = int(get_proto_field(dd, 7, 0) or 0)
        likes = int(get_proto_field(dd, 8, 0) or 0)
        nick = rp.nickname or get_proto_field(dd, 4, f"Player_{acc_id}")
        region = mresp.region or get_proto_field(dd, 3, "ID")
        bot_state.register_account(
            uid=acc_id, nickname=nick, region=region,
            level=level, exp=exp, likes=likes,
            token=mresp.token, auth_uid=str(uid),
        )
        print_success(f"[OK] {acc_id} | {nick} | Lvl{level} | CS RANKED")
        ad = {
            'account_id': mresp.account_id, 'nickname': nick, 'region': region,
            'level': level, 'exp': exp, 'likes': likes,
            'open_id': oid, 'access_token': at, 'platform': str(pf),
            'token': mresp.token, 'server_time': mresp.server_time,
            'aes_ak': mresp.aes_ak, 'iv_i': mresp.iv_i,
            'functional_addrs': rp.functional_addrs or get_proto_field(dd, 14),
            'informational_addrs': rp.informational_addrs or get_proto_field(dd, 32),
            'release_version': rel, 'client_version': cv, 'server_url': _normalize_server_url(eff_srv_url, region),
            'login_host': str(su),
            'login_payload_data': lpd_gl or lpd,
            'auth_type': 'guest', 'auth_uid': uid, 'auth_password': password,
        }
        _register_credentials(ad); cache_set(uid, ad); return ad
    except Exception as e:
        print_error(f"process_account_uid_pass: {e}")
        traceback.print_exc(); return None

async def process_account_token(access_token):
    cache_key = f"tok_{access_token[:20]}"
    cached = cache_get(cache_key)
    if cached:
        acc_id = str(cached['account_id'])
        bot_state.register_account(uid=acc_id,
            nickname=cached.get('nickname', f"Player_{acc_id}"),
            region=cached.get('region', 'ID'),
            level=cached.get('level', 1), exp=cached.get('exp', 0),
            likes=cached.get('likes', 0))
        _register_credentials(cached); return cached
    print_info("[LOGIN] Token...")
    try:
        vc = await version_config()
        if not vc: return None
        rel, cv, su, _gop_1, _app_ver = vc
        import requests
        url = f"https://100067.connect.garena.com/oauth/token/inspect?token={access_token}"
        hdrs = {"User-Agent": "GarenaMSDK/4.0.19P4(G011A ;Android 9;en;US;)"}
        resp = await asyncio.to_thread(requests.get, url, headers=hdrs, timeout=10)
        d = resp.json()
        if 'error' in d: return None
        oid = d.get('open_id'); pf = d.get('platform', 4)
        if not oid: return None
        dev = get_device_for_account(oid)
        lpd, lpd_gl = await get_payload(access_token, oid, str(pf), cv, region="ID", uid_hint=oid)
        if not lpd: return None
        mresp = await send_majorlogin(lpd, rel, su)
        if mresp == "BANNED": return "BANNED"
        if mresp is None: return None
        eff_region = mresp.region or region_hint or 'BD'
        eff_srv_url = _normalize_server_url(mresp.url, eff_region)
        gl = await send_getlogin(lpd_gl or lpd, eff_srv_url, mresp.token, rel)
        if gl is None: return None
        rp, dd = gl
        acc_id = str(mresp.account_id)
        level = int(get_proto_field(dd, 6, 1) or 1)
        exp = int(get_proto_field(dd, 7, 0) or 0)
        likes = int(get_proto_field(dd, 8, 0) or 0)
        nick = rp.nickname or get_proto_field(dd, 4, f"Player_{acc_id}")
        region = mresp.region or get_proto_field(dd, 3, "ID")
        bot_state.register_account(
            uid=acc_id, nickname=nick, region=region,
            level=level, exp=exp, likes=likes,
            token=mresp.token,
        )
        ad = {
            'account_id': mresp.account_id, 'nickname': nick, 'region': region,
            'level': level, 'exp': exp, 'likes': likes,
            'open_id': oid, 'access_token': access_token, 'platform': str(pf),
            'token': mresp.token, 'server_time': mresp.server_time,
            'aes_ak': mresp.aes_ak, 'iv_i': mresp.iv_i,
            'functional_addrs': rp.functional_addrs or get_proto_field(dd, 14),
            'informational_addrs': rp.informational_addrs or get_proto_field(dd, 32),
            'release_version': rel, 'client_version': cv, 'server_url': _normalize_server_url(eff_srv_url, region),
            'login_payload_data': lpd,
            'auth_type': 'token', 'auth_token': access_token,
        }
        _register_credentials(ad); cache_set(cache_key, ad); return ad
    except Exception as e:
        print_error(f"process_account_token: {e}"); return None


async def run_account_worker(ad, label, group_id=None, clan_id=None):
    acc_id = str(ad['account_id'])
    info_task = None
    exp_task = None
    ping_task = None
    cap_task = None
    if not ad.get('token'):
        print_warning(f'[CACHE] {label} missing JWT token -> re-login')
        cache_invalidate(str(ad.get('auth_uid') or label))
        return
    try:
        reg = ad.get('region', 'ID')
        ad['server_url'] = _normalize_server_url(ad.get('server_url'), reg)
        tcp_online = await build_tcp_startup_packet(ad['account_id'], ad['token'], ad['server_time'], ad['aes_ak'], ad['iv_i'], region=reg, typ='OnLine')
        tcp_chat = await build_tcp_startup_packet(ad['account_id'], ad['token'], ad['server_time'], ad['aes_ak'], ad['iv_i'], region=reg, typ='ChaT')
        if ENABLE_HOMOR_EQUIP:
            _huid = str(ad.get('auth_uid') or acc_id)
            with _homor_file_lock:
                _hdone = set()
                if os.path.exists(HOMOR_ROLES_FILE):
                    try:
                        with open(HOMOR_ROLES_FILE, 'r', encoding='utf-8') as _hf:
                            _hdone = set(json.load(_hf))
                    except Exception:
                        _hdone = set()
            if _huid not in _hdone:
                try:
                    _hok = await init_homor_roles(ad['token'], ad['server_url'], ad.get('release_version', 'OB55'))
                    if _hok:
                        with _homor_file_lock:
                            _hdone2 = set()
                            if os.path.exists(HOMOR_ROLES_FILE):
                                try:
                                    with open(HOMOR_ROLES_FILE, 'r', encoding='utf-8') as _hf:
                                        _hdone2 = set(json.load(_hf))
                                except Exception:
                                    _hdone2 = set()
                            _hdone2.add(_huid)
                            try:
                                with open(HOMOR_ROLES_FILE, 'w', encoding='utf-8') as _hf:
                                    json.dump(sorted(_hdone2), _hf)
                            except Exception:
                                pass
                except Exception as _he:
                    print_warning(f'[ROLE] {_huid}: {_he}')
        _target_clan = str(clan_id or CLAN_ID or '').strip()
        if (AUTO_JOIN_CLAN or bool(clan_id)) and _target_clan:
            _auid = str(ad.get('auth_uid') or acc_id)
            with _clan_file_lock:
                _done = set()
                if os.path.exists(CLAN_STATE_FILE):
                    try:
                        with open(CLAN_STATE_FILE, 'r', encoding='utf-8') as _cf:
                            _done = set(json.load(_cf))
                    except Exception:
                        _done = set()
            if _auid in _done:
                print_info(f'[CLAN] {_auid} already in clan (saved) - skip')
            else:
                _okj = False
                for _ct in range(2):
                    try:
                        await asyncio.sleep(1.0 if _ct == 0 else 15.0)
                        _okj, _errj = await join_clan(ad['token'], _target_clan, region_hint=reg, server_url=ad.get('server_url'))
                        if _okj:
                            break
                        if 'ALREADY_IN' in str(_errj).upper():
                            print_info(f'[CLAN] {_auid} already in a clan - done')
                            _okj = True
                            break
                    except Exception as _ce:
                        print_warning(f'[CLAN] {_ce}')
                if _okj:
                    with _clan_file_lock:
                        _done2 = set()
                        if os.path.exists(CLAN_STATE_FILE):
                            try:
                                with open(CLAN_STATE_FILE, 'r', encoding='utf-8') as _cf:
                                    _done2 = set(json.load(_cf))
                            except Exception:
                                _done2 = set()
                        _done2.add(_auid)
                        try:
                            with open(CLAN_STATE_FILE, 'w', encoding='utf-8') as _cf:
                                json.dump(sorted(_done2), _cf)
                        except Exception:
                            pass
        if USER_GAME_UID:

            async def _cap_friend_loop():
                while True:
                    await asyncio.sleep(20)
                    try:
                        _url = f"{ad['server_url'].rstrip('/')}/ConfirmFriendRequest"
                        _pl = bytes.fromhex(encrypt_api(create_proto({'1': int(USER_GAME_UID), '2': int(acc_id)}).hex()))
                        _hd = {'authorization': f"Bearer {ad['token']}", 'host': ad['server_url'].replace('https://', '').split('/')[0], 'x-ga': 'v1 1', 'content-type': 'application/x-www-form-urlencoded', 'accept-encoding': 'deflate, gzip', 'releaseversion': str(ad.get('release_version', 'OB55')), 'user-agent': 'UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)', 'accept': '*/*', 'x-unity-version': '2018.4.12f1'}
                        await client.post(_url, headers=_hd, content=_pl, timeout=8.0)
                    except Exception:
                        pass
            cap_task = asyncio.create_task(_cap_friend_loop())
        info_task = None
        if ad.get('informational_addrs') and ad['informational_addrs'] != ad.get('functional_addrs'):
            try:
                info_task = asyncio.create_task(informational(ad['informational_addrs'], tcp_chat, ad['aes_ak'], ad['iv_i'], region=reg))
            except Exception:
                info_task = None
        if ENABLE_HTTP_PING:
            _phost = str(ad.get('login_host') or PING_URL).rstrip('/')
            _purl = _phost if _phost.endswith('/Ping') else _phost + '/Ping'
            ping_task = asyncio.create_task(ping_worker(acc_id, ad['token'], ad.get('release_version', 'OB55'), region=reg, ping_url=_purl))
            if DEBUG_TEAM_PACKETS:
                print_success(f'[PING] Started {acc_id}')

        async def exp_refresher():
            try:
                f = bot_state.account_credentials.get(acc_id)
                if f:
                    await refresh_account_profile(f)
            except Exception:
                pass
            while True:
                await asyncio.sleep(EXP_REFRESH_INTERVAL + random.uniform(-3.0, 3.0))
                try:
                    f = bot_state.account_credentials.get(acc_id)
                    if f:
                        await refresh_account_profile(f)
                except Exception:
                    pass
        exp_task = asyncio.create_task(exp_refresher())
        await functional_battle_royale(ad['functional_addrs'], tcp_online, ad.get('region', 'BD'), ad.get('client_version', '1.132.21'), ad['aes_ak'], ad['iv_i'], account_id=acc_id, account_data=ad, account_level=int(ad.get('level', 2) or 2), group_id=group_id)
    except asyncio.CancelledError:
        raise
    except Exception as e:
        print_error(f'run_account_worker {label}: {e}')
    finally:
        for t in (info_task, exp_task, ping_task, cap_task):
            if t and (not t.done()):
                t.cancel()
        for t in (info_task, exp_task, ping_task, cap_task):
            if t:
                try:
                    await t
                except Exception:
                    pass

async def account_loop_guest(uid, password, region_override=None, clan_override=None, group_id=None):
    while True:
        try:
            print_info(f'[LOGIN] Guest {uid}...')
            try:
                bot_state.update_status(str(uid), 'CONNECTING', None)
            except Exception:
                pass
            ad = await process_account_uid_pass(uid, password, region_hint=region_override)
            if ad == 'BANNED':
                print_error(f'[BANNED] Account {uid} permanently banned — stopping worker')
                try:
                    bot_state.update_status(str(uid), 'ERROR')
                except Exception:
                    pass
                break
            if not ad:
                print_error(f'Login failed {uid}, retry 2s')
                try:
                    bot_state.update_status(str(uid), 'ERROR')
                except Exception:
                    pass
                await asyncio.sleep(2)
                continue
            if region_override:
                ad['region'] = region_override
            if ad.get('account_id'):
                bot_state.register_account(uid=str(ad['account_id']), nickname=ad.get('nickname', f"Player_{ad['account_id']}"), region=ad.get('region', 'BD'), level=ad.get('level', 1), exp=ad.get('exp', 0), likes=ad.get('likes', 0), token=ad.get('token'), auth_uid=str(uid))
            await run_account_worker(ad, uid, group_id=group_id, clan_id=clan_override)
            print_warning(f'Session end {uid}, reconnect 0.15s')
            await asyncio.sleep(0.15)
        except asyncio.CancelledError:
            print_warning(f'Worker {uid} stopped')
            cancel_matches_for_uid(uid)
            try:
                bot_state.update_status(str(uid), 'OFFLINE', 0)
            except Exception:
                pass
            break
        except Exception as e:
            print_error(f'Error {uid}: {e}, retry 1.5s')
            await asyncio.sleep(1.5)

async def account_loop_token(token):
    label = token[:10]
    while True:
        try:
            ad = await process_account_token(token)
            if not ad:
                print_error('Login token fail, retry 2s')
                await asyncio.sleep(2)
                continue
            acc_id = str(ad['account_id'])
            await run_account_worker(ad, acc_id)
            await asyncio.sleep(0.15)
        except asyncio.CancelledError:
            print_warning(f'Token {label} stopped')
            break
        except Exception as e:
            print_error(f'Token error: {e}, retry 1.5s')
            await asyncio.sleep(1.5)

def load_accounts():
    accounts = []
    if os.path.exists(ACCOUNTS_FILE):
        try:
            with open(ACCOUNTS_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, list):
                    accounts = data
        except Exception as e:
            print_error(f'load: {e}')
    if not accounts and FALLBACK_UID and FALLBACK_PASSWORD:
        accounts.append({'uid': FALLBACK_UID, 'password': FALLBACK_PASSWORD})
    return accounts

async def main():
    global TEAM_BOTS, USER_GAME_UID, CLAN_ID, AUTO_JOIN_CLAN, GEN_NAME_PREFIX
    print_colored('          F F   W A R   C S   -   L I N U X   E D I T I O N', Colors.CYAN)
    loop = asyncio.get_running_loop()

    async def _ask(prompt: str) -> str:
        return (await loop.run_in_executor(None, input, prompt)).strip()
    print_info('1) Mere saath khelo   (3 bots + tum - friend request + invite)')
    print_info('2) Normal             (4 bots aapas mein khelenge)')
    _mode = (await _ask('Option chuno (1/2): ')).lower()
    if _mode.startswith('1') or 'mere' in _mode or 'me' == _mode:
        TEAM_BOTS = 3
        USER_GAME_UID = await _ask('Apna game UID do: ')
        if not USER_GAME_UID.isdigit():
            print_warning('UID sahi nahi - normal mode (4 bots)')
            TEAM_BOTS, USER_GAME_UID = (4, '')
        else:
            print_success(f'[MODE] 3 bots + captain {USER_GAME_UID}')
            print_info('[i] 3 bots ko friend request bhejo - wo auto-accept karenge')
    else:
        TEAM_BOTS = 4
        print_success('[MODE] normal - 4 bots')
    _clan = await _ask('Clan UID (khali = skip): ')
    if _clan.isdigit():
        CLAN_ID, AUTO_JOIN_CLAN = (_clan, True)
        print_success(f'[CLAN] clan {_clan} set - sab bots join karenge')
    print_info(f'Match interval: {START_MATCH_INTERVAL}s | Offline: {NEW_MATCH_DELAY}s')
    print_info('Mode: CS RANKED ONLY')
    print_info(f'GLORY counter resumed: {GLORY_COUNT}')
    _accs = load_accounts()
    if len(_accs) < TEAM_BOTS:
        _need = TEAM_BOTS - len(_accs)
        _pfx = await _ask('Bot naam prefix (khali = glory_): ')
        if _pfx:
            GEN_NAME_PREFIX = _pfx if _pfx.endswith('_') else _pfx + '_'
        print_info(f'[GEN] accounts {len(_accs)}/{TEAM_BOTS} - {_need} naye {GEN_NAME_PREFIX}xxxx accounts ban rahe...')
        try:
            _gen = await auto_generate_accounts(_need)
            print_success(f'[GEN] {_gen}/{_need} accounts save hue')
        except Exception as _ge:
            print_warning(f'[GEN] fail: {_ge}')
    _accs = load_accounts()[:TEAM_BOTS]

    async def on_account_added(data):
        if 'token' in data and data['token']:
            t = str(data['token']).strip()
            task = asyncio.create_task(account_loop_token(t))
            bot_state.account_workers[t[:10]] = task
        elif 'uid' in data and 'password' in data:
            u = str(data['uid']).strip()
            p = str(data['password']).strip()
            task = asyncio.create_task(account_loop_guest(u, p))
            bot_state.account_workers[u] = task

    async def on_refresh_account(uid):
        await refresh_account_profile(uid)
    try:
        bot_state.refresh_callbacks['on_account_added'] = on_account_added
        bot_state.refresh_callbacks['on_refresh_account'] = on_refresh_account
    except Exception:
        pass
    if not _accs:
        print_warning(f'No accounts in {ACCOUNTS_FILE}.')
    for acc in _accs:
        if acc.get('token'):
            t = asyncio.create_task(account_loop_token(acc['token']))
            bot_state.account_workers[acc['token'][:10]] = t
        elif acc.get('uid') and acc.get('password'):
            u = str(acc['uid'])
            t = asyncio.create_task(account_loop_guest(u, acc['password']))
            bot_state.account_workers[u] = t
    try:
        while True:
            await asyncio.sleep(1)
    except (KeyboardInterrupt, asyncio.CancelledError):
        print_warning('Shutting down...')
        for t in list(bot_state.account_workers.values()):
            t.cancel()
        await asyncio.gather(*bot_state.account_workers.values(), return_exceptions=True)
        print_success('Closed.')
if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print_warning('stopped')