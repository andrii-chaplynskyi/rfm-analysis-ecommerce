# RFM Customer Segmentation for E-commerce

## Project Goal
Segment customers using RFM analysis (Recency, Frequency, Monetary) to identify valuable clients and improve retention strategies.

## Dataset
- 200 transactions
- 10 unique customers
- 6-month period
- Fields: customer_id, transaction_date, revenue

## Methodology
1. **Recency** — days since last purchase
2. **Frequency** — number of purchases
3. **Monetary** — total revenue per customer

Each metric scored from 1 to 4:
- R: 4 (recent) — 1 (long ago)
- F: 4 (frequent) — 1 (rare)
- M: 4 (high spender) — 1 (low spender)

## Results

| Segment   | Customers | Revenue | % of Revenue |
|-----------|-----------|---------|---------------|
| VIP       | 2         | 66,000  | 23%           |
| Regular   | 4         | 118,500 | 42%           |
| At Risk   | 4         | 98,000  | 35%           |
| Lost      | 0         | 0       | 0%            |

## Business Recommendations
- **VIP** → personal manager, exclusive offers
- **Regular** → loyalty program, bonus points
- **At Risk** → re-engagement emails, promo codes
- **Lost** → no budget allocation

## Tools Used
- Python 3.10+
- pandas
- matplotlib

## How to Run
```bash
pip install -r requirements.txt
python rfm_analysis.py

## Author
Andrii Chaplynskyi

## Date
June 2025