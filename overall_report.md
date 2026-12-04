# Counting each vote once: the Overhang Transfer

### A rule change that would stop overhang being used to win elections in New Zealand, tested on the elections since 2005, the 2026 result, and 160,000 simulated elections

*Draft for discussion, 29 November 2026. The 2026 figures use the official count; split votes are estimated from 2023 patterns until the Electoral Commission publishes its split-vote statistics (due by 18 December). The code behind every figure is on [GitHub](https://github.com/bjsmith/equalcount).*

---

## Summary

**The problem.** Under [MMP](#gloss-mmp), a party that wins more electorates than its party vote entitles it to keeps the extra seats, and Parliament grows to fit them. These [overhang](#gloss-overhang) seats come mostly from [split ballots](#gloss-split): an electorate vote for one party's candidate and a party vote for another. Those ballots shape Parliament twice. Overhangs were 0–2 seats until 2026, when National and Te Pāti Māori together won ten, and Parliament grew to 130. Nothing in the rules stops a bloc from organising its voters to do this on purpose.

**The proposal.** The **Overhang Transfer**: when, and only when, a party overhangs, count just enough of the split ballots that elected its candidates as if their party vote had gone to the candidate's party, taking the same share from each. Every electorate MP keeps their seat, and the House doesn't need to grow. The plan tested here pairs it with 20 more list seats (141 in all) and, optionally, the **[Backup Vote](#gloss-bv)**, which uses the same mechanism to count votes for parties below the [threshold](#gloss-threshold).

**What the evidence shows.**

1. **When both sides game about equally, the transfer makes little difference.** That describes the historical elections, where overhangs were small, and 2026, where the two blocs' overhangs largely cancelled. It also describes the simulated futures in which both blocs keep splitting their votes. In all of these the transfer controls the size of the House, but it is not clearly fairer between the blocs. On the votes as cast it is slightly less proportional; in the simulated futures it becomes more proportional only as gaming fades (point 3).
2. **When one side games more than the other, the transfer makes a large difference.** As overhang becomes lopsided under current rules, the bloc that overhangs more wins more seats than its votes justify. With the transfer it doesn't: in the most lopsided elections it cuts the gap between the blocs' seat and vote shares by more than a third, and in the scenario where one bloc escalates its gaming, it holds that gap at its usual level while under current rules it grows by two-thirds.
3. **Because gaming no longer pays, parties no longer need to do it.** In the simulations, split-voting strategies fade once they stop paying, and in those simulations, with 20 more list seats the typical election needs no transfer at all within a decade. Parties can compete for votes on their policies instead of on how their supporters split their ballots.

**What it costs.** Some split voters' party votes count partly for the party they elected locally. On the 2026 result that is part of the vote of 12.6% of voters, about 204,000 votes' worth, and ACT would lose 3 of its 13 seats. In a balanced election like 2026 that cost buys little; it is the price of insurance against the unbalanced one.

**Conclusion.** The case for the transfer is not that it makes typical elections more proportional. It is that it stops overhang being a way to win, so fairness between the blocs no longer depends on both sides gaming the rules equally. It works best with 20 more list seats. The Backup Vote adds a separate, measurable gain in fairness between the blocs by rescuing wasted votes, and is best weighed against lowering the threshold.

**Still to come:** 2026 figures recalculated from the official split-vote statistics, and a narrower variant that transfers only pivotal ballots.

---

## 1. Overhang in New Zealand

New Zealand has elected its Parliament by MMP since 1996. A party vote sets each party's share of the 120 seats; an electorate vote elects a local MP from within some party's share, and list MPs fill the rest. When a party wins more electorates than its share allows, it keeps the extra seats and the House grows.

From 2005 to 2023 overhangs were 0–2 seats, almost all from Māori parties winning Māori electorates. In 2026, on the official count, National won 40 electorates against an entitlement of 34, and Te Pāti Māori 5 against 1, so Parliament grew to 130. Because both blocs overhung, the effects largely cancelled: the right won 48.9% of the party vote for parties in Parliament and 50.0% of the seats, one short of a majority.

**Who can game the status quo.** The balance in 2026 is not something the rules guarantee. Three plays are open, and they are not equally available to both sides:
1. **Te Pāti Māori's built-in advantage.** It can win Māori electorates while its supporters give their party vote elsewhere. The play is capped by the 7 Māori seats, at about 6 overhang seats.
2. **The major-party [split-list](#gloss-splitlist) play.** Whichever of National or Labour wins many electorates can ask its supporters to tick its candidates and party-vote a partner. The overhang grows with the electorates won: National's 40 on the 2026 map against Labour's 22, though Labour won 46 in 2020.
3. **The left's combined play.** On the Māori roll, tick Te Pāti Māori and party-vote Labour; on the general roll, tick Labour and party-vote Green. Each voter gets one instruction, so it is no harder mechanically than the right's play, but it is harder to message nationally. In our judgement the left's real limit is how many general electorates Labour wins.

So the realistic risk is not a balanced arms race but an unbalanced one, in which whichever bloc dominates the electorates can manufacture more overhang than the other.

---

## 2. The principle: one voter, one share

MMP gives each voter two ticks, but there is only one Parliament to make up, and every voter should have an equal hand in its party make-up: **one share each**. Usually the party vote carries that share; a party's electorate MPs are drawn from the seats its party vote earns.

**Overhang breaks the equal share principle.** An overhang seat isn't covered by any party votes, but someone's ballot elected that MP. If those voters split their ballot, their party votes still count in full for another party, so their ballots shape Parliament twice. There are two ways to keep such a voter at one share: grow Parliament, so everyone else counts for a little less (current law), or **count the voter once**, filling their share with the tick that already elected an MP.

| Your ballot | Current MMP | With the transfer |
|---|---|---|
| Both ticks for the same party | One share, to that party | Same |
| Split; your MP's seat is covered by their party's own votes | One share, by party vote | Same |
| Split; your MP holds an overhang seat | **More than one share**: the MP's seat plus your full party vote | One share: just enough of these ballots count for the MP's party to cover the seat |
| Party vote below the threshold; electorate vote elected an overhanging party's candidate | **No share** | One share, for the MP's party |

Nobody has a choice taken away, and a straight ballot is never counted differently. Because strategic splitting happens inside [blocs](#gloss-bloc) (an ACT voter ticks the National candidate; a Labour voter ticks the Te Pāti Māori candidate), counting those ballots for the electorate MP's party mostly moves votes between partners. What it removes is the bloc's seats on top of its share.

---

## 3. The changes

### 3.1 More list seats

More list seats mean a party needs a smaller share of the vote to cover its electorates: with 71 electorates and 50 list seats, a party winning 40 electorates needs about 33% of the qualifying vote; with 70 list seats, about 28%. The 1986 Royal Commission thought the ideal House would have about 140 seats, and the 2023 Independent Electoral Review recommended Parliament grow with the population (Recommendation R10) and fixing an uneven number of seats. 141 seats gets to a 50-50 ratio between list and electorate seats and is roughly proportional to the growth in square root population since Parliament's size was set to 120 in 1996. More list seats reduce overhang but, on their own, just leave engineered splitting as profitable as before.

### 3.2 The Overhang Transfer

The count is unchanged unless a party overhangs. When one does (the full calculation is in Appendix B):

1. **Apply the threshold** on raw party votes, so no transfer can push a party in or out of Parliament.
2. **Use wasted votes first.** On ballots behind the overhanging party's *winning* candidates whose party vote went to a party below the threshold, count the party vote for the overhanging party, only as many as needed.
3. **Then transfer the same fraction of other split ballots** behind its winners, just enough to cover the overhang. Nothing is random, so a recount gives the same answer.
4. **Leftover overhang is treated as now.** If every such ballot isn't enough, the House grows by the remainder.
5. **Allocate seats** on the adjusted votes.

**2026 (official count, split votes estimated).**

| Seats | National | Labour | Green | ACT | NZ First | Opportunity | Te Pāti Māori | House |
|---|---|---|---|---|---|---|---|---|
| Current law | 40 | 36 | 17 | 13 | 12 | 7 | 5 | 130 |
| With the transfer | 40 | 34 | 15 | **10** | 10 | 7 | 5 | **121** |

National's 6-seat overhang is covered by moving 45% of the party votes on split ballots behind its winners, mostly ACT and NZ First votes. Te Pāti Māori's can't be fully covered, so the House is 121. In 2023, the transfer would have covered Te Pāti Māori's two-seat overhang with 35,038 votes, keeping Parliament at 120 and the left bloc at 44.2% of the seats on 44.1% of the counted vote.

Every electorate MP keeps their seat. The rule works on parties and needs no blocs defined. And decoy parties gain nothing, because the transfer follows each voter's own ballot rather than a declared link between a candidate and a list (section 6.2).

### 3.3 The Backup Vote

The transfer uses wasted votes only when an overhang needs them. The Backup Vote uses the same mechanism **at every election**: a party vote for a party below the threshold counts for the party of the voter's electorate candidate, if that party is in Parliament. In effect the electorate vote becomes a contingent second preference, close to the "spare vote" the 2023 Review discussed, with no change to the ballot paper. It answers a different problem, wasted votes rather than overhang, and it is the obvious alternative to lowering the threshold.

---

## 4. What the evidence shows

### 4.1 How it was tested

Every rule was applied to the same ballots, held as a table of party vote × electorate candidate for each electorate. Four tests (details in Appendix A):
- **Real elections:** 2005–2023 recounted, and 2026 with split votes estimated.
- **Experiment 1:** 5,000 deliberately extreme elections, a stress test.
- **Experiment 2:** 5,000 elections calibrated to New Zealand's 2005–2023 results.
- **Experiment 3:** 1,000 futures of five elections from 2026, in which voters and parties respond to each system's incentives. Those responses are modelled, not observed. Two further scenarios let the split-list strategy spread under current rules.

The first three use [fixed ballots](#gloss-fixed): voters behave the same whatever the rules. Five measures are used throughout (Appendix C), including raw and adjusted versions of the [Gallagher index](#gloss-gallagher):
 - The **raw** index compares seats with every party vote as cast.
 - The **[adjusted](#gloss-adj)** index is adapted to the design of both MMP and the transfer, so that it measures each system against what it sets out to do. Like MMP's allocation of seats, it leaves out votes for parties below the threshold. Like the transfer, it counts each voter once: a split voter whose electorate vote elected an MP can count through that vote instead of their party vote. (A sub-threshold voter whose electorate vote elected an MP is counted for that MP's party, as under the Backup Vote.)

Fairness between the blocs is measured by the [bloc seat–vote gap](#gloss-blocgap): how far each governing bloc's share of seats is from its share of the party vote.

### 4.2 When both sides game about equally

**Real elections.** From 2005 to 2023, every overhang would have been fully covered and Parliament would have stayed at 120. The raw index was slightly worse with the transfer in 3 of 5 overhang years (Appendix A). In 2026, with both blocs overhanging, the transfer narrows the gap between the blocs (1.07 → 0.66 points), but moving about 204,000 votes' worth makes the raw index clearly worse (3.39 → 4.87).

**Simulated futures.** In Experiment 3's baseline, both blocs keep splitting their votes and their overhangs partly cancel. Averaged over all those elections:

| Option | [House above base](#gloss-house): median / max | [Voters counted differently](#gloss-touched) | Bloc seat–vote gap, points | Raw Gallagher | Adjusted Gallagher |
|---|---|---|---|---|---|
| Current MMP (121 seats) | 11 / 34 | 0% | 1.70 | 4.82 | 1.37 |
| **The plan: 20 more list seats (141)** | | | | | |
| MMP at 141 | 6 / 32 | 0% | 1.33 | 3.84 | 0.92 |
| + the transfer | 0 / 9 | 0.9% | 1.22 | 3.35 | 0.26 |
| + the transfer and Backup Vote | 0 / 10 | 4.0% | 1.00 | 3.58 | 0.21 |
| **Without the extra seats (121)** | | | | | |
| Current MMP + the transfer | 1 / 17 | 3.9% | 1.82 | 4.67 | 0.65 |
| Current MMP + the transfer and Backup Vote | 2 / 18 | 5.8% | 1.63 | 5.01 | 0.85 |
| *Benchmark: pure PR, 3.5% threshold* | *0 / 0* | *0%* | *0.70* | *1.61* | *0.24* |

- **The extra list seats do most of the work on the bloc gap** (1.70 → 1.33 points). Adding the transfer narrows it only slightly further (1.22).
- **The transfer controls the House**: within 9 seats of base at 141, against up to 32 above under MMP.
- **The Backup Vote is fairer between the blocs** (1.00 points), because it rescues votes that the threshold would waste. That gain doesn't depend on overhang, and it shows on fixed ballots too.
- **Without the extra seats, the transfer leaves the bloc gap slightly wider than MMP's** (1.82 against 1.70). That isn't the transfer adding unfairness. In these futures the votes wasted below the threshold fall more on the left, which on its own over-represents the right: pure PR with a 5% threshold does the same on these ballots. Under MMP, Te Pāti Māori's overhang happens to offset that; the transfer removes the offset, along with the rest of the overhang. At 121 seats some [plurality](#gloss-plurality) overhang also remains, mostly National's.

On fixed ballots (Experiment 2) the averages tell the same story: modest gains between the blocs, and a raw index slightly worse than MMP at 141 (3.41 → 3.50), because some votes are counted for a party other than the one ticked.

### 4.3 When one side games more than the other

Averages hide the case the transfer is built for. To see it without picking examples, every one of Experiment 2's 5,000 elections was grouped by how [lopsided](#gloss-lopsided) its overhang would be under current rules: how many more overhang seats one bloc wins than the other. The groups are defined from the votes, before any rule is applied, and every group is shown.

**Bloc seat–vote gap, points, by how lopsided the overhang is** (Experiment 2, fixed ballots; same elections in every row):

| Net overhang under current rules | 0–1 seats | 2–3 | 4–5 | 6 or more |
|---|---|---|---|---|
| Share of elections | 46% | 17% | 25% | 11% |
| Current MMP (121) | 1.38 | 1.50 | 2.07 | 2.41 |
| MMP at 141 | 1.39 | 1.44 | 1.78 | 1.84 |
| + the transfer | 1.36 | 1.25 | 1.27 | **1.17** |
| + the transfer and Backup Vote | 0.69 | 0.69 | 0.79 | 0.81 |
| Current MMP + the transfer (121) | 1.34 | 1.39 | 1.44 | 1.53 |

- **When overhang is balanced, the transfer does nothing**, which is correct: there is nothing to fix.
- **As overhang becomes lopsided, current rules get less fair and the transfer doesn't.** Under MMP the bloc gap rises from 1.38 to 2.41 points; with the transfer it stays flat. In the most lopsided elections the transfer cuts the gap by more than a third at either size (1.84 → 1.17 at 141 seats; 2.41 → 1.53 at 121).
- **The Backup Vote is lower everywhere**, reflecting its separate effect on wasted votes.

**If one bloc escalates.** In Experiment 3's escalation scenario, the split-list strategy spreads under current rules because it pays, and it spreads unevenly, favouring the bloc that holds more electorates. Under the reforms the strategy gains nothing, so their results don't change.

| Experiment 3, if gaming escalates | House above base: max | Bloc seat–vote gap: median | Bloc seat–vote gap: worst 10% of elections |
|---|---|---|---|
| Current MMP (121) | 60 | 2.80 (1.70 without escalation) | 8.03 |
| MMP at 141 | 57 | 2.04 (1.33) | 6.77 |
| + the transfer | 9 | 1.22 (unchanged) | 4.12 |
| + the transfer and Backup Vote | 10 | 1.00 (unchanged) | 3.40 |

**The worst cases, across every test.** The average bloc gap in the worst 10% of elections, a measure that needs no grouping at all:

| At 141 seats | MMP | + the transfer | + the transfer and Backup Vote |
|---|---|---|---|
| Typical New Zealand elections (Exp 2) | 5.03 | 4.77 | 2.68 |
| Extreme elections (Exp 1) | 10.46 | 8.82 | 4.92 |
| Simulated futures, both sides gaming (Exp 3) | 4.71 | 4.12 | 3.40 |
| Simulated futures, one side escalating (Exp 3) | 6.77 | 4.12 | 3.40 |

The transfer's protection is modest in typical elections and large where gaming is extreme or one-sided.

**The counterweight.** At the party level the worst cases go the other way. In the elections where the transfer does the most work, it moves the most votes, so the worst 10% of raw Gallagher scores are higher with it: slightly on typical elections (6.04 → 6.07 at 141) and sharply in the stress test (11.25 → 15.33). The transfer protects fairness between the blocs, which decides governments, at the cost of a larger departure from the ticks as cast when it is working hardest.

### 4.4 Removing the need to game

Once splitting behind an overhanging winner no longer pays, the incentive to organise it goes. In the simulated futures, partner parties that lose seats to the transfer campaign for both ticks, and split-voting strategies fade:
- **Transfers become rare.** At 121 seats, the share of elections needing any transfer falls from 99% in 2029 to 64% by 2041, and the share of voters affected from 8.3% to 3.1%. With 20 more list seats the typical election needs no transfer at all from 2035.
- **Proportionality follows.** In the first simulated election the transfer is less proportional than MMP on the raw index, because it moves many votes. As transfers fade, it becomes more proportional: at 141 seats, 3.48 against 3.37 in 2029, and 3.37 against 4.07 in 2041, by which point splitting has become entrenched under MMP.
- **One play survives in part.** Where leftover overhang still grows the House, Te Pāti Māori's play keeps some of its value, because its uncovered seats still add to its bloc. It is worth far less than under current rules.

This is the part of the case that rests most on the behaviour model, whose responses were reasoned out by the author rather than observed. But it is the obvious response: people stop doing what no longer pays. The result is an electoral contest in which parties win seats by winning votes, not by coordinating how their supporters split their ballots.

---

## 5. Costs, and the cost of not changing

**Some voters' party votes count for another party.** On the 2026 result, 12.6% of voters would have part of their party vote counted for another party, about 204,000 votes' worth (about 7% of the party vote). In the simulated futures at 141 seats the median is 0.9% of voters with the transfer and 4.0% with the Backup Vote.

**Partner parties lose seats.** In 2026 ACT would fall from 13 to 10, NZ First from 12 to 10, and Labour and the Greens by 2 each. These are the parties that campaign for split votes, and several are in government, so they hold a veto over any change.

**The first elections are a shock.** Before voters adapt, almost every election involves a transfer, and at 121 seats some party loses two or more seats in 82% of first elections. With the transfer at 141 seats, the most seats any party loses in a single election is a median of 1 and a maximum of 11.

**Splitters who aren't gaming pay too.** The same fraction is moved from every split ballot behind an overhanging winner, including personal votes for popular MPs. In 2026 that includes about 9,900 Labour and 4,800 Green votes counted for National, and about 66,000 Labour and Green votes in the Māori electorates counted for Te Pāti Māori. A variant that moves only pivotal ballots, in seats where the split votes exceeded the winning margin, is being tested.

**A rare paradox.** In about 10 in 10,000 small changes to the vote, a party gains party votes and loses a seat ([monotonicity paradox](#gloss-paradox)). Current MMP has none.

**The cost of not changing.** In 2026 Parliament was roughly proportional only because both blocs overhung by similar amounts. That is proportionality by accident:
- **It is brittle.** It holds only while both sides game the rules about equally, and section 1 shows they can't: the major-party play grows with the electorates a party wins, and Te Pāti Māori's is capped.
- **It asks voters to vote for the rules.** To keep their side level, supporters are asked to tick a candidate or party they wouldn't otherwise choose, just so their bloc isn't outdone.

The transfer moves a voter's party vote only when that voter's own electorate vote has elected an MP their party vote doesn't pay for. Without it, everyone else pays: through a larger House, or through an arms race that stays level only while neither side gets ahead.

---

## 6. The debate

### 6.1 Alternatives

The debate after the 2026 election has produced plenty of proposals: [The Spinoff listed ten](https://thespinoff.co.nz/politics/19-11-2026/ten-ways-to-fix-mmp-explained), and 46 experts have called for a select committee inquiry. None reassigns votes. Each is a different answer to one question: **when a party wins an electorate seat its party vote doesn't cover, who pays for it?**

| Proposal | Who pays for the uncovered seat | On the 2026 official count |
|---|---|---|
| Current law | Every other voter, through a bigger House | 130 seats |
| More list seats (Spinoff Option 2) | The same, less often | Tested here (section 4) |
| Absorb within a fixed House (Option 1; the 2012 and 2023 reviews) | The other parties' list seats, mostly the other bloc's | 120 seats; the right goes from 50.0% to 50.8% of seats on 48.9% of the vote |
| Compensation seats (Option 3) | Every voter, through a much bigger House | About 142 seats if Te Pāti Māori's overhang is left alone; about 700 if it isn't |
| Party vote overrides electorate wins (Option 4; Germany since 2023) | The electorate winners, who aren't seated | 10 electorates without the MP they elected, 4 of them Māori electorates |
| One combined vote (Option 5) | Every voter, who loses the split ballot | A different ballot paper |
| Weighted voting in the House (Option 6) | No one in divisions; everyone through a bigger House | 130 seats, with unequal votes |
| **The Overhang Transfer** | **The voters whose ballots elected the uncovered MPs** | 121 seats; every electorate MP seated; about 204,000 votes' worth moved |

Apart from more list seats and the hard limit, these weren't simulated; the figures are seat arithmetic on the 2026 count.

**Absorbing the overhang within a fixed House** (Option 1) keeps the House at 120, but charges the parties that didn't create the overhang: in 2026 it would leave the right with 61 of 120 seats on 48.9% of the vote. It also leaves the payoff from splitting in place. Applied at 141 seats as a hard limit, it is affordable only with the transfer: without it, the bloc gap widens (1.33 → 1.65 points, against 1.19 with the transfer and a limit), some party loses two or more list seats in 91% of elections, and if gaming escalates the gap reaches 2.99 points, the worst of any option tested.

**Compensation seats** (Option 3; Germany 2013–2021) would take about 142 seats in 2026 to compensate National, and about 700 to compensate Te Pāti Māori too. Germany abandoned the rule after the Bundestag grew from a standard 598 seats to 736.

**Party vote overrides electorate wins** (Option 4; Germany's 2023 rule, upheld by its Constitutional Court in 2024) is the cleanest fix on paper, with the same bloc result as the transfer on 2026. But it would unseat 10 electorate MPs, including 4 of Te Pāti Māori's 5, two of whom won outright majorities: Debbie Ngarewa-Packer in Te Tai Hauāuru (54.5%) and Oriini Kaipara in Tāmaki Makaurau (52.5%). Removing majority-elected MPs from Māori electorates would be widely criticised as anti-Māori, with some justification, and we regard that as politically decisive. Exempting the Māori electorates would remove National's overhang and keep Te Pāti Māori's.

**One combined vote** (Option 5) ends split ballots for everyone, at every election, probably needs a referendum, and still leaves Te Pāti Māori about one seat over on its candidates' 2026 vote. The transfer is the same idea applied only where it's needed. **Weighted voting in the House** (Option 6) removes the overhang's effect on divisions but leaves the larger House and unequal MPs. Of the rest, ranked-choice electorates don't stop the split-list play, abolishing the Māori seats wouldn't touch National's overhang, and abolishing electorates ends overhang by ending local representation.

**Lowering the threshold** (the 2023 Review recommended 3.5%) addresses wasted votes, as the Backup Vote does, and complements any overhang rule. Comparing the two directly is the obvious next test for the Backup Vote.

### 6.2 Potential objections

**"This isn't new."** Agreed, in principle. Since 1956 German law has excluded the party votes of voters who elect an independent, to stop them gaining a "double vote weight", and the Constitutional Court upheld it in 1957 and 1988. The transfer extends that idea to overhang and counts the vote for the party the voter elected rather than discarding it. No published proposal of a ballot-level, overhang-only transfer was found (see the [review of prior art](literature_prior_art.md)).

**"Vote linkage has been gamed before."** Yes, but through a different kind of link. Italy's [*scorporo*](https://en.wikipedia.org/wiki/Scorporo) linked votes to declared lists and was defeated by decoy lists in 2001. The transfer follows each voter's own ballot, so a decoy gains nothing.

**"The party vote is the one that counts"** (compare Tom Peoples, ["In defence of MMP"](https://thespinoff.co.nz/politics/23-11-2026/in-defence-of-mmp), The Spinoff, 23 November). When the seat is covered by the party's own votes, nothing changes. The transfer bites only when a voter's electorate vote has created a seat their party vote doesn't pay for: at that point the voter is adding a seat to one party while funding another.

**"It made 2026 less proportional."** True on the raw index. 2026 was balanced; the transfer is insurance against the unbalanced election, and balanced elections are where it buys least (section 4).

**"You're giving my voters' votes to National."** A real weakness: the uniform fraction includes personal votes. The pivotal-ballot variant is the answer being tested.

**"It needs new counting machinery."** True. The official count would need the party-vote × candidate table for each electorate, currently published only after the count.

**"The models are yours."** Also true, which is why the main evidence for lopsided gaming (section 4.3) uses fixed ballots, with no behaviour model. The adaptation and escalation results rest on reasoned judgements, varied in strength but not observed. The code and data are published (Appendix A).

**"It's too complicated"** Voters ballot papers don't change. There's just an _occasional_ behind-the-scenes change to the way they're counted. That change does introduce complexity. It also reduces complexity by removing split vote gaming considerations that voters face under the current MMP system. That said, there are definitely less complicated systems--for example, moving to a single vote system==but those alternative systems mostly involve much bigger changes from the current system.

---

## 7. Conclusion

The Overhang Transfer is insurance, not a cure-all:
1. **When both sides game about equally**, as in the elections so far and in futures where both blocs keep splitting, it controls the size of the House but is not clearly fairer between the blocs, and on the votes as cast it is slightly less proportional.
2. **When one side games more than the other**, it keeps fairness between the blocs where it would otherwise be lost: in the most lopsided elections it cuts the gap between the blocs' seat and vote shares by more than a third, and if one bloc escalates it holds that gap at its usual level.
3. **Because gaming stops paying, parties no longer need to do it**, and elections can be contested on policy rather than on ballot-splitting strategy.

It works best with 20 more list seats, which do most of the work on overhang from plurality wins. The Backup Vote adds a separate gain in fairness between the blocs by rescuing wasted votes, and should be weighed against lowering the threshold. The costs are concrete: some split voters' votes counted partly for the party they elected locally, and partner parties losing seats in the first elections. Whether that is worth paying depends on how likely one-sided gaming is. 2026 suggests it is no longer hypothetical.

**Still to come.** The 2026 figures will be recalculated from the Electoral Commission's split-vote statistics, due by 18 December, and a narrower variant that moves only pivotal ballots is being tested.

---

## Appendix A. Method

### Common framework

- **Ballots, not just totals.** Every election, real or simulated, is held as a table of party vote × electorate candidate for each electorate.
- **Seat rules.** Sainte-Laguë allocation; a 5% threshold, waived for any party winning an electorate; qualification decided on raw party votes before anything is moved.
- **Base size.** 121 seats, so that 71 electorates sit with 50 list seats (120 for the real 2005–2023 elections), and 141 for the larger House.
- **The systems.** Every system was run on identical ballots: current MMP, the transfer (leftover grows or is absorbed), the transfer with the Backup Vote, all at 121 and 141 seats, and the Review's hard limit at 141. "The transfer" in the main text is the version in which leftover overhang grows the House; absorbing it at 121 seats widens the bloc gap beyond MMP's (2.07 against 1.70 points).

### Real elections

The 2005–2023 elections recounted at 120 seats from the Electoral Commission's split-vote tables (MMP → transfer):

| Year | Overhang | House | Voters counted differently | Bloc seat–vote gap, points | Raw Gallagher | Adjusted Gallagher |
|---|---|---|---|---|---|---|
| 2005 | Māori Party 1 | 121 → 120 | 0.9% | 0.05 → 0.40 | 1.18 → 1.29 | 0.22 → 0.26 |
| 2008 | Māori Party 2 | 122 → 120 | 1.4% | 3.62 → 3.73 | 3.94 → 4.03 | 0.34 → 0.13 |
| 2011 | Māori Party 1 | 121 → 120 | 0.6% | 0.17 → 0.56 | 2.38 → 2.32 | 0.45 → 0.53 |
| 2014 | United Future 1 | 121 → 120 | 0.6% | 0.35 → 0.75 | 3.76 → 3.68 | 0.40 → 0.52 |
| 2017 | none | 120 | 0 | 1.48 | 2.81 | 0.07 |
| 2020 | none | 120 | 0 | 0.21 | 4.22 | 0.11 |
| 2023 | Te Pāti Māori 2 | 122 → 120 | 1.4% | 1.25 → 0.34 | 2.82 → 2.96 | 0.26 → 0.37 |

Every overhang was fully covered and at most one party lost one seat. The differences are within a seat's rounding: one seat at 120 is 0.83 points of seat share.

**2026**, split votes estimated: House 130 → 121; 12.6% of voters counted differently; bloc gap 1.07 → 0.66 points; raw Gallagher 3.39 → 4.87; adjusted Gallagher 0.64 → 0.71 (approximate, because only the split ballots behind National's and Te Pāti Māori's winners are estimated). The bloc gap depends on how the 0.86% of votes for sub-threshold parties are assigned to blocs; split evenly here, it ranges from 0.64 to 1.50 under MMP, but the transfer narrows it by about 0.4 points under every allocation.

### The experiments

- **Experiment 1, a stress test.** 5,000 synthetic elections: 2–5 parties per bloc, blocs from 30:70 to 70:30, and strategic splitting from 0% to 100%. Ballots are fixed. See `experiment1_report.md`.
- **Experiment 2, New Zealand.** 5,000 synthetic elections, every parameter drawn from 2005–2023 (495 per-electorate split-vote tables), with voter behaviour fitted to each election's electorate results by approximate Bayesian computation. Ballots are fixed. See `report_experiment2.md`.
- **Experiment 3, adaptation.** 1,000 futures of five elections (2029–2041) from the 2026 result. Events outside strategy (swings, party drift, new parties) are shared across systems within a future. Voters' and parties' responses depend on what each system's last election taught them. They were reasoned through by hand for ten futures, encoded as rules, and run with each rule's strength drawn per future from a range; no drawn strength correlates with a future's bloc fairness beyond 0.10. The rules' form was not varied, and they were written by the same analyst who proposed the transfer. Two scenarios add escalation of the split-list strategy under current rules. See `report_experiment3.md`.
- **Paradox test.** 160,000 small perturbations of 2,000 elections from Experiments 1 and 2 (`paradox_summary.md`).

**Lopsidedness** (section 4.3) is computed for each Experiment 2 election from its ballots under current rules at 121 seats: each party's overhang is its electorates minus its Sainte-Laguë entitlement, summed by bloc, and the measure is the difference between the two blocs' totals. It is defined before any rule is applied, so it groups the same elections for every option. It was not used for Experiment 3, where each system's futures diverge and the groups would not line up.

Rates carry a 95% Monte Carlo margin, clustered by future in Experiment 3.

### Reproducibility

All the experimental code, inputs and summary results are public in the [project's GitHub repository](https://github.com/bjsmith/equalcount); the raw ballot states (`runs/<experiment>/records.jsonl.gz`) are attached to its latest release. Every measure is computed from those files by `measures.py`; full tables are in `runs/summary_measures.md`, generated by `analyse_measures.py`.

---

## Appendix B. The transfer, step by step

This is the calculation behind section 3.2, as coded in `mc_overhang.py` (`proposed_system`) and, for 2026, `model_2026.py`.

**Inputs.** Each party's raw party votes, and the number of electorates it won, *E*. For each party *P* that wins electorates, two counts from the split-vote tables, taken only from the electorates *P* won:

- **wasted votes**, *w*<sub>P</sub>: ballots with the electorate vote for *P*'s winning candidate and the party vote for a party below the threshold;
- **eligible split votes**, *s*<sub>P,q</sub>: ballots with the electorate vote for *P*'s winning candidate and the party vote for another qualifying party *q*. Their total over all *q* is *S*<sub>P</sub>.

Ballots behind losing candidates are never used.

1. **Apply the threshold.** A party qualifies with 5% of the party vote or one electorate, counted on raw votes. The list of qualifying parties is fixed before any vote moves.
2. **Check for overhang.** Allocate the House (*H* = 120, 121 or 141 seats) by Sainte-Laguë on raw votes. Party *P* overhangs if *E*<sub>P</sub> is more than its entitlement. If no party does, that is the result.
3. **Adjust the votes.** Using a share *u* of *P*'s wasted votes and a fraction *f* of its eligible split votes:
    - *P* gains *u* × *w*<sub>P</sub> + *f* × *S*<sub>P</sub>;
    - each other qualifying party *q* loses *f* × *s*<sub>P,q</sub>.

    *f* stays at 0 until *u* reaches 1, so wasted votes, which cost no other party anything, are used first. Every eligible ballot gives up the same fraction of its party vote, so each party loses in proportion to how many of its voters split this way.

4. **Find the smallest transfer that covers the overhang.** *P* is covered when its Sainte-Laguë entitlement on the adjusted votes reaches *E*<sub>P</sub>. Raise *u* from 0 to 1, then *f* from 0 to 1, and stop at the smallest value that covers it. This can be found by bisection, or directly with the closed-form catch-up formula in "Doing the calculation on paper" (`overhang-transfer-explainer.md`); both give the same answer. It can't be found while holding the other parties' votes fixed, because every vote moved is also taken from a rival: in 2026 that would have meant about 217,000 votes for National, where the transfer moves about 134,000.
5. **More than one overhanging party.** Each party's ballots are separate, but their transfers take votes from the same rival parties, and every party is ranked in one Sainte-Laguë allocation, so one party's transfer changes how much another needs. Each party's *f*, by bisection or the closed form, is therefore found with the other transfers as they stand, one party at a time, repeating until none changes. While a party is being solved, any other party that cannot be covered keeps its electorates and the rest share the remaining seats. In 2026 this matters: National's *f* is 0.56 without Te Pāti Māori's transfer and 0.45 with it, mainly because that transfer takes Green and Labour votes.
6. **If the overhang can't be covered.** If *u* = 1 and *f* = 1 still leave *P* short, all of its wasted and eligible split votes are moved and *P* keeps its electorates. In the version used in the main text the House grows by the remainder, as now. In the "absorbed" version the remainder comes out of the other parties' seats within *H*, as the Independent Electoral Review recommended.
7. **Allocate.** Allocate *H* seats by Sainte-Laguë on the adjusted votes. Each party gets the larger of that and its electorates.

**Worked example: 2026** (official count, split votes estimated). At 120 seats National's 40 electorates were 6 more than its entitlement of 34. All 3,073 wasted votes behind its winners were used (*u* = 1), which was not enough. The overhang was covered at *f* = 0.455 of its 288,861 eligible split votes:

| Party vote on the split ballot | Eligible split votes | Counted for National (× 0.455) |
|---|---|---|
| ACT | 165,528 | 75,237 |
| NZ First | 67,396 | 30,633 |
| Opportunity | 23,374 | 10,624 |
| Labour | 21,709 | 9,867 |
| Green | 10,623 | 4,828 |
| Te Pāti Māori | 231 | 105 |
| **Total** | **288,861** | **131,295** |

With the wasted votes, 134,368 votes' worth was counted for National (rows differ from the total by rounding). Te Pāti Māori won 5 electorates on an entitlement of 1. Moving every ballot behind its winners (*u* = 1, *f* = 1: 1,010 wasted votes and 72,385 split votes, mostly Green and Labour) still left it one seat short, so the House is 121.

---

## Appendix C. Measures

**Headline measures** (lower is better on every one). Blocs are left and right, with centrists counted with their likely ally and Opportunity with the left; votes for parties below the threshold count towards their bloc's total.

| Measure | Definition |
|---|---|
| House above base | Seats beyond 121 (or 141, or 120); median and maximum |
| Voters whose party vote counts differently | Share of all voters any part of whose party vote is counted for a party other than the one ticked |
| Bloc seat–vote gap | The difference, in percentage points, between a bloc's share of seats and its share of all party votes. With two blocs this is exactly the Gallagher index computed on blocs. Medians, unless "worst 10%": the mean over the worst tenth of elections |
| Raw Gallagher | Least-squares gap between seat shares and shares of all party votes as cast |
| Adjusted Gallagher | The one-share index with rescued voters (below) |

**The four Gallagher versions**, in increasing order of adjustment:

| Name | Compares seats with | Leans towards | Column in `measures.py` |
|---|---|---|---|
| Raw | All party votes, as cast | Current MMP | `gallagher_all` |
| Qualifying parties | Party votes for parties that won seats | MMP over the Backup Vote | `gallagher_qual` |
| One-share | Each qualifying voter counted once: through the party vote, or through the electorate vote if it elected an MP | The transfer | `os_D_win` |
| Adjusted (one-share + rescued voters) | As one-share, plus sub-threshold voters counted for their winning electorate candidate's party | The reforms, the Backup Vote slightly | `os_C_win` |

At 141 seats:

| Test | Option at 141 | Raw | Qualifying parties | One-share | Adjusted | Sainte-Laguë index |
|---|---|---|---|---|---|---|
| Exp 3 (adapt) | MMP | 3.84 | 3.23 | 0.88 | 0.92 | 26.2 |
| Exp 3 (adapt) | + transfer | 3.35 | 0.80 | 0.18 | 0.26 | 6.3 |
| Exp 3 (adapt) | + transfer and Backup Vote | 3.58 | 1.52 | 0.18 | 0.21 | 6.5 |
| Exp 2 (fixed) | MMP | 3.41 | 0.87 | 0.27 | 0.56 | 9.4 |
| Exp 2 (fixed) | + transfer | 3.50 | 0.93 | 0.26 | 0.55 | 9.5 |
| Exp 2 (fixed) | + transfer and Backup Vote | 3.70 | 1.70 | 0.55 | 0.58 | 9.6 |

**Reading the measures:**
- **The raw index has a floor.** It counts votes for parties below the threshold, which win no seats under any rule: with the transfer at 141, the qualifying-parties index is 0.80 but the raw index is 3.35.
- **The one-share indices are best cases, so they can reach zero.** A Gallagher index on fixed vote shares can't, because seats are whole numbers. The one-share indices pick, among all the ways of counting each voter once, the one that fits the seats best, and fractions of split ballots can absorb the rounding. A zero means "consistent with one share per voter", not "perfectly proportional". They also can't see a larger House, so they must be read alongside House size.
- **The bloc yardstick matters.** Counting sub-threshold votes in the bloc totals (the headline) favours the Backup Vote, which counts exactly those votes; counting only votes for parties in Parliament favours the transfer.
- **Why there is no wrong-winner rate.** The share of elections in which the bloc with fewer votes wins a majority was computed (`inversion_all` in `measures.py`; results in `runs/summary_measures.md`) but isn't reported. It is a threshold-crossing version of the bloc gap, so it says the same thing less steadily, and at these rates (3–7% of elections) the differences between options are mostly within the margin of error. It is also dominated by votes wasted below the threshold, which no overhang rule touches: pure PR with a 5% threshold produces about as many wrong winners as current MMP on the same ballots (5.3% against 5.7% in the simulated futures; 7.7% against 6.8% in typical elections).

How the measures were chosen is set out in `measures_deliberations_combined.md`.

---

## Appendix D. Glossary

**MMP (mixed-member proportional).** New Zealand's electoral system since 1996. Each voter casts a party vote and an electorate vote. Party votes decide each party's share of the seats; electorate votes elect local MPs, who count towards their party's share. List MPs fill the rest.
{: #gloss-mmp }

**Overhang.** When a party wins more electorates than its party vote entitles it to. Under current law the party keeps the extra seats and the House grows to fit them, so other parties keep their full share.
{: #gloss-overhang }

**Lopsided overhang.** When one bloc's overhang is larger than the other's under current rules, so the overhangs don't cancel out. Measured here as the difference, in seats, between the two blocs' overhangs.
{: #gloss-lopsided }

**House above base.** How many seats Parliament has beyond its intended size: 120 today, 121 in the simulations (71 electorates plus 50 list seats) or 141 with 20 more list seats.
{: #gloss-house }

**Split ballot.** A ballot whose two ticks go to different parties: an electorate vote for one party's candidate and a party vote for another. Often tactical; sometimes a personal vote for a popular MP.
{: #gloss-split }

**Split-list strategy.** A deliberate version of splitting: a bloc's main party wins electorates while its supporters give their party votes to a partner. The electorate seats become overhang, and the bloc gains seats beyond its share of the vote.
{: #gloss-splitlist }

**Threshold.** A party needs 5% of the party vote, or one electorate, to share in list seats. Party votes for parties below it elect no one.
{: #gloss-threshold }

**Plurality win.** Winning an electorate with the most votes but well short of half, usually against a divided opposition. Overhang from plurality wins has few split ballots behind it, so the transfer has little to work with.
{: #gloss-plurality }

**Gallagher index.** The standard measure of how far seat shares are from vote shares. Square each party's gap between its percentage of seats and its percentage of votes, add them up, halve the total and take the square root. 0 means seats match votes exactly, which whole seats almost never allow; New Zealand's elections since 2005 score about 1 to 4 on the version this report calls *raw*, which compares seats with all party votes as cast.
{: #gloss-gallagher }

**Adjusted Gallagher index.** A Gallagher index measured against what each voter would contribute if counted exactly once: through their party vote, or through their electorate vote if that vote elected an MP. Voters whose party vote is below the threshold are counted for their winning electorate candidate's party. It is adapted to the design of both MMP, which leaves sub-threshold votes out of the share-out of seats, and the transfer, which counts each voter once, so it measures each system against what it sets out to do. It is a best case over the ways of counting, so unlike the raw index it can reach zero. It leans towards the reforms and is always shown next to the raw index.
{: #gloss-adj }

**Bloc.** The group of parties that would govern together: left (Labour, Green, Te Pāti Māori; Opportunity in the simulations) or right (National, ACT, NZ First). The transfer itself doesn't use blocs; they are used only to measure who would govern.
{: #gloss-bloc }

**Bloc seat–vote gap.** The difference, in percentage points, between a bloc's share of seats and its share of party votes. A gap of 2 points means one bloc holds about 2.4 seats more than its vote share at 121 seats. With two blocs this equals the Gallagher index computed on blocs instead of parties.
{: #gloss-blocgap }

**Voters whose party vote counts differently.** The share of all voters any part of whose party vote is counted for a party other than the one they ticked. It counts a voter even when only a fraction of their vote is moved, so it overstates the votes' worth actually moved.
{: #gloss-touched }

**Backup Vote.** An extension of the transfer: at every election, a party vote for a party below the threshold is counted for the voter's electorate candidate's party, if that party is in Parliament.
{: #gloss-bv }

**Fixed ballots.** Tests in which voters cast the same ballots whatever the rules: the real elections from 2005 to 2026, and Experiments 1 and 2. They show what each rule does to a given set of votes, but not how voters would respond to it.
{: #gloss-fixed }

**Monotonicity paradox.** A party gains party votes and ends up with fewer seats. It can happen under the transfer because extra votes can change how much overhang has to be covered.
{: #gloss-paradox }

---

## Appendix E. Sources

| Source | Contents |
|---|---|
| `overhang-transfer-explainer.md` | Plain-language explainer of the transfer, with a made-up worked example, 2023 in full and 2026 in summary |
| `experiment1_report.md`, `report_experiment2.md`, `report_experiment3.md` | The three experiments in full |
| [Prior art](literature_prior_art.md) | Germany's independents rule, vote linkage, the 2012 and 2023 reviews, the 2026 debate |
| `runs/summary_measures.md` | Every measure, for every system and experiment, from the stored raw results |
| `measures.py`, `analyse_measures.py` | Shared measures and comparator rules; the summary tables |
| `measures_deliberations_combined.md` | How the measures were chosen |
| `paradox_summary.md` | Monotonicity test |
| `results_2026.json` | 2026 official result and transfer estimate (split votes estimated) |
| The Spinoff, ["Ten ways to fix MMP, explained"](https://thespinoff.co.nz/politics/19-11-2026/ten-ways-to-fix-mmp-explained) (19 November 2026) and ["In defence of MMP"](https://thespinoff.co.nz/politics/23-11-2026/in-defence-of-mmp) (23 November 2026) | The current debate |
| Independent Electoral Review, Final Report (2023), paras. 4.88–4.111, Recommendations R9–R10 | The absorption rule; the 60:40 ratio of electorate to list seats |
| Royal Commission on the Electoral System, Report (1986), pp. 126–127 | An ideal House of about 140 seats |
