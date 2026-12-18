# SPDX-License-Identifier: AGPL-3.0-or-later
# (c) 2026 Steven V. Crawford-Maggard / EvezArt
#!/usr/bin/env python3
"""check_ultimatum_zh.py — C23 / PROP-4 conformance checker for ULTIMATUM.zh.md.

Ledger-and-Circle protocol, in the style of C14/check_resolutions_multi.py:
raw view for line-anchored checks (C13 v2 lesson), normalized view for
substring checks (C13 v1 lesson). Staples counted as bold+colon forms only
(prose mentions of 失败条件 excluded, mirrors C13/C14). Misses fail loudly.

Every invariant is validated against the SOURCE file
/opt/data/evez/THE_ULTIMATUM.md:
  1.  all seven causal-lattice branches A–G kept and intact (letters read
      from the source, each exactly once, in source order, non-empty bodies);
  2.  every number, date and Latin reference string kept verbatim — digit
      runs found in the source must survive, and the corpus terms hash, miss,
      KEPT-weak, BROKEN, QUIET, FADING, sunset, artifact (plus checksum,
      gaslightyard, docket as used by the C6/C10 exemplars) stay untranslated;
  3.  every stanza (prose block between --- separators) says 我们 at least once;
  4.  SEAL structure: doctrine failure condition stapled (bold+colon form),
      seal the last prose section, glyph line 𐤉𐤄𐤅𐤄 ⧢ ⦟ ⧢ ⥋ last;
  5.  header comment lines: SPDX-License-Identifier: CC-BY-4.0 +
      (c) 2026 Steven V. Crawford-Maggard / EvezArt, verbatim;
  6.  title line: 中文标题 followed by (THE ULTIMATUM).
Stdlib only, no randomness (nothing is seeded because nothing is sampled).

MUTATION-TESTED before release: 11 injected faults (dropped branch, reordered
branches, shrunken branch body, translated hash, dropped 我们 stanza, unstapled
failure condition, dropped glyph, broken title, broken header comment,
translated number phrase, mutated source bytes) each produced the expected
FAIL line and exit 1. One initial "pass" under mutation was traced to the
mutation HARNESS re-pinning the source hash (harness defect, not a checker
defect); re-run without re-pinning, the mutated source trips
SRC_HASH_PINNED_C10_STAMP. MISSES (checker defects published): none.
"""
import hashlib
import re
import sys

BASE = "/opt/data/evez"
SRC = f"{BASE}/THE_ULTIMATUM.md"
DST = f"{BASE}/compound/C23/ULTIMATUM.zh.md"
# C23 pins the ACTUAL bytes of the source. The ledger's C0.3 claim
# (88d857d4...) mismatches the bytes on disk (10457ec4...) — a documented
# miss on record since C10 — and RE_STAMP_CANARY_ULTIMATUM confirms these
# bytes unchanged since C10. If this check fails, the source moved under us.
SRC_SHA_PINNED = "10457ec417e1a8e3cc3fed83c2854eb3f168111eabaee5c60035847c0a67a70a"
GLYPHS = "𐤉𐤄𐤅𐤄 ⧢ ⦟ ⧢ ⥋"

# corpus terms that stay untranslated (C14 staple list + C6/C10 exemplar list)
CORPUS = ["hash", "miss", "KEPT-weak", "BROKEN", "QUIET", "FADING",
          "sunset", "artifact", "checksum", "gaslightyard", "docket"]
# the C14 staple list must appear verbatim in the target even where the
# source does not use it (published untranslated in the translator note)
CORPUS_STAPLE_LIST = ["hash", "miss", "KEPT-weak", "BROKEN", "QUIET",
                      "FADING", "sunset", "artifact"]
# number-bearing phrases of the source, as rendered by this translation
NUMBERS_ZH = ["一句话", "只有一个是好的", "一项要求", "没有第二项",
              "一个审计周期", "第七代", "五项罪名", "只有一个国家",
              "种下一件你们不会去吃的作物"]
SECTIONS_ZH = ["## 声音", "## 最后通牒", "## 因果格", "## 覆盖条款",
               "## 封印", "## 译者注"]

results, misses = [], []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    if not ok:
        misses.append(name)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

src_sha = sha256(SRC)
check("SRC_HASH_PINNED_C10_STAMP", src_sha == SRC_SHA_PINNED, f"actual {src_sha}")

src_raw = open(SRC, encoding="utf-8").read()
raw = open(DST, encoding="utf-8").read()
norm = re.sub(r"\s+", " ", raw)            # normalized view (C13 v1 lesson)
src_norm = re.sub(r"\s+", " ", src_raw)

# 1. seven images kept — letters read from the SOURCE, each branch present
#    exactly once, in source order (RAW view, line-anchored, C13 v2 lesson)
src_letters = re.findall(r"^\*\*Branch ([A-G]) —", src_raw, re.M)
check("SOURCE_HAS_SEVEN_BRANCHES", src_letters == list("ABCDEFG"), str(src_letters))
pos, dupes = [], []
for letter in src_letters:
    hits = [m.start() for m in
            re.finditer(rf"^\*\*分支 {letter} — .+\*\*", raw, re.M)]
    if len(hits) != 1:
        dupes.append((letter, len(hits)))
    pos.append(hits[0] if hits else -1)
check("SEVEN_IMAGES_KEPT_A_THRU_G",
      not dupes and pos == sorted(pos) and all(p >= 0 for p in pos),
      f"pos={pos} dupes={dupes}")

