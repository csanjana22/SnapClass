import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase

import time


@st.dialog("Enroll in Subject")
def enroll_dialog():
    st.write('Enter the subject code provided by your teacher to enroll')
    join_code = st.text_input('Subject Code', placeholder='Eg. CS101')

    if st.button('Enroll now', type='primary', width='stretch'):
        if join_code:
            res = supabase.table('subjects').select('subject_id, name, subject_code, section, branch, year').eq('subject_code', join_code).execute()
            if res.data:
                subject = res.data[0]
                student_id = st.session_state.student_data['student_id']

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
                    st.error(f"Enrollment restricted! This class is only for: {', '.join(mismatch)}")
                    return

                check = supabase.table('subject_students').select('*').eq('subject_id', subject['subject_id']).eq('student_id', student_id).execute()
                if check.data:
                    st.warning('You are already enrolled in this subject')
                else:
                    enroll_student_to_subject(student_id, subject['subject_id'])
                    st.success('Succesfully enrolled!')
                    time.sleep(1.5)
                    st.rerun()
        else:
            st.warning('Please enter a subject code')