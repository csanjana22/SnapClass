import streamlit as st
from src.database.db import create_subject



@st.dialog("Create New Subject")
def create_subject_dialog(teacher_id):
    st.write("Enter the details of new subject")
    sub_id = st.text_input("Subject Code", placeholder="CS101")
    sub_name = st.text_input("Subject Name", placeholder="Introduction to Computer Science")
    
    col_sec, col_br, col_yr = st.columns(3)
    with col_sec:
        sub_section = st.text_input("Section", placeholder="A")
    with col_br:
        sub_branch = st.text_input("Branch", placeholder="CSE")
    with col_yr:
        sub_year = st.text_input("Year", placeholder="3")

    if st.button("Create Subject Now", type='primary', width='stretch'):
        if sub_id and sub_name and sub_section and sub_branch and sub_year:
            try:
                create_subject(sub_id, sub_name, sub_section, sub_branch, sub_year, teacher_id)
                st.toast("Subject Created Succesfully!")
                st.rerun()
            except Exception as e:
                st.error(f"Error: {str(e)}")
        else:
            st.warning("Please fill all the fields")