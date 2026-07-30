# Business Answers

Candidate name:
Date:

---


# Business Answers

## Q1. Which category or region has the worst SLA breach rate, and what's driving it?


**Answer:**

From my analysis, `Account Access` has the highest SLA breach rate at `66.98%`. This means these tickets are taking longer than the expected time to resolve compared to other categories.

In the regional analysis, `South` has the highest SLA breach rate at `66.46%`, followed closely by `West` at `66.43%`.

One possible reason is that account access issues may need extra verification or help from other teams, which can increase the resolution time. The higher SLA breach rate in the South region may be due to a higher workload or delays in resolving tickets. To reduce SLA breaches, the company can assign experienced agents, improve the support process, and regularly monitor SLA performance.

**How you checked it (query/method):**

1. Converted the `sla_breached` column from Yes/No to 1/0.
2. Grouped the data by `category` and `region`.
3. Calculated the average SLA breach rate using `groupby()` and `mean()`.
4. Compared the results to identify the category and region with the highest SLA breach rate.

---

## Q2. Is there a relationship between priority and resolution time? Which agent(s) deviate, and by how much?

**Answer:**

From my analysis, there is a clear relationship between priority and resolution time. Higher priority tickets are resolved much faster than lower priority tickets.

I also found that `AGENT_07` has the highest deviation from the average resolution time. For **Low** priority tickets, the average resolution time is `922.75 hours`, which is `782.25 hours` higher than the expected average. The same agent also took much longer than expected for `Medium`, `High`, and `Critical` priority tickets.
 This could mean that AGENT_07 handled more difficult cases or may need additional support or training. The company should review the agent's workload and investigate the reason for these longer resolution times.
**How you checked it (query/method):**
1. Grouped the tickets by `priority` and calculated the average resolution time.
2. Grouped the tickets by `agent_id` and `priority`.
3. Compared each agent's average resolution time with the average resolution time for that priority.
4. Calculated the deviation to find agents who took much longer or shorter than expected.

---
## Q3. Which customer(s) show frequent reopened tickets or low CSAT scores? Agent-driven, category-driven, or something else?

**Answer:** 
From my analysis, `CUST_084` has the highest number of reopened tickets (9), followed by `CUST_133` with `8` reopened tickets. This shows that these customers faced repeated issues even after their tickets were marked as resolved.

For customer satisfaction, `CUST_037` has the lowest average CSAT score of `3.40`, followed by `CUST_089` with `3.45`.

These results suggest that repeated ticket reopening and low CSAT scores may be caused by unresolved issues, delays in resolution, or the quality of support provided. The company should review these tickets to understand the root cause and improve customer support.

**How you checked it (query/method):**
1. Filtered the tickets with the status `Reopened`.
2. Grouped the data by `customer_id` and counted the number of reopened tickets.
3. Calculated the average CSAT score for each customer using `groupby()` and `mean()`.
4. Compared the results to identify customers with frequent reopened tickets or low satisfaction scores.

---

## Q4. What data quality issues did you find, and how did you handle them?

**Answer:**
During data cleaning, I found `15 duplicate rows`, so I removed them using `drop_duplicates()`.

I also found `88 records with negative resolution times`, which are not valid, so I removed those records.

There were missing values in `resolved_date`, `resolution_time_hours`, and `csat_score`. I kept these missing values because they mainly belonged to tickets that were still open or not yet resolved.

Finally, I converted the `created_date` and `resolved_date` columns into datetime format so they could be used correctly for analysis.

**How you checked it (query/method):**
1. Checked the dataset using `info()`, `isnull().sum()`, and `duplicated()`.
2. Removed duplicate rows using `drop_duplicates()`.
3. Converted the date columns to datetime format.
4. Checked for negative values in `resolution_time_hours` and removed invalid records.
5. Kept missing values for unresolved tickets because they are expected.
---
## Q5. If you could track exactly one metric weekly to catch support problems early, what would it be and why?

**Answer:**
I would track the `weekly SLA breach rate`. This metric shows how many tickets are not being resolved within the expected time.

If the SLA breach rate starts increasing, it can be an early sign of problems such as a high workload, delays in resolving tickets, or not having enough support agents. By tracking this metric every week, the company can identify problems early and take action before customer satisfaction is affected.



## Anything else you'd flag if this were a real dataset at FreightFox?
Yes. I would also look at the reason behind frequent reopened tickets, especially for customers who reopened multiple tickets. I would also review the performance of agents with unusually high resolution times and investigate categories with high SLA breach rates, such as `Account Access`, to understand the root cause and improve the support process.
-----