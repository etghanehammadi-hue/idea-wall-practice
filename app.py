import httpx
import streamlit as st
from postgrest.exceptions import APIError
from supabase import create_client

supabase = create_client(
    st.secrets["SUPABASE_URL"],
    st.secrets["SUPABASE_KEY"],
)

st.title("Idea Wall")

with st.form("idea_form"):
    idea = st.text_input("Share your idea")
    submitted = st.form_submit_button("Submit")

if submitted:
    if idea.strip():
        try:
            supabase.table("ideas").insert({"content": idea.strip()}).execute()
        except (APIError, httpx.HTTPError) as error:
            st.error(f"Could not submit your idea: {error}")
            st.stop()
    else:
        st.warning("Please enter an idea.")

st.subheader("Ideas")
try:
    response = (
        supabase.table("ideas")
        .select("content")
        .order("created_at", desc=True)
        .execute()
    )
except (APIError, httpx.HTTPError) as error:
    st.error(f"Could not load ideas: {error}")
    st.stop()

for row in response.data:
    st.write(row["content"])