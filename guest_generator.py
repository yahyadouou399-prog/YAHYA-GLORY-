# -*- coding: utf-8 -*-
"""
YAHYA Guest Account Generator
Built from xSTRAVEX_HEX, app.py, xJWT, and xBIO.
Unified Name: YAHYA_<random_letters>
Unified Bio:  b o t G l o r y f r e e f i re C S r a n k f p r o
"""

import base64
import hashlib
import hmac
import http.client
import json
import os
import random
import socket
import ssl
import string
import threading
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

import requests
import urllib3
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
try:
    import urllib3.util.connection as _u3_conn
    _u3_conn.allowed_gai_family = lambda: socket.AF_INET
except Exception:
    pass


# ==================== CONFIG & STRAVEX CONSTANTS ====================
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ACCOUNTS_FILE = os.path.join(CURRENT_DIR, "accounts.json")
DEVICES_FILE = os.path.join(CURRENT_DIR, "devices.json")

DEFAULT_BIO = "ig : yahya__laylahaylalah"
DEFAULT_NAME_PREFIX = "YAHYA_"

AES_KEY = b"Yg&tc%DEuh6%Zc^8"
AES_IV = b"6oyZDr22E3ychjM%"

CLIENT_HOST = "clientbp.freefireind.in"
CLIENT_SECRET = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"
APP_ID = 100067
OAUTH_REGISTER = "https://100067.connect.garena.com/api/v2/oauth/guest:register"
OAUTH_TOKEN = "https://100067.connect.garena.com/oauth/guest/token/grant"

GEN_COOKIE_POOL = [
    "datadome=y23Z3X17pgkMHEt5zY8dqxC6BIf7WJMgC0RXNbqifHT7t9zajKe_hegFb1Ie9_7JixXpz7FRGVodOn~mWPk_NrqIIhUOXDYqKOahzoRQcyEy77GWEMcdA9_MqPJeM5qv",
    "datadome=oYpIhVco_RFvLHe_T9KFd5wuY0gcQuNfrlt4rHJY5QOkwv4TGt8gPMK32MbHuBdzJyfXnXlfzNZT_2tHr2kys8AMYT2~T71QP1S78_7Pdx4JLOXdSrflPT6cOX2vsyJh",
]
OAUTH_TOKEN_V2 = "https://100067.connect.garena.com/api/v2/oauth/guest/token:grant"

def _get_tor_proxies() -> Optional[Dict[str, str]]:
    try:
        import socket as _sock
        with _sock.create_connection(("127.0.0.1", 9050), timeout=0.4):
            return {"http": "socks5h://127.0.0.1:9050", "https": "socks5h://127.0.0.1:9050"}
    except Exception:
        return None


def _rotate_tor_if_active() -> None:
    try:
        import subprocess as _sp
        _sp.run(["pkill", "-HUP", "tor"], capture_output=True, timeout=5)
        time.sleep(2.0)
    except Exception:
        pass


SERVER_GLOBAL = "https://loginbp.ppmainecoonghj.com/"
CLIENT_GLOBAL = "https://clientbp.ppmainecoonghj.com/"
RELEASE_TAG = "OB55"
REG_VERSION = "1.132.11"
REG_LANGUAGE = "en"

REQUEST_HEXES = [
    {
        "name": "/GiveAccountNewbieRoles",
        "path": "/GiveAccountNewbieRoles",
        "hex": "ec91183def30aa26faef2bbbeb313789",
    },
    {
        "name": "/ClaimAvatarProficiencyAward",
        "path": "/ClaimAvatarProficiencyAward",
        "hex": "27d278c557914a29991290fc2dc8f6d2",
    },
    {
        "name": "/ChooseHeadPic",
        "path": "/ChooseHeadPic",
        "hex": "9bb7a317cd235254fed71ec2eba1e718",
    },
    {
        "name": "/SelectPresetLoadout",
        "path": "/SelectPresetLoadout",
        "hex": (
            "d940f16bec52a77f3f627b4acb238f4e"
            "5583120a2c85fc3c3b680c7553dea56a"
            "4905de64a727f555b0ae891df34bd15e"
            "59c89a35073ea79dd877cca5e904ecf6"
            "4734384fd051101a651f0fcca1a308a7"
            "fd2a09e907e271fe7dd610faba81f6fb"
        ),
    },
    {
        "name": "/ChooseEmote",
        "path": "/ChooseEmote",
        "hex": "caf683222a25c7befeb51f59544db313",
    },
    {
        "name": "/UpdateSocialBasicInfo",
        "path": "/UpdateSocialBasicInfo",
        "hex": None,
    },
]

FIELD_22_HEX = (
    "474752450101010062020000a78910bd098e3ff2e4345d59a31db114ea088f37e32e65"
    "212ff96621793d9eb78720d0bf2ac95176569765247ada5eb01376b3b9931794a4946"
    "d76ef8890779f3f2129317e6e1cb2fdcf7b06247cea343b8d4f167eff85a2e1dfe99"
    "b4583a7e1a155dbe7f7f85cff3b223eb77222ec1228f3ee1ef6ce7f8ca24b00a554"
    "e497328812f8df74c82d519ae3e3ceab436eb145e8a517089a7cef6a4efb22214b2"
    "a4b19989b74807584afe5e52825e7ac60e19a596a9bf02d961de6a0ed2515ec6023"
    "fdb7684d9464b97b21c527ce61b6bee4ef30d20a1fa33a996952d44d44e44f2f86c"
    "768aaf2a7808ad60f91048dca0207961ba7c2555c48341b30190debc775edb2cee24"
    "4cf51fca3760ce4388be2db45e80b813b5beb9c784007b7762d7a1e428affc8a3a4"
    "cd76cbaef648a274297fde33233dccd3f272cb77f39a1affe0365a24954111f768f72"
    "0e77535af024bea2b2726c3bac992374755c3deacf09235e6865d456e651680d115a"
    "751a797225eaacdf9a513cf104526e1a32e5296e111a33ae581a63850837921df848"
    "9adfd41ea895b7cf3f5b2e45d538a6e4f032f590ccbb7daf5fa9c50adadee0799661"
    "4c3f957bda349e6c484fdf55970d1943ad7955a76671298b6d98b636b69ebde6bc94"
    "dbd93ac3393a6ae230130445b2d744189167854a5617be2393e7d8fbb5719a1b4754"
    "1ba466167e3e05a6c244f1301ee2035acf94dffc8adbde747d5cd85e35ead3acc372"
    "a59c4220e54bf63f9d80485f3de2518495c1d0f78c911d2da595911fd2a1989cf17"
    "cf3ded5f6c92dea64d675c555c11df92d6c517ca5d0d61a8962f43f76ec7e87596c"
    "8325ebf9ab0f8e6d2eca33c511ceac6980906ebd68c478665591dcecf788ec6ef34c"
    "fbe3fcc279c6147c5bf91cd43cdc9704236"
)

