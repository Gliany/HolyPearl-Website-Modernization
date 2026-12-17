"""HolyPearl T07 / T10. Run once per protected T03 tar.gz, offline, Python 3.9+.
    py -3 -I -B vault_check.py
Use a private console with no transcript. Type the local path and receipt SHA-256
at the hidden prompts. Add --sample for a single private order view by ordinal.
Use --plugins alone for private repeated paths and hashes, skipping SQL parsing.
No extraction to disk, SQL execution, WordPress, network, or saved output.
Requires the 102 SQL exports counted at T06. Checks UTF-8 table.sql dumps with
CREATE and literal INSERT rows. Supports sequential table-1.sql etc. for
additional inserts. Unsupported statements need private review. Comparison is
per archive. No claim of cross-archive equality or complete historical coverage.
Exit 0 means the requested scan ran successfully. Plugin conflicts still require
separate review. This cannot prove retention, ACLs, historical completeness or
that a plugin file was active. Never share paths, hashes, samples or raw output.
"""
import getpass
import hashlib
import json
import re
import sys
import tarfile
from collections import defaultdict

FIELDS = {
    "posts": "id post_type post_parent post_status post_date",
    "postmeta": "meta_id post_id meta_key meta_value",
    "woocommerce_order_items": "order_item_id order_id order_item_type order_item_name",
    "woocommerce_order_itemmeta": "meta_id order_item_id meta_key meta_value",
    "comments": "comment_id comment_post_id comment_type",
    "commentmeta": "meta_id comment_id meta_key meta_value",
    "wc_customer_lookup": "customer_id user_id",
    "wc_orders": "id",  # optional, must be empty for this legacy-only check
    "wc_orders_meta": "id",
}
TOKEN = re.compile(rb"""\s+|--[ \t][^\n]*|\#[^\n]*|/\*.*?\*/|\x60\w+\x60|
    '[^'\\]*(?:(?:''|\\.)[^'\\]*)*'|[+-]?\d+(?:\.\d+)?|\w+|[^'\x60]""", re.S | re.X)
SAFE_SET = re.compile(rb"(?:\d+\s*)?set\s+(?:names\s+utf8(?:mb[34])?|"
                      rb"@?(?:old_|saved_)?(?:character_set_(?:client|results|connection)|"
                      rb"collation_connection|cs_client)\s*=\s*[@\w]+)", re.I)
ESC = {b"0": b"\0", b"b": b"\b", b"n": b"\n", b"r": b"\r", b"t": b"\t", b"Z": b"\x1a"}


class Stop(Exception):
    pass


def need(ok, reason="unsupported SQL or incomplete rows"):
    if not ok:
        raise Stop(reason)


def statements(data):
    pos, row = 0, []
    for match in TOKEN.finditer(data):
        need(match.start() == pos)
        pos, token = match.end(), match[0]
        if token.startswith((b"/*!", b"/*M!")):
            need(not row and SAFE_SET.fullmatch(token[3:-2].strip()))
        elif token.isspace() or token.startswith((b"#", b"--", b"/*")):
            continue
        elif token == b";":
            if row:
                yield row
            row = []
        else:
            if token.startswith(b"\x60"):
                need(re.fullmatch(rb"\x60[a-zA-Z_]\w*\x60", token)
                     and token.lower() != b"\x60null\x60")
                token = token[1:-1]
            row.append(token if token.startswith(b"'") else token.lower())
    need(pos == len(data) and not row)


def literal(token):
    if token.startswith(b"'"):
        value = re.sub(rb"''|\\(.)", lambda m: b"'" if not m[1] else ESC.get(m[1], m[1]),
                       token[1:-1], flags=re.S)
        return value.decode("utf-8")
    if token == b"null":
        return None
    need(re.fullmatch(rb"[+-]?\d+(?:\.\d+)?", token))
    return token.decode("ascii")


