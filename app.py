import streamlit as st
import pandas as pd
import sqlite3

def get_connection():
    conn = sqlite3.connect(r'D:\Data science\UberEats_Project\app\Data\uber_eats.db')
    return conn

st.set_page_config(page_title="Uber Eats Analytics", page_icon="🍔", layout="wide")

st.title("🍔 Uber Eats Business Intelligence Q&A")
st.write("Business questions answered using SQL on Bangalore Restaurant & Order data!")
st.divider()

conn = get_connection()

# ============================================
# RESTAURANT QUESTIONS
# ============================================
st.header("🏨 Restaurant Analytics")
st.divider()

st.subheader("Q1. Which locations have highest average ratings?")
st.caption("Business Value: Identifies premium areas for brand positioning and partner onboarding")
q1 = "SELECT location, ROUND(AVG(rate),2) AS avg_rating, COUNT(*) AS total_restaurants FROM restaurants GROUP BY location ORDER BY avg_rating DESC LIMIT 5"
st.dataframe(pd.read_sql(q1, conn), use_container_width=True)
st.divider()

st.subheader("Q2. Which locations are over-saturated?")
st.caption("Business Value: Helps avoid overcrowded markets and guides smarter expansion decisions")
q2 = "SELECT location, COUNT(*) AS restaurant_count FROM restaurants GROUP BY location ORDER BY restaurant_count DESC LIMIT 10"
st.dataframe(pd.read_sql(q2, conn), use_container_width=True)
st.divider()

st.subheader("Q3. Does online ordering improve ratings?")
st.caption("Business Value: Evaluates the ROI of Uber Eats online ordering feature for partners")
q3 = "SELECT CASE WHEN online_order=1 THEN 'Yes' ELSE 'No' END AS online_order, ROUND(AVG(rate),2) AS avg_rating, COUNT(*) AS total_restaurants FROM restaurants GROUP BY online_order"
st.dataframe(pd.read_sql(q3, conn), use_container_width=True)
st.divider()

st.subheader("Q4. Does table booking correlate with higher ratings?")
st.caption("Business Value: Measures the effectiveness of table booking as a premium feature")
q4 = "SELECT CASE WHEN book_table=1 THEN 'Yes' ELSE 'No' END AS book_table, ROUND(AVG(rate),2) AS avg_rating, COUNT(*) AS total_restaurants FROM restaurants GROUP BY book_table"
st.dataframe(pd.read_sql(q4, conn), use_container_width=True)
st.divider()

st.subheader("Q5. What price range delivers best customer satisfaction?")
st.caption("Business Value: Helps define the optimal pricing segment for partner success")
q5 = "SELECT price_category, ROUND(AVG(rate),2) AS avg_rating, COUNT(*) AS total_restaurants FROM restaurants GROUP BY price_category ORDER BY avg_rating DESC"
st.dataframe(pd.read_sql(q5, conn), use_container_width=True)
st.divider()

st.subheader("Q6. How do pricing segments perform overall?")
st.caption("Business Value: Supports pricing based market segmentation strategies")
q6 = 'SELECT price_category, ROUND(AVG(rate),2) AS avg_rating, COUNT(*) AS total_restaurants, ROUND(AVG("approx_cost(for two people)"),2) AS avg_cost FROM restaurants GROUP BY price_category ORDER BY avg_rating DESC'
st.dataframe(pd.read_sql(q6, conn), use_container_width=True)
st.divider()

st.subheader("Q7. What is relationship between cost and rating?")
st.caption("Business Value: Determines whether higher pricing translates to better customer perception")
q7 = 'SELECT price_category, ROUND(AVG("approx_cost(for two people)"),2) AS avg_cost, ROUND(AVG(rate),2) AS avg_rating, COUNT(*) AS total_restaurants FROM restaurants GROUP BY price_category ORDER BY avg_cost ASC'
st.dataframe(pd.read_sql(q7, conn), use_container_width=True)
st.divider()