XOR_KEY = [
    0x30, 0x30, 0x30, 0x32, 0x30, 0x31, 0x37, 0x30,
    0x30, 0x30, 0x30, 0x30, 0x32, 0x30, 0x31, 0x37,
    0x30, 0x30, 0x30, 0x30, 0x30, 0x32, 0x30, 0x31,
    0x37, 0x30, 0x30, 0x30, 0x30, 0x30, 0x32, 0x30,
]

CLIENT_HEADERS = [
    ("User-Agent", "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)"),
    ("Accept", "*/*"),
    ("Accept-Encoding", "deflate, gzip"),
    ("X-GA-SV", "1795840794"),
    ("X-GA", "v1 1"),
    ("ReleaseVersion", "OB55"),
    ("Content-Type", "application/x-www-form-urlencoded"),
    ("X-Unity-Version", "2018.4.12f1"),
]

MSDK_AGENTS = [
    "GarenaMSDK/4.0.42(KB2003 ;Android 13;en;HK;app 2.130.1 2019118332;)",
    "GarenaMSDK/4.0.42(SM-G998B ;Android 14;en;IN;app 2.131.0 2019118527;)",
    "GarenaMSDK/4.0.42(CPH2095 ;Android 12;en;ID;app 2.129.1 2019118142;)",
    "GarenaMSDK/4.0.42(Redmi 2404ARN45A ;Android 13;en;IN;app 2.132.0 2019118721;)",
    "GarenaMSDK/4.0.42(Pixel 6 ;Android 14;en;US;app 2.131.1 2019118602;)",
    "GarenaMSDK/4.0.42(OnePlus 9 Pro ;Android 13;en;IN;app 2.132.2 2019118783;)",
    "GarenaMSDK/4.0.42(Xiaomi 13 Pro ;Android 14;en;ID;app 2.130.2 2019118441;)",
    "GarenaMSDK/4.0.42(realme RMX2189 ;Android 10;en;IN;app 2.130.0 2019118321;)",
]

UNITY_AGENTS = [
    "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
    "UnityPlayer/2021.3.27f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
    "UnityPlayer/2022.3.47f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
    "UnityPlayer/2020.3.45f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
]

DEFAULT_HEADERS = {
    "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
    "Connection": "Keep-Alive",
    "Accept-Encoding": "gzip",
    "Content-Type": "application/x-www-form-urlencoded",
    "Expect": "100-continue",
    "X-Unity-Version": "2018.4.12f1",
    "X-GA-SV": "1789535859",
    "X-GA": "v1 1",
    "ReleaseVersion": "OB55",
}


class Config:
    ACCOUNTS_FILE = ACCOUNTS_FILE
    API_HEX_KEY = CLIENT_SECRET
    API_SECRET_KEY = CLIENT_SECRET
    AES_KEY = AES_KEY
    AES_IV = AES_IV
    CLIENT_SECRET = CLIENT_SECRET
    APP_ID = APP_ID
    RELEASE_VER = RELEASE_TAG
    GAME_VERSION = REG_VERSION
    UNITY_VERSION = "2018.4.12f1"
    URL_GUEST_REGISTER = OAUTH_REGISTER
    URL_TOKEN_GRANT = OAUTH_TOKEN
    URL_MAJOR_LOGIN = "https://loginbp.ppmainecoonghj.com/MajorLogin"
    URL_MAJOR_REGISTER = "https://loginbp.ppmainecoonghj.com/MajorRegister"
    URL_NEWBIE_CHOICE = "https://loginbp.ppmainecoonghj.com/ChooseNewbieChoice"
    REGION_LANG = {
        "BD": "bn", "IND": "hi", "PK": "ur", "SG": "en", "ID": "id",
        "ME": "ar", "CIS": "ru", "TH": "th", "EU": "en", "US": "en",
        "SAC": "es", "LK": "en", "VN": "vi", "BR": "pt", "NA": "en",
    }
    BRAND = "YAHYA"
    NICK_PREFIX = DEFAULT_NAME_PREFIX
    DEFAULT_BIO = DEFAULT_BIO


_VERSION_CONFIG_CACHE: Dict[str, Tuple[str, str, str, str, str]] = {}
_FILE_LOCK = threading.Lock()
_ACC_FILE_LOCK = threading.Lock()


# ==================== PROTOBUF & CRYPTO HELPERS (app.py / xJWT / xBIO) ====================
def now_str() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def ga_sv() -> str:
    return str(int(time.time()))


def write_varint(val: int) -> bytes:
    if val < 0:
        val = (1 << 64) + val
    out = []
    while val > 127:
        out.append((val & 0x7F) | 0x80)
        val >>= 7
    out.append(val)
    return bytes(out)


def field_int(field_num: int, val: int) -> bytes:
    return write_varint((field_num << 3) | 0) + write_varint(val)


def field_str(field_num: int, val: str) -> bytes:
    enc = val.encode("utf-8")
    return write_varint((field_num << 3) | 2) + write_varint(len(enc)) + enc


def field_bytes(field_num: int, val: bytes) -> bytes:
    return write_varint((field_num << 3) | 2) + write_varint(len(val)) + val


def assemble_proto(fields: Dict[int, Any]) -> bytes:
    buf = bytearray()
    for k, v in fields.items():
        if isinstance(v, bool):
            buf.extend(field_int(k, int(v)))
        elif isinstance(v, int):
            buf.extend(field_int(k, v))
        elif isinstance(v, str):
            buf.extend(field_str(k, v))
        elif isinstance(v, (bytes, bytearray)):
            buf.extend(field_bytes(k, bytes(v)))
    return bytes(buf)


def encrypt_aes(plain: bytes) -> bytes:
    return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(plain, AES.block_size))


def aes_encrypt_hex(plain_bytes: bytes) -> str:
    return encrypt_aes(plain_bytes).hex()


def read_varint(data: bytes, offset: int) -> Tuple[int, int]:
    res, shift = 0, 0
    while True:
        if offset >= len(data):
            raise IndexError("eof")
        b = data[offset]
        res |= (b & 0x7F) << shift
        offset += 1
        if not (b & 0x80):
            break
        shift += 7
    return res, offset


def parse_proto(data: bytes) -> Dict[int, Any]:
    out: Dict[int, Any] = {}
    offset = 0
    while offset < len(data):
        try:
            tag, offset = read_varint(data, offset)
        except Exception:
            break
        field_num, wire_type = tag >> 3, tag & 0x7
        try:
            if wire_type == 0:
                val, offset = read_varint(data, offset)
                out[field_num] = val
            elif wire_type == 2:
                length, offset = read_varint(data, offset)
                chunk = data[offset:offset + length]
                offset += length
                try:
                    out[field_num] = chunk.decode("utf-8")
                except Exception:
                    out[field_num] = chunk.hex()
            elif wire_type == 1:
                out[field_num] = data[offset:offset + 8].hex()
                offset += 8
            elif wire_type == 5:
                out[field_num] = data[offset:offset + 4].hex()
                offset += 4
            else:
                break
        except Exception:
            break
    return out


