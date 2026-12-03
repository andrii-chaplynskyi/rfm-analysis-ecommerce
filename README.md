# RFM Customer Segmentation for E-commerce (Python)

**Stack:** Python · pandas · Matplotlib · RFM analysis · customer segmentation

## 1. Business Problem & Objective
Which customers are the most valuable, which are at risk of churning, and how should retention budget be split between them?

This project scores every customer on **Recency**, **Frequency** and **Monetary** value, combines the scores into four segments (**VIP**, **Regular**, **At Risk**, **Lost**) and measures each segment's share of revenue.

## 2. Dataset & Scope
- **File:** `data/transactions.csv` (synthetic training dataset generated with a fixed random seed).
- **Size:** `200` transactions from `10` unique customers.
- **Period:** `2024-01-01` to `2024-07-18`.
- **Fields:** `customer_id`, `transaction_date`, `revenue`.
- **Grain:** `1` row = `1` transaction.

## 3. Methodology (`rfm_analysis.py`)
1. **Reference date:** the day after the last transaction in the dataset.
2. **RFM metrics per customer:**
   - `recency`: days between the last purchase and the reference date.
   - `frequency`: number of transactions.
   - `monetary`: total revenue.
3. **Scoring:** each metric is split into quartiles with `pd.qcut` and scored from `1` to `4` (`4` = most recent / most frequent / highest spend).
4. **Total score:** `rfm_score = r_score + f_score + m_score` (range `3`–`12`).
5. **Segmentation:** `3` = Lost, `4–6` = At Risk, `7–9` = Regular, `10–12` = VIP.
6. **Visualization:** customer count per segment exported to `images/segment_distribution.png`.

## 4. Key Findings
![Customer Distribution by RFM Segment](images/segment_distribution.png)

| Segment | Customers | Revenue | Share of Revenue |
| :--- | ---: | ---: | ---: |
| VIP | 2 | 66,000 | 23.4% |
| Regular | 4 | 118,500 | 41.9% |
| At Risk | 4 | 98,000 | 34.7% |
| Lost | 0 | 0 | 0.0% |

- **Revenue at risk is significant:** the **At Risk** segment holds **34.7%** of total revenue (`98,000` of `282,500`). Winning those customers back matters more than acquiring new ones.
- **Regular customers are the revenue core:** **4** customers generate **41.9%** of revenue.
- **VIP is small but concentrated:** **2** customers generate **23.4%** of revenue.
- **No Lost customers** under the current thresholds.

## 5. Recommendations & Business Impact
- **VIP:** personal account manager, early access and exclusive offers to protect retention.
- **Regular:** loyalty programme and bonus points to move customers up to VIP.
- **At Risk:** re-engagement emails and time-limited promo codes; track win-back rate.
- **Lost:** minimal budget; only low-cost automated reactivation.

## 6. Caveats & Limitations
- **Synthetic, very small sample:** `10` customers make quartile scoring coarse. The project demonstrates the method, not real business magnitudes.
- **Equal weights:** R, F and M are summed with equal weight; real projects often weight them by business priority.
- **Descriptive only:** RFM describes past behaviour and does not predict churn or customer lifetime value.

## 7. Repository Structure
- `rfm_analysis.py`: RFM calculation, scoring, segmentation and chart.
- `data/transactions.csv`: input transaction data.
- `images/segment_distribution.png`: segment distribution chart.
- `requirements.txt`: Python dependencies.

## 8. How to Run
```bash
pip install -r requirements.txt
python rfm_analysis.py
```

## Author
**Andrii Chaplynskyi**, Data Analyst · [GitHub](https://github.com/andrii-chaplynskyi) · [LinkedIn](https://www.linkedin.com/in/andrii-chaplynskyi)
