"""Build the 2023 vote table page for the site: docs/2023/vote-table/index.html,
from vote_table_2023.json and vote_table_2023.template.html.  The page offers
docs/2023/vote-table/vote-table-2023.csv (written by vote_table_2023.py) for
download.  build_site.py runs this too.

Run:  python3 vote_table_2023.py        (rebuilds the table and the CSV)
      python3 build_vote_table_page.py
"""
import json
from pathlib import Path

from build_site import NAV_CSS, REPO_URL, nav
from vote_table_2023 import CSV_OUT, SHORT

HERE = Path(__file__).parent
OUT = "2023/vote-table/index.html"  # under docs/


def code(name):
    return f'<a href="{REPO_URL}/blob/main/{name}"><code>{name}</code></a>' if REPO_URL else f"<code>{name}</code>"


ABOUT = f"""
<p><b>Source.</b> The Electoral Commission's split-vote statistics for each of the 72 electorates
(official count, 2023 general election), downloaded from
<a href="https://www.electionresults.govt.nz/electionresults_2023/statistics/">electionresults.govt.nz</a>
on 5 December 2026. For each electorate the Commission gives, for every party vote, the exact number of
ballots and the percentage of them that went to each candidate, to two decimals.</p>
<p><b>Rounding.</b> Each cell is rebuilt as ballots × percentage and rounded so that every row adds up
exactly to the Commission's total (largest remainder). Party-vote totals by electorate and nationally
therefore match the official results exactly; a cell can be out by a vote or two, so small rows are
approximate. Candidate totals rebuilt this way match the official count closely: in Tāmaki Makaurau, the
closest Te Pāti Māori seat, they give Kemp 10,068 and Henare 10,026, exactly the official count (a judicial
recount later cut the margin to 4; the split-vote statistics are from the official count).</p>
<p><b>Port Waikato.</b> The poll was cancelled after a candidate died, so party votes were cast but no
candidate votes. Its ballots appear with the candidate vote <i>None (poll cancelled)</i>. National won the
November 2023 by-election and is credited with the seat. Port Waikato is not a Te Pāti Māori electorate,
so this changes nothing in the working.</p>
<p><b>Labels.</b> Candidate votes are labelled by the candidate's party. Independents are labelled by
surname, so two in one electorate stay distinct. <i>None (party vote only)</i> is a ballot with a party vote
and no candidate vote; <i>Informal</i> is an informal vote of either kind. The CSV download uses the
parties' full registered names.</p>
<p><b>Method.</b> MMP-T at 120 seats as set out in the report: wasted votes (Te Pāti Māori candidate,
party vote below the threshold) move first, then the same share <i>f</i> of every split ballot's party vote,
just enough to cover the overhang. The result is checked against the simulation code used in the report.
Code: {code("vote_table_2023.py")} builds the table and the working; {code("build_vote_table_page.py")}
builds this page. Raw data: {code("data/raw/2023/")}.</p>
"""


def main():
    d = json.loads((HERE / "vote_table_2023.json").read_text(encoding="utf-8"))

    # Short party names, as in the working (National, Labour, TOP ...).
    S = lambda p: SHORT.get(p, p)
    for r in d["rows"]:
        r["pv"], r["cv"] = S(r["pv"]), S(r["cv"])
    for w in d["winners"].values():
        w["winner"], w["runner_up"] = S(w["winner"]), S(w["runner_up"])

    # Compact rows for embedding: lookup lists + arrays.
    E = list(dict.fromkeys(r["e"] for r in d["rows"]))
    PV = sorted({r["pv"] for r in d["rows"]})
    CV = sorted({r["cv"] for r in d["rows"]})
    CATS = sorted({r["cat"] for r in d["rows"]})
    rows = [[E.index(r["e"]), PV.index(r["pv"]), CV.index(r["cv"]), r["n"], CATS.index(r["cat"]), r["to_tpm"]]
            for r in d["rows"]]
    data = {"about": ABOUT, "E": E, "PV": PV, "CV": CV, "CATS": CATS, "rows": rows,
            **{k: v for k, v in d.items() if k != "rows"}}
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    mb = CSV_OUT.stat().st_size / 1e6
    info = f"{len(rows):,} rows, {mb:.1f} MB. Opens in Excel, Google Sheets or R."
    page = (HERE / "vote_table_2023.template.html").read_text(encoding="utf-8")
    page = (page.replace("/*DATA*/null", blob).replace("/*NAV_CSS*/", NAV_CSS)
                .replace("<!--NAV-->", nav(OUT, "2023")).replace("<!--CSVINFO-->", info))
    out = HERE / "docs" / OUT
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"wrote {out.relative_to(HERE)} ({len(page) // 1024} KB, {len(rows)} rows)")


if __name__ == "__main__":
    main()