def xor_open_id(open_id: str) -> bytes:
    raw = open_id.encode("utf-8")
    return bytes(x ^ XOR_KEY[i % len(XOR_KEY)] for i, x in enumerate(raw))


def sign_payload(payload: Dict[str, Any]) -> str:
    body = json.dumps(payload, separators=(",", ":"))
    return hmac.new(CLIENT_SECRET.encode("utf-8"), body.encode("utf-8"), hashlib.sha256).hexdigest()


# ==================== NAME & PASSWORD (UNIFIED YAHYA_) ====================
def generate_random_name(prefix: Optional[str] = None) -> str:
    pfx = DEFAULT_NAME_PREFIX
    if prefix:
        clean = str(prefix).strip().rstrip("_")
        if clean and clean.lower() not in ("glory", "vel"):
            pfx = f"{clean}_"
    suffix = "".join(random.choices(string.ascii_lowercase, k=5))
    return f"{pfx}{suffix}"


def random_name(prefix: Optional[str] = None) -> str:
    return generate_random_name(prefix)


def make_password() -> str:
    return "".join(random.choice("0123456789ABCDEF") for _ in range(64))


def _save_device_entry(uid_key: str, device_id: str, client_ip: str) -> None:
    with _FILE_LOCK:
        try:
            devs = {}
            if os.path.exists(DEVICES_FILE):
                with open(DEVICES_FILE, "r", encoding="utf-8") as f:
                    d = json.load(f)
                    if isinstance(d, dict):
                        devs = d
            devs[str(uid_key)] = {
                "unique_device_id": device_id,
                "client_ip": client_ip,
                "brand": "vivo",
                "model": "vivo V2152",
                "gpu_renderer": "Mali-G52 MC2",
                "gpu_version": "OpenGL ES 3.2",
                "system_software": "Android OS 13 / API-33 (TP1A.220624.014)",
            }
            tmp = DEVICES_FILE + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(devs, f, indent=2)
            os.replace(tmp, DEVICES_FILE)
        except Exception:
            pass


# ==================== VERSION CONFIG ====================
def _get_version_config(
    session: requests.Session,
    region: str = "ME",
    fallback_server: str = SERVER_GLOBAL,
    fallback_rel: str = RELEASE_TAG,
    fallback_ver: str = "1.134.21",
) -> Tuple[str, str, str]:
    reg = (region or "ME").upper()
    lang = Config.REGION_LANG.get(reg, "en")
    api_url = (
        f"https://version.ggwhitehawk.com/live/ver.php?version={fallback_ver}"
        f"&lang={lang}&device=android&channel=android&appstore=googleplay"
        f"&region={reg}&whitelist_version=1.3.0&whitelist_sp_version=1.0.0"
    )
    try:
        res = session.get(api_url, timeout=10, verify=False)
        if res.status_code == 200:
            data = res.json()
            rel = data.get("latest_release_version") or fallback_rel
            rem = data.get("remote_version") or fallback_ver
            srv = data.get("server_url") or fallback_server
            return rel, rem, srv
    except Exception:
        pass
    return fallback_rel, fallback_ver, fallback_server


def fetch_version_config(region: str = "BD", session: Optional[requests.Session] = None) -> Tuple[str, str, str, str, str]:
    reg = str(region or "BD").upper()
    if reg in _VERSION_CONFIG_CACHE:
        return _VERSION_CONFIG_CACHE[reg]
    s = session or requests.Session()
    rel, rem, srv = _get_version_config(s, region=reg)
    res = (rel, rem, srv, "https://ffmconnect.ppmainecoonghj.com", rem)
    _VERSION_CONFIG_CACHE[reg] = res
    return res


# ==================== NEW STRAVEX REGISTRATION & TOKEN (app.py) ====================
def register_guest(session: requests.Session, password: str, user_agent: str) -> str:
    payload = {"app_id": APP_ID, "client_type": 2, "password": password, "source": 2}
    sig = sign_payload(payload)
    body = json.dumps(payload, separators=(",", ":"))
    last_err = None
    for _r in range(3):
        headers = {
            "Host": "100067.connect.garena.com",
            "User-Agent": user_agent,
            "Accept": "application/json",
            "Content-Type": "application/json; charset=utf-8",
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip",
            "Cookie": random.choice(GEN_COOKIE_POOL),
            "Authorization": f"Signature {sig}",
        }
        try:
            resp = session.post(OAUTH_REGISTER, data=body, headers=headers, timeout=20, verify=False)
            if resp.status_code == 429:
                last_err = f"Register HTTP 429: {resp.text[:120]}"
                _rotate_tor_if_active()
                time.sleep(2.5 + _r * 1.5)
                continue
            if resp.status_code != 200:
                last_err = f"Register HTTP {resp.status_code}: {resp.text[:120]}"
                time.sleep(0.8)
                continue
            data = resp.json()
            if "data" in data and "uid" in data["data"] and data.get("code", 0) == 0:
                return str(data["data"]["uid"])
            last_err = f"Register failed: {data}"
        except Exception as e:
            last_err = f"Register exc: {e}"
        time.sleep(0.5)
    raise Exception(last_err or "Register failed")