st.subheader("Q8. Which locations are ideal for premium onboarding?")
st.caption("Business Value: Combines cost, rating and location insights to guide premium expansion")
q8 = 'SELECT location, ROUND(AVG(rate),2) AS avg_rating, ROUND(AVG("approx_cost(for two people)"),2) AS avg_cost, COUNT(*) AS total_restaurants FROM restaurants WHERE price_category = "High" GROUP BY location HAVING COUNT(*) > 5 ORDER BY avg_rating DESC LIMIT 10'
st.dataframe(pd.read_sql(q8, conn), use_container_width=True)
st.divider()

st.subheader("Q9. Which locations have high demand but low ratings?")
st.caption("Business Value: Indicates areas where quality improvement initiatives are needed")
q9 = "SELECT location, COUNT(*) AS total_restaurants, ROUND(AVG(rate),2) AS avg_rating FROM restaurants GROUP BY location HAVING COUNT(*) > 20 AND avg_rating < 3.8 ORDER BY total_restaurants DESC LIMIT 10"
st.dataframe(pd.read_sql(q9, conn), use_container_width=True)
st.divider()

st.subheader("Q10. Top performers within each pricing segment?")
st.caption("Business Value: Helps identify benchmark partners and best practices")
q10_result = pd.read_sql('SELECT price_category, name, MAX(rate) AS rate, COUNT(*) AS total_branches FROM restaurants GROUP BY price_category, name ORDER BY price_category, rate DESC', conn)
top3 = q10_result.groupby('price_category').head(3).reset_index(drop=True)
st.dataframe(top3, use_container_width=True)
st.divider()

# ============================================
# ORDER ANALYTICS QUESTIONS
# ============================================
st.header("💡 Own Business Questions")
st.divider()

st.subheader("Q11. Which payment methods are most preferred?")
st.caption("Business Value: Helps Uber Eats understand customer payment behaviour")
q11 = "SELECT payment_method, COUNT(*) AS usage_count FROM orders GROUP BY payment_method ORDER BY usage_count DESC"
st.dataframe(pd.read_sql(q11, conn), use_container_width=True)
st.divider()

st.subheader("Q12. Average order value by payment method?")
st.caption("Business Value: Identifies which payment method drives higher spending")
q12 = "SELECT payment_method, ROUND(AVG(order_value),2) AS avg_order_value FROM orders GROUP BY payment_method ORDER BY avg_order_value DESC"
st.dataframe(pd.read_sql(q12, conn), use_container_width=True)
st.divider()

st.subheader("Q13. How does discount usage impact order value?")
st.caption("Business Value: Measures effectiveness of discount campaigns on revenue")
q13 = "SELECT CASE WHEN discount_used=1 THEN 'Yes' ELSE 'No' END AS discount_used, ROUND(AVG(order_value),2) AS avg_order_value FROM orders GROUP BY discount_used ORDER BY avg_order_value DESC"
st.dataframe(pd.read_sql(q13, conn), use_container_width=True)
st.divider()

st.subheader("Q14. Which restaurants generate highest total revenue?")
st.caption("Business Value: Identifies top revenue generating restaurant partners")
q14 = "SELECT restaurant_name, ROUND(SUM(order_value),2) AS total_revenue FROM orders GROUP BY restaurant_name ORDER BY total_revenue DESC LIMIT 10"
st.dataframe(pd.read_sql(q14, conn), use_container_width=True)
st.divider()

st.subheader("Q15. Which restaurants have highest average order value?")
st.caption("Business Value: Identifies premium restaurants driving high value orders")
q15 = "SELECT restaurant_name, ROUND(AVG(order_value),2) AS avg_order_value FROM orders GROUP BY restaurant_name ORDER BY avg_order_value DESC LIMIT 11"
result = pd.read_sql(q15, conn)
result = result[~result['restaurant_name'].str.contains('Ã', na=False)]
result = result.reset_index(drop=True)
st.dataframe(result.head(10), use_container_width=True)
st.divider()

conn.close()

st.sidebar.title("🍔 Uber Eats Analytics")
st.sidebar.divider()
st.sidebar.write("📊 Made with Streamlit")
st.sidebar.write("🍔 Uber Eats Bangalore Analytics")