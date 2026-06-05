import streamlit as st
from google import genai

# 1. UI Setup
st.set_page_config(page_title="Text-to-SQL Engine", page_icon="💾")
st.title("💾 Natural Language to SQL Engine")
st.write("Instantly translate everyday language into production-ready SQL queries.")

# 2. Inputs
api_key = st.text_input("Enter Gemini API Key:", type="password")

st.markdown("### Database Context (Optional)")
db_schema = st.text_area(
    "Paste your table names and columns so the AI knows your database structure:", 
    placeholder="Example: Table: users (id, name, email, signup_date)\nTable: orders (id, user_id, amount, order_date)",
    height=100
)

st.markdown("### Query Request")
user_query = st.text_area(
    "What data do you need? (e.g., 'Find the top 5 users by total order amount in 2025')", 
    height=100
)

# 3. Action Logic
if st.button("Generate SQL 🚀"):
    if not api_key or not user_query:
        st.warning("Please provide your API key and a query request.")
    else:
        with st.spinner("Writing SQL..."):
            try:
                client = genai.Client(api_key=api_key)
                
                # The System Prompt - This is where the magic happens
                prompt = f"""
                Act as a Senior Data Analyst. Write a highly optimized SQL query based on the following request.
                
                Database Schema/Context (if provided): {db_schema}
                User Request: {user_query}
                
                Rules:
                1. Return ONLY the raw SQL code in a code block.
                2. Below the code, provide a single-sentence explanation of what the query does.
                """
                
                response = client.models.generate_content(
                    model="gemini-2.5-flash", 
                    contents=prompt
                )
                
                st.success("Query Generated!")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Error connecting to API: {e}")