def request_token(session: requests.Session, uid: str, password: str, user_agent: str) -> Tuple[str, str]:
    # Try v1 endpoint first
    payload = {
        "uid": uid,
        "password": password,
        "response_type": "token",
        "client_type": "2",
        "client_secret": CLIENT_SECRET,
        "client_id": "100067",
    }
    headers = {
        "Host": "100067.connect.garena.com",
        "User-Agent": user_agent,
        "Accept": "application/json",
        "Accept-Encoding": "gzip",
        "Connection": "Keep-Alive",
        "Cookie": random.choice(GEN_COOKIE_POOL),
    }
    try:
        resp = session.post(OAUTH_TOKEN, data=payload, headers=headers, timeout=20, verify=False)
        if resp.status_code == 200:
            data = resp.json()
            access_token, open_id = data.get("access_token"), data.get("open_id")
            if access_token and open_id:
                return access_token, open_id
    except Exception:
        pass

    # Fallback to v2 JSON signed endpoint (with device_id + DataDome cookie)
    hx = "0123456789abcdef"
    device_id = (
        "02-"
        + "".join(random.choice(hx) for _ in range(8)) + "-"
        + "".join(random.choice(hx) for _ in range(4)) + "-"
        + "".join(random.choice(hx) for _ in range(4)) + "-"
        + "".join(random.choice(hx) for _ in range(4)) + "-"
        + "".join(random.choice(hx) for _ in range(12))
    )
    v2_body = '{"client_id":100067,"client_secret":"%s","client_type":2,"device_id":"%s","password":"%s","response_type":"token","uid":%s}' % (
        CLIENT_SECRET, device_id, password, uid
    )
    v2_sig = hmac.new(CLIENT_SECRET.encode(), v2_body.encode(), hashlib.sha256).hexdigest()
    v2_headers = {
        "Host": "100067.connect.garena.com",
        "User-Agent": user_agent,
        "Authorization": f"Signature {v2_sig}",
        "Cookie": random.choice(GEN_COOKIE_POOL),
        "Accept": "application/json",
        "Content-Type": "application/json; charset=utf-8",
        "Connection": "Keep-Alive",
        "Accept-Encoding": "gzip",
    }
    resp2 = session.post(OAUTH_TOKEN_V2, data=v2_body, headers=v2_headers, timeout=20, verify=False)
    if resp2.status_code != 200:
        raise Exception(f"Token v2 HTTP {resp2.status_code}: {resp2.text[:120]}")
    data2 = resp2.json()
    d2 = data2.get("data") if isinstance(data2.get("data"), dict) else data2
    access_token, open_id = d2.get("access_token"), d2.get("open_id")
    if not access_token or not open_id:
        raise Exception(f"Token grant failed: {data2}")
    return access_token, open_id


def major_register(
    session: requests.Session,
    name: str,
    access_token: str,
    open_id: str,
    user_agent: str,
    server_url: str = SERVER_GLOBAL,
    release_tag: str = RELEASE_TAG,
    reg_version: str = REG_VERSION,
    reg_lang: str = REG_LANGUAGE,
) -> Dict[int, Any]:
    url = server_url.rstrip("/") + "/MajorRegister"
    fields = {
        1: name,
        2: access_token,
        3: open_id,
        5: 102000007,
        6: 4,
        7: 1,
        13: 1,
        14: xor_open_id(open_id),
        15: reg_lang,
        16: 2,
        20: reg_version,
        21: 1,
        22: bytes.fromhex(FIELD_22_HEX),
    }
    encrypted = encrypt_aes(assemble_proto(fields))
    headers = {
        "Host": url.split("/")[2],
        "User-Agent": user_agent,
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip",
        "X-GA-SV": ga_sv(),
        "Authorization": "Bearer",
        "X-GA": "v1 1",
        "ReleaseVersion": release_tag,
        "Content-Type": "application/x-www-form-urlencoded",
        "X-Unity-Version": "2018.4.12f1",
        "Content-Length": str(len(encrypted)),
    }
    resp = session.post(url, data=encrypted, headers=headers, timeout=20, verify=False)
    if resp.status_code != 200:
        headers["Authorization"] = f"Bearer {access_token}"
        resp = session.post(url, data=encrypted, headers=headers, timeout=20, verify=False)
    if resp.status_code != 200:
        raise Exception(f"MajorRegister HTTP {resp.status_code}: {resp.text[:120]}")
    return parse_proto(resp.content)


def newbie_choice(
    session: requests.Session,
    account_id: Any,
    choice: int = 3,
    user_agent: Optional[str] = None,
    server_url: str = SERVER_GLOBAL,
    release_tag: str = RELEASE_TAG,
):
    url = server_url.rstrip("/") + "/ChooseNewbieChoice"
    encrypted = encrypt_aes(assemble_proto({1: int(account_id), 2: 1, 3: int(choice)}))
    headers = {
        "Host": url.split("/")[2],
        "User-Agent": user_agent or "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip",
        "X-GA-SV": ga_sv(),
        "Authorization": "Bearer",
        "X-GA": "v1 1",
        "ReleaseVersion": release_tag,
        "Content-Type": "application/x-www-form-urlencoded",
        "X-Unity-Version": "2018.4.12f1",
        "Content-Length": str(len(encrypted)),
    }
    resp = session.post(url, headers=headers, data=encrypted, timeout=20, verify=False)
    if resp.status_code != 200:
        raise Exception(f"ChooseNewbieChoice HTTP {resp.status_code}")
    return resp


# ==================== JWT EXTRACTION (xJWT.py) ====================
def _pb_varint(n: int) -> bytes:
    if n < 0:
        n = (1 << 64) + n
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            b |= 0x80
        out.append(b)
        if not n:
            break
    return bytes(out)


def _pb_tag(f: int, w: int) -> bytes:
    return _pb_varint((f << 3) | w)


def _pb_field(f: int, v: Any) -> bytes:
    if isinstance(v, bool):
        v = int(v)
    if isinstance(v, int):
        return _pb_tag(f, 0) + _pb_varint(v)
    if isinstance(v, str):
        d = v.encode("utf-8")
        return _pb_tag(f, 2) + _pb_varint(len(d)) + d
    if isinstance(v, (bytes, bytearray)):
        d = bytes(v)
        return _pb_tag(f, 2) + _pb_varint(len(d)) + d
    return b""


def _get_oauth_token(session: requests.Session, uid: str, password: str) -> Optional[Tuple[str, str, int]]:
    url = OAUTH_TOKEN
    hdrs = {
        "Host": "100067.connect.garena.com",
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 12; SM-G998B Build/SP1A.210812.016)",
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "close",
    }
    data = {
        "uid": str(uid),
        "password": str(password),
        "response_type": "token",
        "client_type": "2",
        "client_secret": CLIENT_SECRET,
        "client_id": "100067",
    }
    for _ in range(3):
        try:
            r = session.post(url, headers=hdrs, data=data, timeout=15, verify=False)
            if r.status_code == 200:
                rd = r.json()
                if rd.get("open_id") and rd.get("access_token"):
                    return rd["open_id"], rd["access_token"], rd.get("platform", 4)
        except Exception:
            pass
    return None