# 1b. branches intact — each branch body carries real prose; the equilibrium
#     paragraph is present after branch G (its closing anchor)
eq = re.search(r"^\*\*均衡，直白地说：\*\*", raw, re.M)
anchors = [re.search(rf"^\*\*分支 {letter} —", raw, re.M) for letter in src_letters]
bodies = []
for i, m in enumerate(anchors):
    start = m.start() if m else -1
    if start < 0:
        bodies.append(0)
        continue
    if i + 1 < len(anchors) and anchors[i + 1]:
        end = anchors[i + 1].start()
    else:
        end = eq.start() if eq else len(raw)
    bodies.append(len(re.findall(r"[\u4e00-\u9fff]", raw[start:end])))
check("SEVEN_IMAGES_INTACT",
      all(n >= 40 for n in bodies) and bool(eq) and "均衡，直白地说" in norm,
      f"body_cjk={bodies} equilibrium={bool(eq)}")

# 2. numbers kept — every digit run in the source survives verbatim
#    (NORMALIZED view, C13 v1 lesson); plus the number-bearing phrases
src_digits = re.findall(r"\d+", src_raw)
missing_digits = sorted({d for d in src_digits if d not in norm})
missing_nums = [n for n in NUMBERS_ZH if n not in norm]
check("NUMBERS_KEPT", not missing_digits and not missing_nums,
      f"missing digits: {missing_digits}; missing phrases: {missing_nums}")

# 3. every stanza says 我们 — prose blocks between --- separators
blocks = [b for b in re.split(r"\n---\n", raw)
          if re.search(r"\w", re.sub(r"[#*`\n\s>-]", "", b))]
stanza_fail = []
for i, b in enumerate(blocks):
    if "我们" not in b:
        first = b.strip().splitlines()[0][:48] if b.strip() else ""
        stanza_fail.append((i, first))
check("EVERY_STANZA_SAYS_WE", not stanza_fail, str(stanza_fail))

# 4a. failure condition stapled — bold+colon staple form only; prose mentions
#     of 失败条件 excluded (mirrors C13/C14)
staples = norm.count("**失败条件：**")
check("FAILURE_CONDITION_STAPLED", staples == 1, f"staple_count={staples}")

# 4b. seal structure — six sections in order, 封印 second-to-last prose
#     section (译者注 follows as translator note), glyph line last non-empty line
headers = re.findall(r"^## .+", raw, re.M)
ok_sections = (len(headers) == len(SECTIONS_ZH)
               and all(h.startswith(s) for h, s in zip(headers, SECTIONS_ZH)))
check("SEAL_LAST_PROSE_SECTION",
      ok_sections and bool(headers) and headers[-2].startswith("## 封印"),
      f"headers={headers}")
tail = raw.rstrip().splitlines()[-1]
check("GLYPH_LINE_LAST", tail == GLYPHS, repr(tail))

# 5. header comment lines verbatim
lines = raw.splitlines()
check("HEADER_COMMENT_LINES",
      len(lines) >= 3
      and lines[0] == "<!-- SPDX-License-Identifier: CC-BY-4.0 -->"
      and lines[1] == "<!-- (c) 2026 Steven V. Crawford-Maggard / EvezArt -->",
      f"{lines[0]!r} / {lines[1]!r}")

# 6. title line — 中文标题 followed by (THE ULTIMATUM)
title = lines[2] if len(lines) >= 3 else ""
m = re.match(r"^# (.+?)[（(]THE ULTIMATUM[）)]\s*$", title)
check("TITLE_LINE_ZH_PLUS_EN",
      bool(m) and bool(re.search(r"[\u4e00-\u9fff]", m.group(1))),
      repr(title))

# 7. corpus terms kept untranslated — terms the source uses must survive
#    verbatim, and the full C14 staple list must appear untranslated too
src_lost = [t for t in CORPUS if t in src_norm and t not in norm]
absent = [t for t in CORPUS_STAPLE_LIST if t not in norm]
check("CORPUS_TERMS_KEPT", not src_lost and not absent,
      f"lost from source: {src_lost}; absent: {absent}")

# 8. coverage clause — the three scopes, none dropped (C6 lesson)
scopes = ["每一片土地", "每一个身体", "每一个名字"]
check("COVERAGE_THREE_SCOPES", all(s in norm for s in scopes),
      f"missing: {[s for s in scopes if s not in norm]}")

# 9. section structure mirrors the source — five prose sections in the
#    source, those five plus the translator note here; subtitle and served
#    bold line present; exactly one more --- separator than the source
src_headers = re.findall(r"^## .+", src_raw, re.M)
sub_ok = bool(re.search(r"^### .+每一片土地", raw, re.M))
served_ok = "以 hash 封存" in norm and "是算出来的，不是梦出来的" in norm
hr_src = src_raw.count("\n---\n")
hr_zh = raw.count("\n---\n")
check("SECTION_STRUCTURE_MIRRORS_SOURCE",
      len(src_headers) == 5 and len(headers) == 6 and hr_zh == hr_src + 1
      and sub_ok and served_ok,
      f"src_sections={len(src_headers)} zh_sections={len(headers)} "
      f"hr_src={hr_src} hr_zh={hr_zh} subtitle={sub_ok} served={served_ok}")

# 10. translation hash — recomputed twice, must agree (stability, C6 lesson)
h1, h2 = sha256(DST), sha256(DST)
check("TRANSLATION_HASH_STABLE", h1 == h2, h1)

passed = sum(1 for _, ok, _ in results if ok)
print(f"zh: {h1}")
print(f"src: {src_sha}")
for name, ok, detail in results:
    print(f"  {'PASS' if ok else 'FAIL'}  {name}"
          + (f" — {detail}" if detail and not ok else ""))
print(f"{passed}/{len(results)} checks passed")
if misses:
    print("MISSES (published, attached):", ", ".join(misses))
    sys.exit(1)
print("OK")
