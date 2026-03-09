# Pipeline Architecture

## Data Flow
1. Raw data ingested from 5 source systems via Fivetran
2. Lands in Snowflake raw schema (Bronze layer)
3. dbt staging models clean and standardize (Silver layer)
4. dbt mart models calculate business metrics (Gold layer)
5. Power BI connects to Gold layer for dashboards

## SLAs
- Raw data freshness: < 1 hour
- Mart refresh: < 6 AM UTC daily
- Dashboard refresh: Automatic on data arrival