def _build_majorlogin_payload(open_id: str, access_token: str, client_version: str = "1.134.21", region: str = "ME", device_id: Optional[str] = None, client_ip: Optional[str] = None) -> bytes:
    reg = (region or "ME").upper()
    dev_id = device_id or f"Google|{uuid.uuid4()}"
    cli_ip = client_ip or f"106.219.{random.randint(1, 254)}.{random.randint(1, 254)}"
    try:
        from Pb2 import MajoRLoGinrEq_pb2
        proto = MajoRLoGinrEq_pb2.MajorLogin()
        proto.event_time = str(datetime.now())[:-7]
        proto.game_name = "free fire"
        proto.platform_id = 1
        proto.client_version = str(client_version or "1.134.21")
        proto.client_version_code = "2019121269"
        proto.system_software = "Android OS 13 / API-33 (TP1A.220624.014/eng.compil.20241021.212130)"
        proto.system_hardware = "Handheld"
        proto.device_type = "Handheld"
        proto.screen_width = 1600
        proto.screen_height = 720
        proto.screen_dpi = "300"
        proto.processor_details = "ARM64 FP ASIMD AES | 2000 | 8"
        proto.memory = 3743
        proto.gpu_renderer = "Mali-G52 MC2"
        proto.gpu_version = "OpenGL ES 3.2 v1.r26p0-01eac0.455662e55e7c7fb95a4b1db7e7af49a8"
        proto.unique_device_id = dev_id
        proto.client_ip = cli_ip
        proto.language = Config.REGION_LANG.get(reg, "en")
        proto.open_id = str(open_id)
        proto.open_id_type = "4"
        proto.login_open_id_type = 1
        proto.access_token = str(access_token)
        proto.login_by = 3
        proto.platform_sdk_id = 1
        proto.origin_platform_type = "4"
        proto.primary_platform_type = "4"
        proto.reg_avatar = 1
        proto.channel_type = 3
        proto.telecom_operator = "airtel"
        proto.network_operator_a = "airtel"
        proto.network_type = "CarrierDataNetwork"
        proto.network_type_a = "4G"
        proto.cpu_type = 2
        proto.cpu_architecture = "64"
        proto.graphics_api = "OpenGLES2"
        proto.supported_astc_bitset = 4095
        proto.client_using_version = "7428b253defc164018c604a1ebbfebdf"
        proto.loading_time = 12556
        proto.release_channel = "android"
        proto.extra_info = "KqsHTxpGP5CwXDeHDi75pVSLPfiEigAhx+8r/es0KD31a2hBp9ZPNH1uhy+PLLpXhGjqWkGqVhZqw2BMbIBV/Hevo9X80/1swZ0nzuG9Gs6qO6HA"
        proto.android_engine_init_flag = 111207
        proto.if_push = 1
        proto.is_vpn = 0
        proto.memory_available.version = 55
        proto.memory_available.hidden_value = 81
        proto.external_storage_total = 47738
        proto.external_storage_available = 8234
        proto.internal_storage_total = 3504
        proto.internal_storage_available = 8527
        proto.game_disk_storage_total = 47938
        proto.game_disk_storage_available = 8234
        proto.external_sdcard_total_storage = 47738
        proto.external_sdcard_avail_storage = 8234
        proto.library_path = "/data/app/~~AckKiWUMLxHKcTatBB0dBA==/com.garena.game.ffi-PyAatSWUVmz6XVRiHvB2GA==/lib/arm64"
        proto.library_token = "dd9d4c174e0472d34b7fd34bd5924bc9|/data/app/~~AckKiWUMLxHKcTatBB0dBA==/com.garena.game.ffi-PyAatSWUVmz6XVRiHvB2GA==/base.apk"
        base_payload = proto.SerializeToString()
    except ImportError:
        base_payload = (
            _pb_field(1, str(datetime.now())[:-7])
            + _pb_field(2, "free fire")
            + _pb_field(3, 1)
            + _pb_field(4, str(client_version or "1.134.21"))
            + _pb_field(5, "2019121269")
            + _pb_field(6, "Android OS 13 / API-33 (TP1A.220624.014/eng.compil.20241021.212130)")
            + _pb_field(7, "Handheld")
            + _pb_field(8, "Handheld")
            + _pb_field(9, 1600)
            + _pb_field(10, 720)
            + _pb_field(11, "300")
            + _pb_field(12, "ARM64 FP ASIMD AES | 2000 | 8")
            + _pb_field(13, 3743)
            + _pb_field(14, "Mali-G52 MC2")
            + _pb_field(15, "OpenGL ES 3.2 v1.r26p0-01eac0.455662e55e7c7fb95a4b1db7e7af49a8")
            + _pb_field(16, dev_id)
            + _pb_field(17, cli_ip)
            + _pb_field(18, Config.REGION_LANG.get(reg, "en"))
            + _pb_field(19, str(open_id))
            + _pb_field(20, "4")
            + _pb_field(21, 1)
            + _pb_field(22, str(access_token))
            + _pb_field(23, 3)
            + _pb_field(24, 1)
        )

    extra = (
        _pb_field(25, "vivo V2152")
        + _pb_field(26, reg)
        + _pb_field(96, '{"cur_rate":null,"support_etc2":false}')
        + _pb_field(99, "4")
        + _pb_field(100, "4")
        + _pb_field(102, "")
        + _pb_field(104, 98784)
        + _pb_field(105, 1)
        + _pb_field(106, "https://dl-tata.freefireind.in/live/ABHotUpdates/|https://core-tata.freefireind.in/live/ABHotUpdates/|ac2c27398b1d5d95a4b6b6e04fa94066")
        + _pb_field(107, "1.1686d744a88f55b9")
    )
    return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(base_payload + extra, AES.block_size))


def _extract_jwt_from_bytes(raw_bytes: bytes) -> Optional[str]:
    try:
        from Pb2 import MajoRLoGinrEs_pb2
        res_proto = MajoRLoGinrEs_pb2.MajorLoginRes()
        res_proto.ParseFromString(raw_bytes)
        if res_proto.token and res_proto.token.startswith("eyJ"):
            return res_proto.token
        for offset in range(min(128, len(raw_bytes))):
            try:
                c = MajoRLoGinrEs_pb2.MajorLoginRes()
                c.ParseFromString(raw_bytes[offset:])
                if c.token and c.token.startswith("eyJ"):
                    return c.token
            except Exception:
                pass
    except ImportError:
        pass

    def _scan_proto(buf: bytes) -> Optional[str]:
        pos = 0
        while pos < len(buf):
            tag = 0
            shift = 0
            while pos < len(buf):
                b = buf[pos]
                tag |= (b & 0x7F) << shift
                pos += 1
                if not (b & 0x80):
                    break
                shift += 7
            wt = tag & 0x07
            if wt == 0:
                while pos < len(buf) and (buf[pos] & 0x80):
                    pos += 1
                pos += 1
            elif wt == 1:
                pos += 8
            elif wt == 5:
                pos += 4
            elif wt == 2:
                length = 0
                shift = 0
                while pos < len(buf):
                    b = buf[pos]
                    length |= (b & 0x7F) << shift
                    pos += 1
                    if not (b & 0x80):
                        break
                    shift += 7
                chunk = buf[pos:pos + length]
                pos += length
                try:
                    txt = chunk.decode("utf-8")
                    if txt.startswith("eyJ") and txt.count(".") == 2:
                        return txt
                except Exception:
                    nested = _scan_proto(chunk)
                    if nested:
                        return nested
            else:
                break
        return None

    return _scan_proto(raw_bytes)


