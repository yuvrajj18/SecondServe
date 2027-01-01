# Second Serve | Will smaller first servings lower the mess bill?

[Open the live dashboard](https://yuvrajj18.github.io/SecondServe/) · [Read the decision brief](SecondServe-Brief.pdf)

Independent student case. No relationship with a consulting firm or campus administration is implied. All 28 demo records are synthetic. The simulation deliberately builds in lower plate returns, increased kitchen leftovers and extra labour. It demonstrates a decision process, not actual impact.

## Start here

1. Read SecondServe-Brief.pdf for the decision and study design.
2. Open index.html locally in a modern browser. No login, backend or internet connection is needed. Move purchasing realisation from 80% to 30%. Notice that the decision changes even though the physical waste estimate stays constant.
3. Ask the dining team for approval before running the pilot. Keep the original field_plan.csv untouched. Make a copy, fill it and save as a comma-separated CSV. Do not change the first three columns or add rows. Load the completed copy into the dashboard. The browser does not store imports. Save a printed brief and retain your local file.
4. Independently verify the paired comparisons using Python 3.10 or newer. Run `python3 case.py demo.csv` or substitute a completed CSV. The output columns are metric, usual, choice, usual minus choice, lower and upper bounds. Running without an argument regenerates demo.csv and field_plan.csv, overwriting those templates. Never use their names for your original observations. The HTML contains a frozen copy of the example. Load a new CSV to analyse changed records.

## A short request for the mess manager

“Hi, I’m Yuvraj, a Thapar student studying food waste in hostel dining. Could I have 15 minutes to understand how you plan the final lunch batch and what happens to unserved food? I’d like to propose a small trial with your approval. It would keep full portions available and use aggregate counts only. I can share a one-page result with the committee.”

Ask who pays for each ingredient, when orders can change, how leftovers are recorded, whether queues can be observed, and who can halt the trial. Start with a measurement rehearsal. If you cannot obtain cost data, report waste separately and leave financial impact unverified. Do not enter guessed prices as field observations.

## Data dictionary

| Column | Rule |
|---|---|
| pair, day, arm | Preset matched menu pair, day index and assigned service. Start on any weekday. Use the same menu seven days later. |
| diners | Positive whole count of unique diners served, excluding repeat visits for seconds. |
| plate_kg | Edible food discarded from plates, net of bin weight. |
| unserved_kg | Edible cooked food discarded without serving. Exclude scraps and any retained food. |
| ingredients_inr | Positive rupee value of ingredients consumed at constant prices, net of store returns. |
| extra_inr | Incremental labour, utilities and other operating cost for that lunch. Exclude setup. |
| unfilled | Number of meal or refill requests that could not be met. |
| wait_min | Mean minutes from queue entry to first serving, ten evenly spaced observations. |

Use plain decimal numbers, no thousands separators. Do not include names. Keep a separate dated log of exceptional events, unmet requests and student comments. Restrict access to any sensitive commercial records. The paired design balances which arm comes first across 14 pairs. Exact menus and comparable conditions must be verified by the observer.

## Calculation and limits

Each lunch is normalised per diner before taking unweighted paired differences. Plate and unserved kg are multiplied by 1,000 to get grams. Positive waste reduction = usual minus choice. Let G be the mean ingredient reduction and E the mean increase in extra costs, in rupees per diner. Let V be annual lunch volume and F be setup cost.

- Net year one = V × (r × G − E) − F. For nonpositive G the tool uses r = 1 to recognise the full increase.
- If G is positive, break-even realisation = (F / V + E) / G, floored at zero. A value over 100% indicates the case cannot break even under these assumptions.
- The paired interval is mean ± 2.16037 × sample standard deviation / √14. Operating costs and ingredient differences are paired before estimating uncertainty. For annual values multiply the endpoints by V and subtract F.
- Average effects weight each menu pair equally. Annualisation assumes this menu mix, attendance and fixed unit prices. A 95% interval for a single metric does not guarantee the whole rollout is safe. Meal counts, prices, holidays and behaviour may shift. Repeated staff and weekdays can create dependence. The intervention combines two changes, so the result cannot isolate either component.
- Confirm the share of savings retained by the college versus the contractor. A decline in inventory usage alone does not establish lower cash payments. Validate with comparable invoices and stock changes.

## Interview preparation

**What was the insight?** A 10.28 g drop in plate waste corresponded to only a 5.31 g net reduction in the simulation. Ignoring unserved food nearly doubles the estimated effect.

**What would change your recommendation?** A supplier minimum, rising queue time, any unmet meal request, or insufficient evidence that reduced ingredient use reaches purchasing. Test a second hall before committing to a campus rollout.

**What have you actually done?** Distinguish design, simulation, approval, trial and measured savings. Claim only completed stages. Explain the assumptions and reproduce the arithmetic yourself. Keep field data private unless authorised for publication.

**Portfolio line after you reproduce the analysis**

Designed a 28-lunch matched pilot and interactive cost model for hostel dining, comparing food waste, procurement savings and service quality across 14 simulated menu pairs.

## Evidence

[Amrita Vishwa Vidyapeetham, Campus Food Waste Tracking, sections 3–4](https://webfiles.amrita.edu/2025/10/campus-food-waste-tracking-at-amrita-vishwa-vidyapeetham.pdf) provides external context. The published totals were not used to generate the example or infer local demand. All prices, effects, scenario settings and decision thresholds are illustrative.
