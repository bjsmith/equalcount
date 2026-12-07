"""2023 as one vote table (party vote x candidate vote), and MMP-120 vs
MMP-T-120 worked through on it.

Each row says: in this electorate, this many voters gave their party vote to
party P and their candidate vote to a candidate of party C.  Informal votes
and "party vote only" ballots are rows too, so the rows add up to every
ballot cast (2,867,478).

Data: data/raw/2023/split-votes-electorate-1.csv … -72.csv, the Electoral
Commission's split-vote statistics for every electorate (official count),
from electionresults.govt.nz/electionresults_2023/statistics/.
The Commission gives each party-vote row an exact total and percentages to
two decimals.  Cells are rebuilt as total x percentage, rounded by largest
remainder so that every row adds up exactly to its published total.

Run:  python3 vote_table_2023.py
      writes docs/2023/vote-table/vote-table-2023.csv (the table, published with
      the page) and vote_table_2023.json (table + working, for build_vote_table_page.py)
"""
import csv
import json
import math
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
RAW = HERE / "data" / "raw" / "2023"
CSV_OUT = HERE / "docs" / "2023" / "vote-table" / "vote-table-2023.csv"
H = 120
TPM = "Te Pāti Māori"
PORT_WAIKATO = "Port Waikato"
INF = "Informal"
PVO = "None (party vote only)"
NOLIST = "Independent or party with no list"
CANCELLED = "None (poll cancelled)"
SHORT = {"National Party": "National", "Labour Party": "Labour", "Green Party": "Green",
         "ACT New Zealand": "ACT", "New Zealand First Party": "NZ First", TPM: TPM,
         "The Opportunities Party (TOP)": "TOP"}
# Column names in votes-for-registered-parties-by-electorate.csv that differ
PV_NAMES = {"Leighton Baker": "Leighton Baker Party", "NZ Loyal": "New Zealand Loyal"}


def clean(name):
    return re.sub(r"\s+", " ", name).strip()


def cand_label(h):
    h = clean(h)
    if h in ("Informal Candidate Votes", "Candidate Informals"):
        return INF
    if h == "Party Vote Only":
        return PVO
    if h == "Independents & parties with no list candidates":
        return NOLIST
    if "," in h:  # a candidate: "SURNAME, Given names (Party)"
        # last bracketed group; the party may itself end "(TOP)", names may have "(nickname)"
        party = clean(re.search(r"\(((?:[^()]|\([^()]*\))*)\)$", h).group(1))
        if party == "Independent":  # two may stand in one electorate: keep the name
            return f"Independent ({h.split(',')[0].title()})"
        return party
    return h


def lr_round(raw, target):
    """Round the values in raw to integers adding up exactly to target
    (largest remainder; target is within a few votes of sum(raw))."""
    out = [math.floor(x) for x in raw]
    diff = target - sum(out)
    order = sorted(range(len(raw)), key=lambda i: -(raw[i] - out[i]))
    if diff < 0:
        order = sorted(range(len(raw)), key=lambda i: raw[i] - out[i])
    i = 0
    while diff:
        j = order[i % len(order)]
        if diff > 0 or out[j] > 0:
            out[j] += 1 if diff > 0 else -1
            diff += -1 if diff > 0 else 1
        i += 1
    return out


def read_split(path, minus=None):
    """{(party vote, candidate label): count} with exact row totals.
    minus: {party vote: n} ballots in the row total that are in no column
    (Port Waikato, in the general-electorates file)."""
    with open(path, encoding="utf-8") as f:
        rows = list(csv.reader(f))
    cols = [cand_label(h) for h in rows[0][2:-1]]
    cells, totals = defaultdict(int), {}
    for r in rows[1:]:
        label = clean(r[0])
        if label.startswith("Total"):
            continue
        pv = INF if label.startswith("Informal") else label
        n = int(r[1]) - (minus or {}).get(pv, 0)
        totals[pv] = n
        raw = [int(r[1]) * float(x) / 100 for x in r[2:2 + len(cols)]]
        if n and not sum(raw):  # Port Waikato: poll cancelled, party votes only
            cells[(pv, CANCELLED)] += n
            continue
        for c, k in zip(cols, lr_round(raw, n)):
            cells[(pv, c)] += k
    return cells, totals