def parse(parts, table, fields):
    cols, rows, seen = [], [], set()
    for index, data in enumerate(parts):
        for s in statements(data):
            if s[:2] == [b"create", b"table"]:
                need(not index and not cols and s[2:4] == [table, b"("])
                depth = 1
                for i, t in enumerate(s[4:], 4):
                    if depth == 1 and s[i-1] in (b"(", b",") and t not in (
                            b"primary", b"unique", b"key", b"constraint", b"fulltext", b"index"):
                        cols.append(t)
                    depth += (t == b"(") - (t == b")")
                    if depth == 0:
                        break
                need(not set(s[i+1:]) & {b"as", b"select", b"like"})
                need(not depth and len(set(cols)) == len(cols) and set(fields) <= set(cols))
            elif s == [b"drop", b"table", b"if", b"exists", table]:
                need(not cols and not index)
            elif s[0] == b"set":
                need(SAFE_SET.fullmatch(b" ".join(s)))
            elif s == [b"lock", b"tables", table, b"write"] or s == [b"unlock", b"tables"]:
                continue
            else:
                need(cols and s[:3] == [b"insert", b"into", table])
                p, names = 3, cols
                if s[p] == b"(":
                    end = s.index(b")", p)
                    names = s[p+1:end:2]
                    need(len(names) == len(cols) and set(names) == set(cols)
                         and s[p+2:end:2] == [b","] * (len(cols)-1))
                    p = end + 1
                need(s[p:p+2] == [b"values", b"("])
                positions = [names.index(k) for k in fields]
                while p < len(s):
                    need(s[p+1] == b"(")
                    q = p + 2 * len(names) + 1
                    need(s[q] == b")" and s[p+3:q:2] == [b","] * (len(names)-1))
                    values = [literal(t) for t in s[p+2:q:2]]
                    row = tuple(values[i] for i in positions)
                    need(re.fullmatch("[1-9][0-9]*", row[0]) and row[0] not in seen,
                         "invalid or repeated primary key")
                    seen.add(row[0])
                    rows.append(row)
                    p = q + 1
                    need(p == len(s) or s[p] == b",")
        need(cols)
    return rows


def digest(stream):
    h = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(block)
    return h.hexdigest()


def scan(stream, plugins_only=False):
    sql, plugins, count, total = {}, defaultdict(list), 0, 0
    suffix = r"(?:" + "|".join(FIELDS) + r")(?:[._-]\d+)?\.sql"
    with tarfile.open(fileobj=stream, mode="r|gz") as archive:
        for member in archive:
            path = member.name.removeprefix("./")
            if member.isdir():
                continue
            if re.search(r"(^|/)plugins/", path):
                need(member.isfile(), "nonregular plugin member")
                plugins[path].append(digest(archive.extractfile(member)))
            elif re.search(r"\.sql(?:\.|$)", path, re.I):
                need(member.isfile() and path.endswith(".sql"), "unsupported SQL container")
                count += 1
                if not plugins_only and (re.search(suffix + "$", path) or re.search(
                        r"(?:^|_)(?:" + "|".join(FIELDS) + r")[-._].*\.sql$", path)):
                    total += member.size
                    need(path not in sql and total < 512 * 1024 ** 2, "duplicate or oversized SQL")
                    sql[path] = archive.extractfile(member).read()
    dup = [v for v in plugins.values() if len(v) > 1]
    print("SQL exports", count, "| repeated plugin paths", len(dup),
          "| conflicting paths", sum(len(set(v)) > 1 for v in dup))
    need(plugins, "no plugin payloads")
    if plugins_only:
        for path, hashes in plugins.items():
            if len(hashes) > 1:
                print(json.dumps(dict(path=path, sha256=hashes), ensure_ascii=True))
        return
    need(count == 102, "T06 archive layout mismatch")
    prefixes = [p[:-9] for p in sql if p.endswith("posts.sql") and p[:-9]+"postmeta.sql" in sql]
    need(len(prefixes) == 1, "ambiguous SQL prefix")
    root, db = prefixes[0], {}
    for name, fields in FIELDS.items():
        base = root + name
        if name.startswith("wc_orders") and base+".sql" not in sql:
            continue
        need(base+".sql" in sql, "missing required export")
        parts = {0: sql.pop(base+".sql")}
        for path in list(sql):
            m = re.fullmatch(re.escape(base) + r"[._-](\d+)\.sql", path)
            if m:
                n = int(m[1])
                need(n not in parts, "ambiguous incremental")
                parts[n] = sql.pop(path)
        need(sorted(parts) == list(range(len(parts))), "incremental gap")
        db[name] = parse([parts[i] for i in sorted(parts)], base.split("/")[-1].encode().lower(),
                         fields.encode().split())
    need(not any(p.startswith(root + name + sep) for p in sql
                 for name in FIELDS for sep in "-._"), "ambiguous SQL parts")
    need(not (db.get("wc_orders") or db.get("wc_orders_meta")), "additional order storage found")
    return db