def _parse_majorlogin_raw_fields(raw_bytes: bytes) -> Dict[int, Any]:
    best: Dict[int, Any] = {}
    for offset in [0, 64, 48, 32, 80, 16, 128, 8, 96, 60, 56, 40, 24, 20, 12, 4]:
        if offset >= len(raw_bytes):
            continue
        buf = raw_bytes[offset:]
        pos = 0
        parsed: Dict[int, Any] = {}
        while pos < len(buf):
            try:
                tag, pos = read_varint(buf, pos)
            except Exception:
                break
            fn, wt = tag >> 3, tag & 0x07
            if fn == 0:
                break
            try:
                if wt == 0:
                    val, pos = read_varint(buf, pos)
                    parsed[fn] = val
                elif wt == 2:
                    ln, pos = read_varint(buf, pos)
                    if ln < 0 or pos + ln > len(buf):
                        break
                    parsed[fn] = bytes(buf[pos:pos + ln])
                    pos += ln
                elif wt == 1:
                    pos += 8
                elif wt == 5:
                    pos += 4
                else:
                    break
            except Exception:
                break
        if 8 in parsed:
            best = parsed
            break
        if len(parsed) > len(best):
            best = parsed
    return best


def extract_jwt(
    uid: str,
    password: str,
    region: str = "ME",
    proxies: Optional[Dict[str, str]] = None,
    server_url: Optional[str] = None,
    release_version: Optional[str] = None,
    client_version: Optional[str] = None,
    open_id: Optional[str] = None,
    access_token: Optional[str] = None,
) -> Tuple[bool, Optional[str], Dict[str, Any]]:
    reg = (region or "ME").upper()
    info: Dict[str, Any] = {"target": reg}
    session = requests.Session()
    session.verify = False
    if proxies:
        session.proxies = proxies

    try:
        rel_ver, cli_ver, srv_url = _get_version_config(
            session,
            region=reg,
            fallback_server=server_url or SERVER_GLOBAL,
            fallback_rel=release_version or RELEASE_TAG,
            fallback_ver=client_version or "1.134.21",
        )
        if server_url:
            srv_url = server_url
        if release_version:
            rel_ver = release_version
        if client_version:
            cli_ver = client_version

        if not (open_id and access_token):
            tg = _get_oauth_token(session, uid, password)
            if not tg:
                info["error"] = "oauth_token_failed"
                return False, None, info
            open_id, access_token, _ = tg

        dev_id = f"Google|{uuid.uuid4()}"
        cli_ip = f"106.219.{random.randint(1, 254)}.{random.randint(1, 254)}"

        resp = None
        payload = b""
        attempts = [
            (srv_url, rel_ver, cli_ver, False),
            (SERVER_GLOBAL, RELEASE_TAG, REG_VERSION, False),
            (SERVER_GLOBAL, RELEASE_TAG, "1.134.21", True),
        ]
        for try_srv, try_rel, try_ver, use_host in attempts:
            payload = _build_majorlogin_payload(open_id, access_token, client_version=try_ver, region=reg, device_id=dev_id, client_ip=cli_ip)
            url = f"{try_srv.rstrip('/')}/MajorLogin"
            hdrs = DEFAULT_HEADERS.copy()
            hdrs["ReleaseVersion"] = str(try_rel)
            if use_host:
                hdrs["Host"] = url.split("/")[2]
            resp = session.post(url, headers=hdrs, data=payload, timeout=25, verify=False)
            if resp.status_code == 200 and len(resp.content) >= 40:
                srv_url = try_srv
                break
        if resp.status_code != 200 or len(resp.content) < 40:
            # Fallback to external login-data gateway
            try:
                gw_resp = session.get(
                    f"https://get-login-data-zx-omega.vercel.app/getlogindata?uid={uid}&pass={password}",
                    timeout=20,
                    verify=False,
                )
                if gw_resp.status_code == 200:
                    gw_json = gw_resp.json()
                    gw_jwt = gw_json.get("jwt") or gw_json.get("token") or gw_json.get("jwt_token")
                    if gw_jwt:
                        info["jwt"] = gw_jwt
                        info["server_url"] = gw_json.get("server_url") or srv_url
                        info["open_id"] = gw_json.get("open_id") or open_id
                        info["access_token"] = gw_json.get("access_token") or access_token
                        info["login_payload"] = payload
                        info["raw_fields"] = {}
                        info["device_id"] = dev_id
                        info["client_ip"] = cli_ip
                        return True, gw_jwt, info
            except Exception:
                pass
            info["error"] = f"MajorLogin HTTP {resp.status_code}"
            return False, None, info

        jwt_token = _extract_jwt_from_bytes(resp.content)
        if not jwt_token:
            info["error"] = "jwt_not_found_in_majorlogin"
            return False, None, info

        rf = _parse_majorlogin_raw_fields(resp.content)
        info["jwt"] = jwt_token
        info["server_url"] = srv_url
        info["open_id"] = open_id
        info["access_token"] = access_token
        info["login_payload"] = payload
        info["raw_fields"] = rf
        info["device_id"] = dev_id
        info["client_ip"] = cli_ip
        return True, jwt_token, info

    except Exception as exc:
        info["error"] = str(exc)
        return False, None, info
    finally:
        try:
            session.close()
        except Exception:
            pass


# ==================== BIO & ACCOUNT SETUP (xBIO.py) ====================
def _encode_varint(val: int) -> bytes:
    out = bytearray()
    while True:
        byte = val & 0x7F
        val >>= 7
        if val:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            return bytes(out)


def _encode_field(field_num: int, field_type: str, value: Any) -> bytes:
    tag = field_num << 3
    if field_type == "varint":
        tag |= 0
        return _encode_varint(tag) + _encode_varint(value)
    if field_type == "string":
        tag |= 2
        raw = value.encode("utf-8") if isinstance(value, str) else bytes(value)
        return _encode_varint(tag) + _encode_varint(len(raw)) + raw
    if field_type == "bytes":
        tag |= 2
        raw = bytes(value)
        return _encode_varint(tag) + _encode_varint(len(raw)) + raw
    raise ValueError(f"Unsupported field type: {field_type}")


def build_social_basic_info(bio_text: str) -> bytes:
    spec = [
        (2, "varint", 1),
        (5, "string", ""),
        (6, "string", ""),
        (8, "string", bio_text),
        (9, "varint", 1),
        (11, "string", ""),
        (12, "string", ""),
        (16, "string", ""),
    ]
    buf = b""
    for field_num, field_type, val in spec:
        buf += _encode_field(field_num, field_type, val)
    return buf


