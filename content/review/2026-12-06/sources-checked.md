# Sources checked — review folder 2026-12-06 (evening draft run, December 5, 2026)

All pages below were read during this run (WebFetch; some served from the tool's stored copies dated November 24 – December 5, 2026). "Date modified" is the date shown on the official page. The morning run must re-open each page before publishing.

## News article: tfsa-withdrawal-before-december-31-room-back-2027-december-2026

| Fact in article | Official URL | Date modified | Supporting wording |
|---|---|---|---|
| Withdrawals are added back to room only on January 1 of the next calendar year, not in the year withdrawn | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/withdraw.html | 2026-02-20 | amount "will only be added back as available contribution room on January 1 of the next calendar year" |
| Same: withdrawals added back the next calendar year | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/contributing/before.html | 2026-02-20 | withdrawals "will be added back as available contribution room" the following year |
| Room = dollar limit + unused room from earlier years + withdrawals from the previous year | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/contributing/calculate-room.html | 2026-02-20 | Formula lists "The TFSA dollar limit of the current calendar year", "Any unused contribution room from previous years", "Any withdrawals made the previous year" |
| 2026 limit $7,000; 2027 limit $7,500 | https://www.canada.ca/en/revenue-agency/services/tax/individuals/frequently-asked-questions-individuals/adjustment-personal-income-tax-benefit-amounts.html | 2026-11-26 | Table "Annual TFSA dollar limit": 2027 $7,500, 2026 $7,000. (before.html and calculate-room.html show $7,000 for 2026 and have no 2027 row yet: no conflict) |
| Interest, dividends and gains generally tax-free, even when withdrawn | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/what.html | 2026-09-17 | income "are generally tax-free" … "even when you make a withdrawal" |
| Re-contributing the same year without room is an over-contribution; tax 1% per month while excess stays; withdraw the full excess as soon as possible | withdraw.html (above); https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/owing-tax/excess.html | 2026-02-20; 2025-10-14 | excess "taxable at a rate of 1% per month"; "withdraw the full amount of the excess as soon as possible" |
| Direct transfer does not affect room; withdrawing and re-depositing yourself is not a direct transfer and may have serious tax consequences | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/transfers.html | 2026-09-17 | "the funds you move will not affect your TFSA contribution room"; "it may have serious tax consequences" |
| CRA account room is updated once a year in spring; use your own records | calculate-room.html | 2026-02-20 | "Use your own financial records to calculate your available contribution room, not the information in your CRA account." |
| Worked examples (Aman $4,000: $11,500 vs $7,500; $3,000 excess ≈ $30/month) | Computed with Python from the rules above | — | Illustrations, labelled "for example" |

Advice lines not presented as official facts: ask your institution how long a withdrawal takes; keep statements.

## Guide: paying-down-debt-credit-cards-lines-of-credit-consumer-proposals

Drafted by a research subagent; key facts re-checked by me in this run (marked ✔). Full table from the subagent follows below.

| Fact | Official URL | Date modified | Re-checked |
|---|---|---|---|
| Example rates 19% purchases / 22% cash advances; minimum 21-day grace period at federally regulated institutions; no grace period on cash advances | https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/credit-card-work.html | 2025-10-15 | ✔ |
| Minimum payment usually higher of $10 or 3%, or $10 plus interest and fees; statements must show time to pay off with minimums; $2,000 at 18%: $60/month → 3 y 11 m, $793 interest; $160 → 1 y 2 m, $231; late payment risks (rate increase, promo rate lost, credit score) | https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/pay-off-credit-card.html | 2025-10-15 | ✔ |
| List debts; past-due first; highest interest first saves interest; smallest balance first "may cost you more over time"; longer schedule = more interest | https://www.canada.ca/en/financial-consumer-agency/services/debt/paying-debt.html | 2025-10-14 | ✔ |
| Balance transfers: lower or 0% intro rate usually 6-18 months, usually a fee, pay off before promo ends; consolidation risks (longer term costs more, habits create new debt) | https://www.canada.ca/en/financial-consumer-agency/services/debt/debt-consolidation.html | 2025-10-14 | ✔ |
| Consumer proposal: total debts ≤ $250,000 excluding mortgage on principal residence; max 5 years; creditors 45 days; meeting if 25% of claims request; simple majority by value; deemed accepted; two counselling sessions; 3 missed payments → annulled; lawsuits and wage garnishment stopped; released from debts if terms met | https://ised-isde.canada.ca/site/office-superintendent-bankruptcy/en/you-owe-money/you-owe-money-consumer-proposals | 2015-03-23 | ✔ |
| $250,000 limit (also) | https://ised-isde.canada.ca/site/office-superintendent-bankruptcy/en/node/1887 and BIA s. 66.11 https://laws-lois.justice.gc.ca/eng/acts/b-3/section-66.11.html | 2019-05-05; current to 2026-11-12 | ✔ (node/1887) |
| Comparison table: DMP 1-5 years, 2 years on credit report, fees not regulated; proposal up to 5 years, Equifax 3 yrs after completion, TransUnion 3 yrs after completion or 6 yrs after signing whichever sooner, fees regulated by BIA; first bankruptcy 9 or 21 months, 6 or 7 years after discharge by province, fees regulated | https://ised-isde.canada.ca/site/office-superintendent-bankruptcy/node/2516 | 2026-11-02 | ✔ |
| Worked example $5,000 at 19%: $150/month ≈ 48 months, $2,164.50 interest; $300/month 20 months, $851.41 | Computed with Python (code below) | — | illustration |

Official pages disagreeing: none found (2015 OSB consumer-proposal page and 2026 comparison page agree on the 5-year maximum).

## Instagram (guide)
$250,000 consumer-proposal debt limit, mortgage on main home not counted; only a Licensed Insolvency Trustee can file — OSB consumer proposals page (2015-03-23) ✔, node/1887 ✔, comparison page ✔. Caption "paying more than the minimum saves interest" — FCAC pay-off page ✔.

## Left out because it couldn't be confirmed today
- News: Statistics Canada's Labour Force Survey for November 2026 (released December 4, 2026). News reports say unemployment fell to 6.4%, but the official Statistics Canada release page could not be opened in this run, so no jobs article was drafted.
- News: Bank of Canada's next rate announcement (December 9, 2026, confirmed on bankofcanada.ca) — not used; no decision yet, and we don't predict.
- Guide: see the subagent's list below (personal-loan interest non-deductibility wording, trustee fee amounts, which debts survive, FCAC payment calculator).

---

## Subagent's full fact table (guide)

# Sources checked: paying-down-debt-credit-cards-lines-of-credit-consumer-proposals

Checked December 5, 2026 (for publication December 6, 2026). All pages read with WebFetch in this session.
Note: the fetch tool served several pages from its stored copies (retrieval stamps between November 4 and December 5, 2026, noted below). Direct download (curl) to canada.ca was blocked by the network proxy, so the morning run should re-open each page and confirm "Date modified" has not changed.

| Fact in guide | Official URL | Date modified | Wording on the page that supports it |
|---|---|---|---|
| Interest charged if card not paid in full by due date; keeps adding until paid | https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/credit-card-work.html | 2025-10-15 (copy 2026-12-03) | "You'll pay interest if you don't pay your credit card balance in full by the due date." |
| Example rates 19% purchases, 22% cash advances | same | 2025-10-15 | Page gives 19% on regular purchases and 22% on cash advances as an example |
| Minimum 21-day grace period at federally regulated institutions; none for cash advances; interest from date of advance | same | 2025-10-15 | "must provide a minimum 21-day grace period"; no grace period on cash advances |
| Missed minimum payment can raise rate | same | 2025-10-15 | "If you don't make your required minimum monthly payments by the due date, your interest rate may increase." |
| Minimum payment: higher of ~$10 or ~3% of balance, or $10 plus interest and fees | https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/pay-off-credit-card.html | 2025-10-15 (copy 2026-12-05) | Two methods: flat amount usually $10 plus interest and fees, or higher of $10 or typically 3% |
| Statement must show minimum-only payoff time | same | 2025-10-15 | Federally regulated issuers must show how long paying only the minimum takes |
| FCAC example $2,000 at 18%: $60/month = 3 yr 11 mo, $793 interest; $160/month = 1 yr 2 mo, $231 | same | 2025-10-15 | Table 1 on the page |
| Late payments can end promotional rate, hurt credit score | same | 2025-10-15 | Late or missed payments can raise rate, hurt score, end promotional rate |
| Pay in full = no interest on purchases; otherwise interest from purchase date | same + credit-card-work | 2025-10-15 | interest otherwise accrues from the purchase date |
| Line of credit: borrow up to limit, interest only on what you use, usually variable | https://www.canada.ca/en/financial-consumer-agency/services/loans/loans-lines-credit.html | 2025-10-14 (copy 2026-12-02) | "lets you borrow money up to a pre-set limit"; rate usually variable |
| Minimum often equals interest; paying only interest never pays off debt | same | 2025-10-14 | "paying only the interest means that you'll never pay off the debt that you owe" |
| Secured = collateral (e.g. home), lower rate, lender may take asset; unsecured = none | same | 2025-10-14 | "With a secured line of credit, you use an asset as collateral." |
| List debts with balance, minimum, rate; include loans, lines, cards, unpaid bills | https://www.canada.ca/en/financial-consumer-agency/services/debt/paying-debt.html | 2025-10-14 (copy 2026-12-03) | List each debt: total owed, minimum monthly payment, interest rate |
| Past-due accounts first; stops extra charges | same | 2025-10-14 | "Paying them off quickly may prevent extra charges from accumulating." |
| Highest rate first cuts total interest; smallest balance first may cost more; keep all minimums | same | 2025-10-14 | "This strategy may cost you more over time." / "continue making the minimum payments on all your debts" |
| Lenders may offer lower rate or longer term (smaller payments, more interest) | same | 2025-10-14 | Creditors may offer lower rate or longer repayment period, which increases interest |
| Debt consolidation definition and risks (longer term = more interest; habits build new debt) | https://www.canada.ca/en/financial-consumer-agency/services/debt/debt-consolidation.html | 2025-10-14 (copy 2026-12-04) | Lower rate may extend repayment period so you pay more interest; same habits may build more debt |
| Balance transfers: low/0% intro, usually 6-18 months, transfer fee, pay off before promo ends | same | 2025-10-14 | intro rate "usually lasting 6 to 18 months"; transfer fee; paying off before promotion ends saves interest |
| Talking to a credit counsellor doesn't affect score; reputable agencies don't charge first meeting | https://www.canada.ca/en/financial-consumer-agency/services/debt/debt-help.html | 2025-10-14 (copy 2026-12-04) | "Simply talking to them won't affect your credit score." |
| Debt management plan: one payment, interest may be reduced/eliminated, usually repay 100% | same | 2025-10-14 | "You'll usually have to repay 100% of your debts." |
| Consumer proposal: debts up to $250,000 excluding mortgage on principal residence | https://ised-isde.canada.ca/site/office-superintendent-bankruptcy/en/you-owe-money/you-owe-money-consumer-proposals ; confirmed by https://laws-lois.justice.gc.ca/eng/acts/b-3/section-66.11.html and https://ised-isde.canada.ca/site/office-superintendent-bankruptcy/en/node/1887 | OSB 2015-03-23 (copy 2026-12-04); BIA current to 2026-11-12, no pending amendments listed; node/1887 2019-05-05 | "total debts do not exceed $250,000"; BIA: "excluding any debts secured by the individual's principal residence, are not more than $250,000" |
| Proposal max 5 years | OSB consumer proposals page; also node/2516 | 2015-03-23; 2026-11-02 | "The term of a consumer proposal cannot exceed five years." |
| Filing stops lawsuits and wage garnishment; released from debts if terms met | OSB consumer proposals page | 2015-03-23 | Wage garnishment and lawsuits are stopped; legally released from debts in the proposal |
| Creditors 45 days; meeting only if 25% request; simple majority by dollar value; deemed accepted | same | 2015-03-23 | 45 days; 25% of proven claims; 50% plus 1 by value |
| Two counselling sessions; 3 missed monthly payments = annulled | same | 2015-03-23 | "the proposal will be deemed annulled" |
| Repay part of what you owe (a percentage) | https://ised-isde.canada.ca/site/office-superintendent-bankruptcy/node/2516 | 2026-11-02 | Proposal repays a percentage of the debt based on LIT assessment and creditor acceptance |
| Bankruptcy: assets (except exempt) to LIT, sold; released from most debts | https://ised-isde.canada.ca/site/office-superintendent-bankruptcy/en/node/1887 | 2019-05-05 (copy 2026-11-27) | "sign over all of your assets" except exempt; released from most debts |
| Only LIT can file proposal/bankruptcy; licensed by OSB; fees regulated; first meeting often free | node/1887; https://ised-isde.canada.ca/site/office-superintendent-bankruptcy/en/you-owe-money/what-licensed-insolvency-trustee ; node/2516; FCAC alert | 2019-05-05; 2016-06-05; 2026-11-02; 2025-10-14 | Fees "are regulated by the federal government"; typically "do not charge for the first consultation" |
| Comparison table (DMP 1-5 yrs, 2 yrs on report, fees not regulated; proposal Equifax 3 yrs after / TransUnion 3 yrs after or 6 yrs after signing; bankruptcy 9 or 21 months, 6 or 7 years after discharge depending on province; times assume no opposition) | node/2516 | 2026-11-02 | Table on page |
| Scams: unlicensed advisors charge upfront fees, tell you to stop paying creditors | https://www.canada.ca/en/innovation-science-economic-development/news/2023/11/struggling-with-debt-beware-of-debt-relief-scams.html | modified 2025-11-10 (copy 2026-11-04) | Red flags: upfront fees; advising you to stop paying creditors |
| Quote: "Are you a licensed insolvency trustee?" | https://www.canada.ca/en/financial-consumer-agency/services/debt/debt-help/alert-debt-credit-repair.html | 2025-10-14 (copy 2026-11-19) | Exact question on the page (the guide's one quotation) |
| Business interest deductible with limits | https://www.canada.ca/en/revenue-agency/services/tax/businesses/small-businesses-self-employed-income/business-income-tax-reporting/business-expenses/types-operating-expenses.html | 2026-08-17 | "You can deduct the interest you pay on the money you borrow to run your business. However, there are some limits." |
| Line 22100: most interest on money borrowed to earn investment income; not for RRSP/TFSA/FHSA | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-22100-carrying-charges-interest-expenses.html | 2026-01-20 | "most interest you paid on money you borrowed and used to try to earn investment income" |

Also read (used as supporting source in the sources list): FCAC "Using a debt settlement company" https://www.canada.ca/en/financial-consumer-agency/services/debt/debt-settlement-company.html (2026-07-14): only an LIT may offer proposals/bankruptcy; OSB "Options you can trust" https://ised-isde.canada.ca/site/office-superintendent-bankruptcy/en/options-you-can-trust-help-you-your-debt (2026-11-16).

Conflicts between official pages: none found. The older OSB consumer-proposal page (2015) says a proposal stays on your credit report "for its term plus a few years, depending on your province"; the newer comparison page (2026-11-02) gives the specific Equifax/TransUnion periods. These are consistent; the guide uses the newer, specific wording.

## Left out because it couldn't be confirmed (or on purpose)
- That interest on personal (non-business, non-investment) borrowing is not deductible: the CRA line 22100 page doesn't say this in so many words, so the guide only states what is deductible and the RRSP/TFSA/FHSA exclusion.
- ISED news release "Let's talk money: Get debt help you can trust" (November 2026): fetch was blocked (permission request timed out), so nothing from it is used.
- FCAC Credit Card Payment Calculator link: not opened this session, so not linked.
- Exact LIT fee amounts: no official page read gives amounts.
- Quebec 5% minimum payment (since August 1, 2025): true per FCAC but not relevant to B.C. readers.
- Which debts survive bankruptcy or a proposal (e.g. student loans, support): no page read lists them.
- Second bankruptcy durations (24/36 months, 14 years on credit report): left out for brevity (on node/2516).
- Debt-settlement fees and risks beyond the scam callout: kept short to stay within the word limits.

## Worked example (Python)
```python
# Illustration: $5,000 credit card balance, 19% a year, interest added monthly (19%/12),
# no new purchases, no fees, fixed payment at the end of each month.
def payoff(balance, annual_rate, payment):
    r = annual_rate / 12
    months, interest = 0, 0.0
    while balance > 0.005:
        i = balance * r
        interest += i
        balance += i
        pay = min(payment, balance)
        balance -= pay
        months += 1
    return months, round(interest, 2)

for p in (150, 300):
    m, i = payoff(5000, 0.19, p)
    print(f"${p}/month: {m} months ({m//12} years {m%12} months), interest ${i:,.2f}, total paid ${5000+i:,.2f}")
print("first month interest:", round(5000*0.19/12, 2))
```
Output:
```
$150/month: 48 months (4 years 0 months), interest $2,164.50, total paid $7,164.50
$300/month: 20 months (1 years 8 months), interest $851.41, total paid $5,851.41
first month interest: 79.17
```
Guide rounds to: $150/month about 4 years and about $2,160 interest; $300/month 20 months and about $850 interest; saving about $1,300 and over 2 years (28 months).
