import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase

import time


@st.dialog("Quick Enrollment")
def auto_enroll_dialog(subject_code):
    student_id = st.session_state.student_data['student_id']


    res = supabase.table('subjects').select('subject_id, name, section, branch, year').eq('subject_code', subject_code).execute()
    if not res.data:
        st.error('Subject Code not found!')
        if st.button('Close'):
            st.query_params.clear()
            st.rerun()
        return
    subject = res.data[0]

    # Validate class constraint (section, branch, year)
    student = st.session_state.student_data
    sub_sec = str(subject.get('section') or '').strip().upper()
    sub_br = str(subject.get('branch') or '').strip().upper()
    sub_yr = str(subject.get('year') or '').strip().upper()
    
    stud_sec = str(student.get('section') or '').strip().upper()
    stud_br = str(student.get('branch') or '').strip().upper()
    stud_yr = str(student.get('year') or '').strip().upper()
    
    mismatch = []
    if sub_sec and sub_sec != stud_sec:
        mismatch.append(f"Section '{sub_sec}'")
    if sub_br and sub_br != stud_br:
        mismatch.append(f"Branch '{sub_br}'")
    if sub_yr and sub_yr != stud_yr:
        mismatch.append(f"Year '{sub_yr}'")
        
    if mismatch:
        st.error(f"Enrollment restricted! This subject is only accessible to students in: {', '.join(mismatch)}")
        if st.button('Go Back'):
            st.query_params.clear()
            st.rerun()
        return

    check = supabase.table('subject_students').select('*').eq('subject_id', subject['subject_id']).eq('student_id', student_id).execute()
    if check.data:
        st.info('Youre already enrolled!')
        if st.button('Got it!'):
            st.query_params.clear()
            st.rerun()
        return
    st.markdown(f"Would you like to enroll in **{subject['name']}**?")

    col1, col2 = st.columns(2)

    with col1:
        if st.button('No thanks'):
            st.query_params.clear()
            st.rerun()
    with col2:
        if st.button('Yes enroll now!', type='primary', width='stretch'):
            enroll_student_to_subject(student_id, subject['subject_id'])
            st.success('Joined succesfully!')
            st.query_params.clear()
            time.sleep(2)
            st.rerun()