def _send_single_request(path: str, payload_hex: str, jwt_token: str, host: str = CLIENT_HOST) -> Tuple[bool, int]:
    body = bytes.fromhex(payload_hex)
    headers = list(CLIENT_HEADERS)
    headers.append(("Authorization", f"Bearer {jwt_token}"))

    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    conn = http.client.HTTPSConnection(host, 443, timeout=20, context=ctx)
    try:
        conn.putrequest("POST", path, skip_host=True, skip_accept_encoding=True)
        for k, v in headers:
            conn.putheader(k, v)
        conn.putheader("Host", host)
        conn.putheader("Content-Length", str(len(body)))
        conn.endheaders(body)

        resp = conn.getresponse()
        resp.read()
        return resp.status == 200, resp.status
    except Exception:
        return False, 0
    finally:
        try:
            conn.close()
        except Exception:
            pass


def apply_account_setup_and_bio(jwt_token: str, bio_text: Optional[str] = None, host: Optional[str] = None, region: str = "BD") -> Dict[str, Any]:
    if not jwt_token:
        return {"success": False, "details": {}, "error": "missing_jwt"}

    bio = bio_text if (bio_text is not None and bio_text.strip() != "") else DEFAULT_BIO
    if host:
        target_host = host
    elif str(region or "").upper() == "IND":
        target_host = "clientbp.freefireind.in"
    else:
        target_host = "clientbp.ppmainecoonghj.com"

    results = {}
    for req in REQUEST_HEXES:
        path = req["path"]
        if path == "/UpdateSocialBasicInfo":
            plain = build_social_basic_info(bio)
            hex_data = aes_encrypt_hex(plain)
        else:
            hex_data = req["hex"]

        ok, status_code = _send_single_request(path, hex_data, jwt_token, host=target_host)
        results[path] = {"ok": ok, "status": status_code}

    bio_ok = results.get("/UpdateSocialBasicInfo", {}).get("ok", False)
    return {
        "success": bio_ok,
        "bio_used": bio,
        "details": results,
    }


