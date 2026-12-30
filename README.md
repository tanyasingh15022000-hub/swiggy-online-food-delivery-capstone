# Online Food Delivery (Swiggy) — Capstone Project

**Student:** Tanya Singh  
**Programme:** Business Analytics with Gen & Agentic AI (BITSoM CEPD – Masai)  
**Domain:** Online Food Delivery (Swiggy)

## Problem statement
Online food delivery platforms grow by getting more orders, increasing average order value, and making customers order again. This project studies twelve months of order data to understand what is driving growth and what simple actions can increase repeat customers and revenue.

## Data used
- `data/monthly_orders.csv` — monthly orders, average order value, revenue, repeat customer percentage and average delivery time.
- `data/category_share.csv` — share of food categories.
- `data/city_share.csv` — share of orders by city.

Note: This is a sample dataset created for academic analysis to demonstrate business analytics methods.

## Key findings
- Orders increased from 1,82,400 in January to 2,92,400 in December, which is about 60% growth.
- Average order value increased from Rs 342 to Rs 401.
- Monthly revenue increased from about Rs 6.24 crore to Rs 11.73 crore.
- Repeat customers increased from 38% to 48%, showing better customer loyalty.
- Average delivery time improved from 34 minutes to 27 minutes.
- Biryani is the top category with 24% share, followed by North Indian (19%) and Pizza (15%).
- Bengaluru contributes the highest order share at 22%, followed by Mumbai (18%) and Delhi NCR (17%).

## Charts

![Monthly orders growth](charts/monthly_orders.png)

![Category share](charts/category_share.png)

![City share](charts/city_share.png)

## Proposed solution
1. **Swiggy One / subscription push:** Convert frequent users to members so they order more often.
2. **Combo and add-on offers:** Increase average order value with meal combos, desserts and beverages.
3. **Personalised recommendations:** Use GenAI and past order history to suggest dishes customers are likely to enjoy.
4. **Faster delivery in peak hours:** Better rider allocation in top cities during lunch and dinner time.
5. **Category focus:** Promote Biryani, North Indian and Pizza partners, while growing South Indian and Chinese in suitable cities.
6. **Win-back offers:** Give small, targeted discounts to customers who have not ordered in 30 days.

## Expected impact
- Repeat customer share can reach 55% in six months.
- Average order value can cross Rs 430 with combos and add-ons.
- Monthly orders can grow further without depending only on heavy discounts.

## How to run the analysis
```bash
python analysis.py
```
The script reads the CSV files and prints the main findings.

## Conclusion
Growth is coming from more orders, higher order value, faster delivery and more repeat customers. The next stage of growth should focus on subscriptions, personalised recommendations and repeat customers instead of only giving discounts.