def cutoff(votes, H, k=4):
    """The seats either side of the last one: (rank, quotient, party, seat no.)."""
    q = sorted(((v / (2 * j + 1), p, j + 1) for p, v in votes.items() for j in range(H)), reverse=True)
    return [[i + 1, round(x, 1), SHORT.get(p, p), j] for i, (x, p, j) in enumerate(q) if H - k < i + 1 <= H + k]


def sainte_lague(votes, H):
    q = sorted(((v / (2 * k + 1), p) for p, v in votes.items() for k in range(H)), reverse=True)
    seats = defaultdict(int)
    for _, p in q[:H]:
        seats[p] += 1
    return {p: seats[p] for p in votes}, q[H - 1], q[H]


def main():
    # ---------- 1. The table ----------
    table = {}  # electorate -> {(pv, cv): n}
    for no in range(1, 73):
        path = RAW / f"split-votes-electorate-{no}.csv"
        with open(path, encoding="utf-8") as fh:
            name = re.sub(r"^\d+\s+|\s*\(Poll Cancelled\)$", "", clean(next(csv.reader(fh))[0]))
        cells, _ = read_split(path)
        table[name] = cells
    # Check against the Commission's own totals: every party's votes, summed
    # over electorates, must equal its official party vote exactly.
    with open(RAW / "votes-for-registered-parties-by-electorate.csv", encoding="utf-8") as fh:
        prow = list(csv.reader(fh))
    hdr = [clean(h) for h in prow[1]]
    combined = dict(zip(hdr, next(r for r in prow if r and r[0] == "Combined Totals")))
    official = {PV_NAMES.get(h, h): int(combined[h]) for h in hdr[1:hdr.index("Total Valid Party Votes")]}
    official[INF] = int(combined["Informal Party Votes"])
    rebuilt = defaultdict(int)
    for cells in table.values():
        for (pv, cv), n in cells.items():
            rebuilt[pv] += n
    assert dict(rebuilt) == official, {p: (rebuilt[p], official.get(p)) for p in rebuilt if rebuilt[p] != official.get(p)}

    # ---------- 2. Results from the table ----------
    party_votes = defaultdict(int)
    for cells in table.values():
        for (pv, cv), n in cells.items():
            if pv != INF:
                party_votes[pv] += n
    ballots = sum(sum(c.values()) for c in table.values())
    valid = sum(party_votes.values())

    wins = defaultdict(int)
    winners = {}
    for name, cells in table.items():
        if name == PORT_WAIKATO:  # poll cancelled; National won the by-election
            winners[name] = {"winner": "National Party", "votes": 0, "runner_up": "", "runner_up_votes": 0}
            wins["National Party"] += 1
            continue
        cand = defaultdict(int)
        for (pv, cv), n in cells.items():
            cand[cv] += n
        ranked = sorted(((n, c) for c, n in cand.items() if c not in (INF, PVO, NOLIST, CANCELLED)), reverse=True)
        winners[name] = {"winner": ranked[0][1], "votes": ranked[0][0],
                         "runner_up": ranked[1][1], "runner_up_votes": ranked[1][0]}
        wins[ranked[0][1]] += 1

    qual = [p for p in party_votes if party_votes[p] / valid >= 0.05 or wins[p] > 0]
    qv = {p: party_votes[p] for p in qual}
    ent, last_in, first_out = sainte_lague(qv, H)
    mmp = {p: max(ent[p], wins[p]) for p in qual}
    over = [p for p in qual if wins[p] > ent[p]]
    assert over == [TPM], over

    # ---------- 3. Categories ----------
    overhang_seats = [n for n, w in winners.items() if w["winner"] == TPM]

    def category(e, pv, cv):
        if e not in overhang_seats:
            return "7 Not in an overhang electorate"
        if cv == TPM:
            if pv == TPM:
                return "1 TPM candidate, TPM party vote"
            if pv in qual:
                return "2 TPM candidate, party vote for another qualifying party"
            if pv == INF:
                return "4 TPM candidate, informal party vote"
            return "3 TPM candidate, party vote for a party below the threshold"
        if pv == TPM:
            return "5 TPM party vote, candidate vote not for TPM"
        return "6 Neither vote for TPM"

    cat_tot = defaultdict(int)
    split_by = defaultdict(int)
    wasted_by = defaultdict(int)
    for e, cells in table.items():
        for (pv, cv), n in cells.items():
            k = category(e, pv, cv)
            cat_tot[k] += n
            if k[0] == "2":
                split_by[pv] += n
            if k[0] == "3":
                wasted_by[pv] += n
    W = sum(wasted_by.values())
    S = sum(split_by.values())

    # ---------- 4. MMP-T ----------
    def adjusted(w_used, f):
        v = {p: float(x) for p, x in qv.items()}
        v[TPM] += w_used + f * S
        for p, n in split_by.items():
            v[p] -= f * n
        return v

    def tpm_seats(w_used, f):
        return sainte_lague(adjusted(w_used, f), H)[0][TPM]

    E = wins[TPM]
    steps = {"after_wasted_all": tpm_seats(W, 0)}
    if steps["after_wasted_all"] >= E:
        lo, hi = 0.0, float(W)
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if tpm_seats(mid, 0) >= E else (mid, hi)
        w_used, f = hi, 0.0
    else:
        w_used = W
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if tpm_seats(W, mid) >= E else (mid, hi)
        f = hi
    v_final = adjusted(w_used, f)
    final, last_in_T, first_out_T = sainte_lague(v_final, H)
    # what TPM gets with f a whisker lower
    just_below = sainte_lague(adjusted(w_used, f - 1e-4), H)[0][TPM]

    # ---------- how f is found, for the page ----------
    # (a) a sweep over f: TPM's E-th quotient against the bar it must beat.
    def sweep_row(x, note=""):
        """TPM gets an E-th seat exactly when its E-th quotient (votes / (2E-1))
        beats the bar: the H-th largest of all other quotients, leaving out
        TPM's own E-th and later ones."""
        v = adjusted(w_used, x)
        q = sorted(((v[p] / (2 * j + 1), p, j + 1) for p in qual for j in range(H)
                    if not (p == TPM and j + 1 >= E)), reverse=True)
        bar, owner, seat_no = q[H - 1]
        return {"f": x, "note": note, "tpm_votes": v[TPM], "tpm_q": v[TPM] / (2 * E - 1),
                "bar": bar, "bar_party": S_(owner), "bar_seat_no": seat_no,
                "tpm_seats": sainte_lague(v, H)[0][TPM]}

    S_ = lambda p: SHORT.get(p, p)

    # Method 1, bisection, as the solver above runs it: keep a range [lo, hi]
    # known to contain f, try its middle, and keep the half that still does.
    bisection = []
    lo, hi = 0.0, 1.0
    for it in range(1, 61):
        mid = (lo + hi) / 2
        r = sweep_row(mid)
        enough = r["tpm_seats"] >= E
        if it <= 20:
            bisection.append({**r, "it": it, "lo": lo, "hi": hi, "enough": enough})
        lo, hi = (lo, mid) if enough else (mid, hi)
    assert hi == f

    # Method 2, closed form.  TPM's E-th quotient T(f) = (V_T + W + f S)/(2E-1)
    # rises with f; each other quotient (V_p - f s_p)/(2k-1) falls, so T(f)
    # overtakes it once, at its crossing point
    #   f_pk = ((2E-1) V_p - (2k-1)(V_T + W)) / ((2k-1) S + (2E-1) s_p).
    # TPM has an E-th seat when at most H - E other quotients are still above
    # T(f), so f is the (H - E + 1)-th largest crossing point.
    DT, VTW = 2 * E - 1, qv[TPM] + w_used
    cross = []
    for p in qual:
        if p == TPM:
            continue
        for k in range(1, H + 1):
            Dk = 2 * k - 1
            num, den = DT * qv[p] - Dk * VTW, Dk * S + DT * split_by.get(p, 0)
            cross.append((num / den, S_(p), k, Dk, num, den))
    cross.sort(reverse=True)
    rank = H - E + 1
    f_closed = max(cross[rank - 1][0], 0.0)
    assert abs(f_closed - f) < 1e-9, (f_closed, f)
    # For the page: each party's crossing points fall as k rises, so its
    # list crosses the answer once.  n_p = its quotients with crossing point
    # above f (the seats it keeps); show k = n_p and n_p + 1 in full.
    boundary = []
    for p in sorted((p for p in qual if p != TPM), key=lambda p: -qv[p]):
        n_p = sum(1 for c in cross if c[1] == S_(p) and c[0] > f_closed + 1e-12)
        for k in (n_p, n_p + 1):
            if k < 1:
                continue
            Dk = 2 * k - 1
            sp_ = split_by.get(p, 0)
            boundary.append({"party": S_(p), "n_p": n_p, "k": k, "Dk": Dk, "Vp": qv[p], "sp": sp_,
                             "DTVp": DT * qv[p], "DkA": Dk * VTW, "num": DT * qv[p] - Dk * VTW,
                             "DkS": Dk * S, "DTsp": DT * sp_, "den": Dk * S + DT * sp_,
                             "f": (DT * qv[p] - Dk * VTW) / (Dk * S + DT * sp_), "kept": k == n_p})
    assert sum(b["n_p"] for b in boundary if b["kept"]) == rank - 1
    assert max(b["f"] for b in boundary if not b["kept"]) == f_closed
    crossing = {"rank": rank, "above_1": sum(c[0] > 1 for c in cross), "boundary": boundary,
                "n_quotients": len(cross),
                "window": [{"rank": i + 1, "f": c[0], "party": c[1], "k": c[2], "Dk": c[3]}
                           for i, c in enumerate(cross) if rank - 6 <= i + 1 <= rank + 5],
                "kept": {S_(p): sum(1 for c in cross[:rank - 1] if c[1] == S_(p)) for p in qual if p != TPM}}

    # (b) the exact value: just below f, the last seat (seat H) goes to party
    # p's k-th quotient and TPM's E-th quotient is next.  f is where they meet:
    #   (V_T + W + f S) / (2E - 1) = (V_p - f s_p) / (2k - 1)
    v_below = adjusted(w_used, f - 1e-6)
    seats_below, last_below, _ = sainte_lague(v_below, H)
    p = last_below[1]
    k, DT = seats_below[p], 2 * E - 1
    Dp = 2 * k - 1
    VTW, Vp, sp = qv[TPM] + w_used, qv[p], split_by.get(p, 0)
    num, den = DT * Vp - Dp * VTW, Dp * S + DT * sp
    assert abs(num / den - f) < 1e-9, (num / den, f)
    f_tie = {"party": S_(p), "k": k, "Dp": Dp, "DT": DT, "E": E, "VT": qv[TPM], "W": w_used,
             "VTW": VTW, "Vp": Vp, "sp": sp, "S": S, "num": num, "den": den, "f": num / den,
             "q": (VTW + f * S) / DT}

    # cross-check with the simulation code
    import mc_overhang as m
    order = list(qual)
    idx = {p: i for i, p in enumerate(order)}
    s = {"votes": [qv[p] for p in order], "elec": [wins[p] for p in order],
         "qual": list(range(len(order))),
         "pools": {idx[TPM]: (W, {idx[p]: n for p, n in split_by.items()})}}
    a_sim, d_sim = m.proposed_system(s, H, "T")
    sim = {order[i]: a_sim[i] for i in a_sim}
    assert sim == final, (sim, final)
    assert abs((d_sim["lam"][idx[TPM]] - 1) - f) < 1e-4

    # ---------- rows for the page ----------
    rows = []
    for e, cells in table.items():
        for (pv, cv), n in sorted(cells.items(), key=lambda x: -x[1]):
            if not n:
                continue
            k = category(e, pv, cv)
            to_tpm = n if k[0] == "3" else f * n if k[0] == "2" else 0
            rows.append({"e": e, "pv": pv, "cv": cv, "n": n, "cat": k,
                         "to_tpm": round(to_tpm, 1)})
    CSV_OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(CSV_OUT, "w", newline="", encoding="utf-8-sig") as fh:  # BOM so Excel reads the macrons
        w = csv.writer(fh)
        w.writerow(["Election", "Electorate", "Party vote", "Candidate vote", "Votes", "Category",
                    "Party vote moved to TPM under MMP-T-120"])
        for r in rows:
            w.writerow(["2023", r["e"], r["pv"], r["cv"], r["n"], r["cat"], r["to_tpm"]])

    S_ = lambda p: SHORT.get(p, p)
    out = {
        "H": H,
        "ballots": ballots,
        "valid_party_votes": valid,
        "informal_party_votes": ballots - valid,
        "party_votes": {S_(p): n for p, n in sorted(party_votes.items(), key=lambda x: -x[1])},
        "qualifying": [S_(p) for p in sorted(qual, key=lambda p: -qv[p])],
        "wins": {S_(p): wins[p] for p in sorted(qual, key=lambda p: -qv[p])},
        "entitlement": {S_(p): ent[p] for p in sorted(qual, key=lambda p: -qv[p])},
        "last_seat": [round(last_in[0], 1), S_(last_in[1])],
        "next_seat": [round(first_out[0], 1), S_(first_out[1])],
        "mmp": {S_(p): mmp[p] for p in sorted(qual, key=lambda p: -qv[p])},
        "mmp_house": sum(mmp.values()),
        "winners": winners,
        "categories": dict(sorted(cat_tot.items())),
        "split_by": {S_(p): n for p, n in sorted(split_by.items(), key=lambda x: -x[1])},
        "wasted_by": {S_(p): n for p, n in sorted(wasted_by.items(), key=lambda x: -x[1])},
        "W": W, "S": S,
        "tpm_after_wasted": steps["after_wasted_all"],
        "w_used": w_used, "f": f, "tpm_seats_just_below_f": just_below,
        "bisection": bisection, "crossing": crossing, "f_tie": f_tie,
        "moved": {S_(p): f * n for p, n in split_by.items()},
        "adjusted": {S_(p): v_final[p] for p in sorted(qual, key=lambda p: -qv[p])},
        "final": {S_(p): final[p] for p in sorted(qual, key=lambda p: -qv[p])},
        "final_last_seat": [round(last_in_T[0], 1), S_(last_in_T[1])],
        "final_next_seat": [round(first_out_T[0], 1), S_(first_out_T[1])],
        "cutoff_before": cutoff(qv, H),
        "cutoff_after_wasted": cutoff(adjusted(W, 0), H),
        "cutoff_after": cutoff(v_final, H),
        "qualifying_votes_before": sum(qv.values()),
        "qualifying_votes_after": sum(v_final.values()),
        "rows": rows,
    }
    (HERE / "vote_table_2023.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k != "rows"}, ensure_ascii=False, indent=1))
    print("rows:", len(rows))


if __name__ == "__main__":
    main()