# ==================== ACCOUNT SAVING & ORCHESTRATION ====================
def _save_account_record(record: Dict[str, Any], output_filename: Optional[str] = None) -> None:
    target = output_filename or Config.ACCOUNTS_FILE
    with _ACC_FILE_LOCK:
        data = []
        if os.path.exists(target):
            try:
                with open(target, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    if isinstance(loaded, list):
                        data = loaded
            except Exception:
                data = []
        uid_str = str(record.get("uid"))
        data = [x for x in data if str(x.get("uid")) != uid_str]
        data.append(record)
        try:
            tmp = target + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            os.replace(tmp, target)
        except Exception:
            pass


def _get_login_data_sync(session: requests.Session, payload: bytes, jwt_token: str, server_url: str, release_version: str) -> Dict[int, Any]:
    base_url = (server_url or CLIENT_GLOBAL).rstrip("/")
    host = base_url.replace("https://", "").replace("http://", "").split("/")[0] or "clientbp.ppmainecoonghj.com"
    hdrs = {
        "Host": host,
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip",
        "Authorization": f"Bearer {jwt_token}",
        "Content-Type": "application/x-www-form-urlencoded",
        "ReleaseVersion": str(release_version or RELEASE_TAG),
        "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "X-GA": "v1 1",
        "X-GA-SV": ga_sv(),
        "X-Unity-Version": "2018.4.12f1",
    }
    try:
        r = session.post(f"{base_url}/GetLoginData", headers=hdrs, data=payload, timeout=12, verify=False)
        if r.status_code != 200:
            return {}
        content = r.content
        for off in [0, 64, 48, 32, 80, 16, 128, 8, 96]:
            if off >= len(content):
                continue
            parsed = parse_proto(content[off:])
            if parsed and len(parsed) >= 3:
                return parsed
    except Exception:
        pass
    return {}


class AccountGenerator:
    @classmethod
    def create_one(
        cls,
        region: str = "BD",
        prefix: str = DEFAULT_NAME_PREFIX,
        session: Optional[requests.Session] = None,
        custom_password: Optional[str] = None,
        output_filename: Optional[str] = None,
        active_mode: bool = True,
        bio_text: str = DEFAULT_BIO,
        callback=None,
    ) -> Optional[Dict[str, Any]]:
        s = session or requests.Session()
        s.verify = False
        tor_px = _get_tor_proxies()
        if tor_px and not s.proxies:
            s.proxies = tor_px
        reg = str(region or "BD").upper()
        if reg == "IN":
            reg = "IND"
        lang = Config.REGION_LANG.get(reg, "en")

        rel_ver, cli_ver, srv_url, _, _ = fetch_version_config(reg, s)

        for _attempt in range(3):
            try:
                msdk_ua = random.choice(MSDK_AGENTS)
                unity_ua = random.choice(UNITY_AGENTS)
                password = custom_password or make_password()

                uid = register_guest(s, password, msdk_ua)
                access_token, open_id = request_token(s, uid, password, msdk_ua)

                account_id = None
                nick = generate_random_name(prefix)
                last_reg_err = None
                for _ in range(10):
                    cand = generate_random_name(prefix)
                    try:
                        reg_resp = major_register(
                            s, cand, access_token, open_id, unity_ua,
                            server_url=srv_url, release_tag=rel_ver,
                            reg_version=cli_ver, reg_lang=lang,
                        )
                        acc_val = reg_resp.get(3) or reg_resp.get(1) or reg_resp.get(2)
                        if isinstance(acc_val, (bytes, bytearray)):
                            acc_val = acc_val.decode("utf-8", errors="ignore").strip()
                        if acc_val:
                            account_id = str(acc_val)
                            nick = cand
                            break
                    except Exception as _re:
                        last_reg_err = str(_re)
                        time.sleep(0.3)

                if not account_id:
                    if callback:
                        callback(f"[WARN] MajorRegister failed ({last_reg_err or 'no account_id'})")
                    continue

                try:
                    newbie_choice(s, account_id, choice=3, user_agent=unity_ua, server_url=srv_url, release_tag=rel_ver)
                except Exception:
                    pass

                ok_jwt, jwt_token, jwt_info = extract_jwt(
                    uid, password, region=reg, proxies=tor_px,
                    server_url=SERVER_GLOBAL, release_version=RELEASE_TAG, client_version=REG_VERSION,
                    open_id=open_id, access_token=access_token,
                )
                if not ok_jwt or not jwt_token:
                    if callback:
                        callback(f"[INFO] Created UID {uid} ({nick}); JWT will be hydrated on login ({jwt_info.get('error', 'majorlogin')})")
                    jwt_token = ""
                    jwt_info = jwt_info or {}

                if jwt_info.get("device_id") and jwt_info.get("client_ip"):
                    _save_device_entry(uid, jwt_info["device_id"], jwt_info["client_ip"])
                    _save_device_entry(open_id, jwt_info["device_id"], jwt_info["client_ip"])

                rf = jwt_info.get("raw_fields") or {}

                def _rf_str(k: int, default: str = "") -> str:
                    v = rf.get(k)
                    if isinstance(v, (bytes, bytearray)):
                        return v.decode("utf-8", errors="ignore")
                    return str(v) if v is not None else default

                server_url_raw = _rf_str(10) or ("https://clientbp.freefireind.in" if reg == "IND" else "https://clientbp.ppmainecoonghj.com")
                if reg == "IND" and ("client.ind.freefiremobile.com" in server_url_raw or "ppmainecoonghj.com" in server_url_raw):
                    server_url_raw = "https://clientbp.freefireind.in"

                if not account_id:
                    try:
                        pb_part = jwt_token.split(".")[1]
                        dj = json.loads(base64.urlsafe_b64decode(pb_part + "=" * (-len(pb_part) % 4)))
                        account_id = str(dj.get("account_id") or dj.get("external_id") or dj.get("uid") or uid)
                    except Exception:
                        account_id = str(uid)

                ak_raw = rf.get(22)
                iv_raw = rf.get(23)
                ak_hex = ak_raw.hex() if isinstance(ak_raw, (bytes, bytearray)) and len(ak_raw) == 16 else AES_KEY.hex()
                iv_hex = iv_raw.hex() if isinstance(iv_raw, (bytes, bytearray)) and len(iv_raw) == 16 else AES_IV.hex()
                st_val = int(rf[21]) if isinstance(rf.get(21), int) else int(time.time())

                host_only = server_url_raw.replace("https://", "").replace("http://", "").split("/")[0]
                if jwt_token:
                    try:
                        apply_account_setup_and_bio(jwt_token, bio_text=bio_text or DEFAULT_BIO, host=host_only, region=reg)
                    except Exception:
                        pass

                level = 2
                exp = 48
                func_addrs = "" if reg == "IND" else "202.81.106.94:39699"
                info_addrs = "" if reg == "IND" else "202.81.106.13:39801"

                if active_mode and jwt_info.get("login_payload"):
                    ld = _get_login_data_sync(s, jwt_info["login_payload"], jwt_token, server_url_raw, rel_ver)
                    if ld:
                        if isinstance(ld.get(6), int):
                            level = ld[6]
                        if isinstance(ld.get(7), int):
                            exp = ld[7]
                        if isinstance(ld.get(4), str) and ld[4]:
                            nick = ld[4]
                        if isinstance(ld.get(14), str) and ld[14]:
                            func_addrs = ld[14]
                        if isinstance(ld.get(32), str) and ld[32]:
                            info_addrs = ld[32]

                record = {
                    "uid": str(uid),
                    "password": password,
                    "account_id": str(account_id),
                    "name": nick,
                    "bio": bio_text or DEFAULT_BIO,
                    "region": reg,
                    "date_created": now_str(),
                    "jwt_token": jwt_token,
                    "server_url": server_url_raw,
                    "functional_addrs": func_addrs,
                    "informational_addrs": info_addrs,
                    "access_token": access_token,
                    "server_time": st_val,
                    "aes_ak": ak_hex,
                    "iv_i": iv_hex,
                    "activation": bool(active_mode),
                    "activated": bool(active_mode),
                    "status": "ACTIVE" if active_mode else "NON-ACTIVE",
                    "password_source": "custom" if custom_password else "generated",
                    "level": level,
                    "exp": exp,
                }
                _save_account_record(record, output_filename)
                return record
            except Exception as _ce:
                if callback:
                    callback(f"[WARN] Create attempt {_attempt + 1}/3 error: {_ce}")
                time.sleep(0.4)
        return None

    @classmethod
    def generate_batch(
        cls,
        count: int = 4,
        region: str = "BD",
        prefix: str = DEFAULT_NAME_PREFIX,
        active_mode: bool = True,
        bio_text: str = DEFAULT_BIO,
        callback=None,
    ) -> List[Dict[str, Any]]:
        results: List[Dict[str, Any]] = []
        cb_lock = threading.Lock()

        def _emit(msg: str) -> None:
            if callback:
                with cb_lock:
                    callback(msg)

        _emit(f"Starting Stravex Guest Generation ({count} accounts, Region: {region}, Name: {DEFAULT_NAME_PREFIX}xxxxx)...")
        try:
            fetch_version_config(str(region or "BD").upper())
        except Exception:
            pass

        def _worker(idx: int, stagger: float = 0.0) -> Optional[Dict[str, Any]]:
            if stagger > 0:
                time.sleep(stagger)
            _emit(f"[Account {idx}/{count}] Registering guest ({DEFAULT_NAME_PREFIX}...)...")
            acc = cls.create_one(region=region, prefix=prefix, active_mode=active_mode, bio_text=bio_text, callback=_emit)
            if acc:
                _emit(f"[OK] [Account {idx}/{count}] Created: {acc.get('name')} | UID: {acc.get('uid')}")
                return acc
            _emit(f"[WARN] [Account {idx}/{count}] Retrying...")
            time.sleep(1.0)
            retry_acc = cls.create_one(region=region, prefix=prefix, active_mode=active_mode, bio_text=bio_text, callback=_emit)
            if retry_acc:
                _emit(f"[OK] [Account {idx}/{count}] Created: {retry_acc.get('name')} | UID: {retry_acc.get('uid')}")
                return retry_acc
            return None

        max_workers = min(max(1, count), 4)
        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            futures = [pool.submit(_worker, idx, (idx - 1) * 1.1) for idx in range(1, count + 1)]
            for fut in as_completed(futures):
                try:
                    acc = fut.result()
                    if acc:
                        results.append(acc)
                except Exception:
                    pass

        for extra_round in range(1, 3):
            if len(results) >= count:
                break
            missing = count - len(results)
            _emit(f"[WARN] {len(results)}/{count} created; top-up round {extra_round} for {missing}...")
            time.sleep(1.5 * extra_round)
            for _ in range(missing):
                if len(results) >= count:
                    break
                slot_idx = len(results) + 1
                acc = cls.create_one(region=region, prefix=prefix, active_mode=active_mode, bio_text=bio_text, callback=_emit)
                if acc:
                    results.append(acc)
                    _emit(f"[OK] [Account {slot_idx}/{count}] Created: {acc.get('name')} | UID: {acc.get('uid')}")
                else:
                    time.sleep(1.0)

        _emit(f"Generated {len(results)}/{count} accounts successfully.")
        return results


def build_login_and_data_payloads(
    access_token: str,
    open_id: str,
    platform: Any = 4,
    version: str = "1.132.21",
    lang_code: str = "en",
    region: str = "BD",
    client_ip: Optional[str] = None,
    device_id: Optional[str] = None,
) -> Tuple[bytes, bytes]:
    payload = _build_majorlogin_payload(
        open_id=str(open_id),
        access_token=str(access_token),
        client_version=str(version or "1.132.21"),
        region=str(region or "BD").upper(),
        device_id=device_id,
        client_ip=client_ip,
    )
    return payload, payload