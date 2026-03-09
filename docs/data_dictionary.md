# Data Dictionary

## fct_kpis
| Column | Type | Description |
|--------|------|-------------|
| churn_rate | FLOAT | Percentage of customers who cancelled. Calculated as churned_customers / total_customers |
| retention_rate | FLOAT | 1 - churn_rate |
| arpu | FLOAT | Average Revenue Per User. total_revenue / active_customers |
| estimated_ltv | FLOAT | Customer lifetime value. arpu * avg_tenure_months |
| total_revenue | DECIMAL | Sum of all transaction amounts in period |
| calculated_at | TIMESTAMP | When the KPIs were last computed |

## dim_customers
| Column | Type | Description |
|--------|------|-------------|
| customer_id | VARCHAR | Unique customer identifier |
| customer_segment | VARCHAR | High Value / Medium Value / Low Value based on lifetime_revenue |
| tenure_months | INT | Months since signup |

## Refresh Schedule
- All mart tables refresh daily at 6:00 AM UTC via Airflow
- Staging tables refresh hourly
