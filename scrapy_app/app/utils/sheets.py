import os, gspread
from oauth2client.service_account import ServiceAccountCredentials

def open_doc(doc_name):
    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]
    creds_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS", "secrets/sa.json")
    creds = ServiceAccountCredentials.from_json_keyfile_name(creds_path, scopes)
    gc = gspread.authorize(creds)
    return gc.open(doc_name)

def open_sheet(doc_name, worksheet):
    sh = open_doc(doc_name)
    try:
        return sh.worksheet(worksheet)
    except Exception:
        ws = sh.add_worksheet(title=worksheet, rows=1000, cols=26)
        return ws

def ensure_headers(ws, headers):
    cur = ws.row_values(1)
    if cur != headers:
        ws.clear()
        ws.append_row(headers)

def upsert_rows(ws, key_col, rows):
    # rows: list[dict]
    header = ws.row_values(1)
    if not header:
        header = list({k for r in rows for k in r.keys()})
        ws.append_row(header)
    header_idx = {h:i for i,h in enumerate(header)}
    key_i = header_idx[key_col]
    all_vals = ws.get_all_values()
    existing = {}
    for idx, r in enumerate(all_vals[1:], start=2):
        if len(r) > key_i and r[key_i]:
            existing[r[key_i]] = idx
    to_update = []
    to_append = []
    for row in rows:
        values = [row.get(h,"") for h in header]
        key = row.get(key_col, "")
        if key in existing:
            to_update.append((existing[key], values))
        else:
            to_append.append(values)
    for idx, values in to_update:
        # compute range A..Z (good enough for our header size)
        end_col = chr(64+len(values)) if len(values) <= 26 else "Z"
        rng = f"A{idx}:{end_col}{idx}"
        ws.update(rng, [values])
    if to_append:
        ws.append_rows(to_append)
