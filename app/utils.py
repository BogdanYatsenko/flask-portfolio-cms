import os, re, secrets
from werkzeug.utils import secure_filename

ALLOWED = {'png','jpg','jpeg','webp'}

def save_upload(file_storage, upload_dir) -> str | None:
    if not file_storage or file_storage.filename == '':
        return None
    filename = secure_filename(file_storage.filename)
    ext = filename.rsplit('.',1)[-1].lower() if '.' in filename else ''
    if ext not in ALLOWED:
        return None
    name = f"{secrets.token_hex(8)}.{ext}"
    path = os.path.join(upload_dir, name)
    file_storage.save(path)
    return f"/static/uploads/{name}"

def slugify(s: str) -> str:
    s = s.strip().lower()
    s = re.sub(r"[^a-z0-9\-\s]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s
