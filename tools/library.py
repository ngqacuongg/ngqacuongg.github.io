#!/usr/bin/env python3
"""Thư viện riêng của portfolio: mã hoá tài liệu dạy/tự học trước khi lên GitHub Pages.

Repo công khai nên file gốc không nằm trong repo. Chúng ở thư mục riêng (PRIVATE_DIR):
  links.json  : { "@khoá": {"u": "https://..."} | {"f": "files/x.pdf"} | {"f": "...mp4", "p": "...jpg"} | {"list": [...]} }
  files/      : slides, cheat sheet, video, trang visual...
index.html chỉ ghi "@khoá". Lệnh build mã hoá links.json thành library/m.bin và từng file thành
library/<id>.bin. Trang giải mã trong trình duyệt khi chủ nhập đúng mật khẩu.

Mật mã: PBKDF2-SHA256 (600k vòng) -> 64 byte = khoá AES-256-CTR + khoá HMAC-SHA256.
File .bin = iv(16) | bản mã | HMAC(iv|bản mã)(32). iv lấy từ HMAC của nội dung (8 byte) + 8 byte 0,
nên build lại cùng nội dung ra cùng byte (git không phình), và bộ đếm CTR không tràn 64 bit thấp
(khớp WebCrypto AES-CTR length 64). Chỉ dùng thư viện chuẩn và lệnh openssl có sẵn trên macOS.

  python3 tools/library.py init     # đặt mật khẩu (bạn tự gõ), lưu khoá ở ~/.config
  python3 tools/library.py build    # mã hoá lại; chạy sau mỗi lần thêm tài liệu
"""
import base64, getpass, hashlib, hmac, json, os, re, secrets, subprocess, sys, unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "library"
PRIVATE_DIR = Path(os.environ.get("LIB_PRIVATE", Path.home() / "Downloads" / "Cá nhân - Portfolio - Thư viện riêng"))
KEYFILE = Path(os.environ.get("LIB_KEYFILE", Path.home() / ".config" / "ngqacuongg-library" / "key.json"))
ITER = 600_000
MIME = {".pdf": "application/pdf", ".mp4": "video/mp4", ".jpg": "image/jpeg", ".png": "image/png", ".html": "text/html"}


def derive(passphrase, salt, iters):
    return hashlib.pbkdf2_hmac("sha256", unicodedata.normalize("NFC", passphrase).encode(), salt, iters, 64)


def seal(data, key):
    enc, mac = key[:32], key[32:]
    iv = hmac.new(mac, data, "sha256").digest()[:8] + bytes(8)
    ct = subprocess.run(["openssl", "enc", "-aes-256-ctr", "-nosalt", "-K", enc.hex(), "-iv", iv.hex()],
                        input=data, capture_output=True, check=True).stdout
    assert len(ct) == len(data)
    return iv + ct + hmac.new(mac, iv + ct, "sha256").digest()


def init():
    if KEYFILE.exists() and "--force" not in sys.argv:
        sys.exit(f"Đã có khoá ở {KEYFILE}. Muốn đổi mật khẩu thì chạy lại với --force (rồi build lại).")
    p1 = getpass.getpass("Mật khẩu thư viện: ")
    if len(p1) < 12:
        sys.exit("Mật khẩu cần ít nhất 12 ký tự (file mã hoá ai cũng tải được, nên mật khẩu phải khó đoán).")
    if getpass.getpass("Nhập lại: ") != p1:
        sys.exit("Hai lần nhập không khớp.")
    salt = secrets.token_bytes(16)
    key = derive(p1, salt, ITER)
    KEYFILE.parent.mkdir(parents=True, exist_ok=True)
    KEYFILE.write_text(json.dumps({"salt": base64.b64encode(salt).decode(), "iter": ITER, "key": base64.b64encode(key).decode()}))
    KEYFILE.chmod(0o600)
    OUT.mkdir(exist_ok=True)
    (OUT / "salt.json").write_text(json.dumps({"salt": base64.b64encode(salt).decode(), "iter": ITER}) + "\n")
    print(f"Đã lưu khoá ở {KEYFILE}. Giờ chạy: python3 tools/library.py build")


def build():
    if not KEYFILE.exists():
        sys.exit("Chưa có khoá. Chạy trước: python3 tools/library.py init")
    k = json.loads(KEYFILE.read_text())
    key = base64.b64decode(k["key"])
    links = json.loads((PRIVATE_DIR / "links.json").read_text())
    html = (REPO / "index.html").read_text()

    # Chặn rò rỉ: trang công khai không được chứa link artifact hay file tài liệu gốc
    leaks = re.findall(r'https://claude\.ai/artifact/\w+|"(?:media|lessons)/[^"]+"', html)
    if leaks:
        sys.exit("index.html còn link riêng, hãy đổi sang @khoá trong links.json:\n  " + "\n  ".join(sorted(set(leaks))))
    used = set(re.findall(r'"(@[\w-]+)"', html))
    missing = used - set(links)
    if missing:
        sys.exit("index.html dùng khoá chưa có trong links.json: " + ", ".join(sorted(missing)))

    OUT.mkdir(exist_ok=True)
    blobs, manifest = {}, {}

    def put(rel):
        src = PRIVATE_DIR / rel
        if rel not in blobs:
            bid = hmac.new(key[32:], rel.encode(), "sha256").hexdigest()[:16]
            data = src.read_bytes()
            (OUT / f"{bid}.bin").write_bytes(seal(data, key))
            blobs[rel] = bid
        return blobs[rel]

    for name, e in links.items():
        m = {k2: v for k2, v in e.items() if k2 not in ("f", "p")}
        if "f" in e:
            m["f"], m["t"] = put(e["f"]), MIME.get(Path(e["f"]).suffix, "application/octet-stream")
        if "p" in e:
            m["p"] = put(e["p"])
        manifest[name] = m
    (OUT / "m.bin").write_bytes(seal(json.dumps(manifest, ensure_ascii=False, sort_keys=True).encode(), key))
    (OUT / "salt.json").write_text(json.dumps({"salt": k["salt"], "iter": k["iter"]}) + "\n")

    keep = {f"{b}.bin" for b in blobs.values()} | {"m.bin", "salt.json"}
    stale = [f for f in OUT.iterdir() if f.name not in keep]
    for f in stale:
        f.unlink()
    unused = set(links) - used
    print(f"{len(manifest)} mục, {len(blobs)} file mã hoá, xoá {len(stale)} file cũ."
          + (f" Khoá chưa dùng trong index.html: {', '.join(sorted(unused))}" if unused else ""))


if __name__ == "__main__":
    {"init": init, "build": build}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: sys.exit(__doc__))()