def verify(db):
    posts = {p[0]: p for p in db["posts"]}
    orders = {k for k, p in posts.items() if p[1] == "shop_order"}
    refunds = {k for k, p in posts.items() if p[1] == "shop_order_refund"}
    need(len(orders) == 41, "legacy order count mismatch")
    need(all(posts[k][2] in orders for k in refunds), "orphan refund")
    history = orders | refunds
    metadata, items, notes = defaultdict(dict), defaultdict(list), defaultdict(list)
    customers = {u for _, u in db["wc_customer_lookup"] if u}
    for _, k, key, value in db["postmeta"]:
        if k in history:
            if key in ("_customer_user", "_order_total", "_order_currency", "_transaction_id"):
                need(key not in metadata[k], "ambiguous core order metadata")
            metadata[k][key] = value
    lines = {}
    for line, k, kind, label in db["woocommerce_order_items"]:
        need(k in history, "unlinked order item")
        lines[line] = [kind, label, []]
        items[k].append(lines[line])
    for _, line, key, value in db["woocommerce_order_itemmeta"]:
        need(line in lines, "orphan item metadata")
        lines[line][2].append((key, value))
    note_ids, reviews = set(), 0
    for note, k, kind in db["comments"]:
        if kind == "review":
            reviews += 1
        if kind == "order_note":
            need(k in history, "orphan order note")
            notes[k].append(note)
            note_ids.add(note)
    for k in orders:
        meta = metadata[k]
        need(meta.get("_order_total") and meta.get("_order_currency")
             and any(row[0] == "line_item" for row in items[k]), "incomplete order")
        need(meta.get("_customer_user") in customers | {"0"}, "customer link unresolved")
    need(all(metadata[k].get("_refund_amount") for k in refunds), "refund amount missing")
    for kind, _, pairs in lines.values():
        need(pairs and (kind != "line_item" or "_qty" in dict(pairs)), "missing item metadata")
    comments = {r[0] for r in db["comments"]}
    need(all(n in comments for _, n, *_ in db["commentmeta"]),
         "orphan comment metadata")
    print("Legacy orders", len(orders), "| refunds", len(refunds), "| items", len(lines),
          "| item metadata", len(db["woocommerce_order_itemmeta"]), "| notes", len(note_ids),
          "| note metadata", sum(n in note_ids for _, n, *_ in db["commentmeta"]))
    print("Reviews", reviews, "| coupon lines", sum(a[0] == "coupon" for a in lines.values()),
          "| tax lines", sum(a[0] == "tax" for a in lines.values()),
          "| transaction references", sum(bool(metadata[k].get("_transaction_id")) for k in orders))
    if sys.argv[1:] == ["--sample"]:
        n = int(getpass.getpass("Private view, order ordinal 1-41 (blank cancels) > ") or 0)
        if not n:
            return
        need(1 <= n <= 41, "invalid ordinal")
        target = sorted(orders, key=int)[n-1]
        for k in [target] + sorted(r for r in refunds if posts[r][2] == target):
            print(json.dumps(dict(record=posts[k], total=metadata[k].get("_order_total"),
                                  currency=metadata[k].get("_order_currency"), notes=notes[k],
                                  items=[(kind, label, len(m)) for kind, label, m in items[k]]),
                             ensure_ascii=True))


if __name__ == "__main__":
    try:
        need(sys.argv[1:] in ([], ["--sample"], ["--plugins"]) and sys.stdin.isatty()
             and sys.stdout.isatty() and sys.stderr.isatty(), "use a private console")
        path = getpass.getpass("Local archive path > ").strip().strip('"')
        need(not path.replace(chr(92), "/").startswith("//"), "use a local archive")
        receipt = getpass.getpass("T03 SHA-256 > ").strip().lower()
        need(re.fullmatch("[0-9a-f]{64}", receipt), "invalid receipt")
        with open(path, "rb") as stream:
            need(digest(stream) == receipt, "receipt mismatch")
            stream.seek(0)
            if sys.argv[1:] == ["--plugins"]:
                scan(stream, plugins_only=True)
                print("Plugin scan only. Review conflicting files privately.")
            else:
                verify(scan(stream))
                print("Structural checks passed. Review conflicts and remaining controls separately.")
    except (Exception, KeyboardInterrupt) as exc:
        print("STOP", str(exc) if isinstance(exc, Stop) else "unsupported input or read error")
        sys.exit(1)
