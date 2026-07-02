import streamlit as st

from src.ui.base_layout import style_background_dashboard, style_base_layout

from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from PIL import Image
import numpy as np
from src.pipelines.face_pipeline import get_face_embeddings
from src.pipelines.voice_pipeline import get_voice_embedding
from src.database.db import (
    get_all_students, 
    create_student, 
    get_student_subjects, 
    get_student_attendance, 
    unenroll_student_to_subject,
    student_login,
    check_student_exists
)
import time

from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card

def student_dashboard():
    student_data = st.session_state.student_data
    student_id = student_data['student_id']
    col_nav_1, col_nav_2 = st.columns([2, 1], vertical_alignment='center')
    with col_nav_1:
        header_dashboard()
    with col_nav_2:
        sub_c1, sub_c2 = st.columns([2, 1], vertical_alignment='center')
        with sub_c1:
            st.markdown(f"<div style='text-align: right; font-size: 0.85rem; font-weight: 500; color: #4b5563;'>{student_data['name']} (Student)</div>", unsafe_allow_html=True)
        with sub_c2:
            if st.button("Logout", type='secondary', key='loginbackbtn', width='stretch'):
                st.session_state['is_logged_in'] = False
                del st.session_state.student_data 
                st.rerun()


    st.space()

    c1, c2 =st.columns(2)
    with c1:
        st.header('Your Enrolled Subjects')
    with c2:
        if st.button('Enroll in Subject', type='primary', width='stretch'):
            enroll_dialog()


    st.divider()


    with st.spinner('Loading your enrolled subjects..'):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)

    stats_map = {}

    for log in logs:
        sid = log['subject_id']

        if sid not in stats_map:
            stats_map[sid] = {"total":0, "attended": 0}

        stats_map[sid]['total'] +=1

        if log.get('is_present'):
            stats_map[sid]['attended'] += 1

    # Calculate summary data and overall metrics
    import pandas as pd
    summary_data = []
    overall_total = 0
    overall_attended = 0

    for sub_node in subjects:
        sub = sub_node['subjects']
        sid = sub['subject_id']
        stats = stats_map.get(sid, {"total": 0, "attended": 0})
        
        total = stats['total']
        attended = stats['attended']
        pct = (attended / total * 100) if total > 0 else 0.0
        
        summary_data.append({
            "Subject Code": sub['subject_code'],
            "Subject Name": sub['name'],
            "Total Classes": total,
            "Attended Classes": attended,
            "Attendance %": f"{pct:.1f}%"
        })
        
        overall_total += total
        overall_attended += attended

    df_summary = pd.DataFrame(summary_data)
    overall_pct = (overall_attended / overall_total * 100) if overall_total > 0 else 100.0

    # Render summary table and metric
    st.subheader("Attendance Overview")
    metric_col, table_col = st.columns([1, 2], gap="large")
    with metric_col:
        st.metric(label="Overall Attendance", value=f"{overall_pct:.1f}%", help="Your average attendance across all subjects.")
        st.progress(overall_pct / 100.0)
    with table_col:
        st.dataframe(df_summary, hide_index=True, width='stretch')

    # Add visual bar chart comparing subjects
    if not df_summary.empty:
        st.subheader("Subject Comparison")
        chart_df = df_summary.copy()
        chart_df['Attendance (%)'] = chart_df['Attendance %'].str.rstrip('%').astype(float)
        st.bar_chart(chart_df, x='Subject Name', y='Attendance (%)')

        # Check for subjects under 75% and display warning alerts
        low_attendance_subjects = chart_df[chart_df['Attendance (%)'] < 75.0]
        if not low_attendance_subjects.empty:
            st.subheader("Critical Attendance Alerts")
            for _, row in low_attendance_subjects.iterrows():
                st.warning(f"Your attendance in **{row['Subject Name']} ({row['Subject Code']})** is **{row['Attendance %']}**, which is below the required 75% limit. Please attend upcoming classes to avoid registration issues!")

    st.space()


    cols = st.columns(2)
    for i, sub_node in enumerate(subjects):
        sub = sub_node['subjects']
        sid = sub['subject_id']


        stats = stats_map.get(sid,{"total":0, "attended": 0} )
        def unenroll_button():
                if st.button("Unenroll from this course", type='tertiary', width='stretch', icon=':material/delete_forever:', key=f"unenroll_{sid}"):
                    unenroll_student_to_subject(student_id, sid)
                    st.toast(f"Unenrolled from {sub['name']} successfully!")
                    st.rerun()

        with cols[i % 2]:
            subject_card(
                name = sub['name'],
                code = sub['subject_code'],
                section = f"{sub.get('section', 'N/A')} | Branch: {sub.get('branch', 'N/A')} | Year: {sub.get('year', 'N/A')}",
                stats = [
                    ('', 'Total', stats['total']),
                    ('', 'Attended', stats['attended']),
                ],
                footer_callback=unenroll_button
            )
    footer_dashboard()


def student_screen():
    style_background_dashboard()
    style_base_layout()

    if "student_data" in st.session_state:
        student_dashboard()
        return
    
    if "student_login_mode" not in st.session_state:
        st.session_state.student_login_mode = "login"

    if st.session_state.student_login_mode == "login":
        student_screen_login()
    else:
        student_screen_register()

    footer_dashboard()


def student_screen_login():
    col_nav_1, col_nav_2 = st.columns([2, 1], vertical_alignment='center')
    with col_nav_1:
        header_dashboard()
    with col_nav_2:
        if st.button("Go back to Home", type='secondary', key='loginbackbtn', width='stretch'):
            st.session_state['login_type'] = None
            st.rerun()

    st.space()

    with st.container(border=True):
        st.header('Student Login')
        st.markdown("<p style='font-size: 0.85rem; color: #6b7280; margin-top: -8px; margin-bottom: 24px;'>Access your dashboard to check attendance progress and alerts</p>", unsafe_allow_html=True)
        
        student_id_input = st.text_input("Student ID", placeholder="E.g. 1001")
        password = st.text_input("Password", type="password", placeholder="Enter your password")

        st.space()

        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            if st.button('Login', width='stretch', type='primary', icon=':material/login:'):
                if not student_id_input or not password:
                    st.warning("All fields are required!")
                    return
                if not student_id_input.isdigit():
                    st.error("Student ID must contain numeric digits only.")
                    return
                
                student = student_login(int(student_id_input), password)
                if student:
                    st.session_state.is_logged_in = True
                    st.session_state.user_role = 'student'
                    st.session_state.student_data = student
                    st.toast(f"Welcome back, {student['name']}!")
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error("Invalid Student ID or password.")
        with btn_col2:
            if st.button('Register Profile', width='stretch', type='secondary', icon=':material/person_add:'):
                st.session_state.student_login_mode = "register"
                st.rerun()


def student_screen_register():
    col_nav_1, col_nav_2 = st.columns([2, 1], vertical_alignment='center')
    with col_nav_1:
        header_dashboard()
    with col_nav_2:
        if st.button("Go back to Home", type='secondary', key='loginbackbtn', width='stretch'):
            st.session_state['login_type'] = None
            st.rerun()

    st.space()

    with st.container(border=True):
        st.header('Register Student Profile')
        st.markdown("<p style='font-size: 0.85rem; color: #6b7280; margin-top: -8px; margin-bottom: 24px;'>Create an account and register biometric face/voice profiles</p>", unsafe_allow_html=True)
        
        student_id_input = st.text_input("Student ID (Numeric)", placeholder="E.g. 1001")
        new_name = st.text_input("Full Name", placeholder="E.g. Hamza Rizvi")
        
        col_sec, col_br, col_yr = st.columns(3)
        with col_sec:
            section = st.text_input("Section", placeholder="A")
        with col_br:
            branch = st.text_input("Branch", placeholder="CSE")
        with col_yr:
            year = st.text_input("Year", placeholder="3")

        password = st.text_input("Password", type="password", placeholder="Create a password")
        confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm password")

        st.subheader('Enroll Face ID (Take Photo)')
        st.info("Your face photo is captured once to authorize you during classroom attendance checks.")
        photo_source = st.camera_input("Position your face in the center")

        st.subheader('Optional: Voice Enrollment')
        st.info("Record a short phrase to enable voice-based attendance check-ins.")
        audio_data = None
        try:
            audio_data = st.audio_input('Record a short phrase (e.g. "I am present")')
        except Exception:
            st.error('Microphone access failed!')

        st.space()

        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            if st.button('Register Now', type='primary', width='stretch', icon=':material/person_add:'):
                if not student_id_input or not new_name or not section or not branch or not year or not password:
                    st.warning("All fields are required!")
                    return
                if not student_id_input.isdigit():
                    st.error("Student ID must contain numeric digits only.")
                    return
                if password != confirm_password:
                    st.error("Passwords do not match!")
                    return
                if not photo_source:
                    st.error("Please capture your face photo to complete registration.")
                    return
                    
                student_id = int(student_id_input)
                
                with st.spinner('Checking database...'):
                    if check_student_exists(student_id):
                        st.error(f"Student ID '{student_id}' is already registered.")
                        return

                img = np.array(Image.open(photo_source))
                
                # Check photo quality (blur, darkness, face size)
                from src.pipelines.face_pipeline import validate_face_quality
                is_valid, error_msg = validate_face_quality(img)
                if not is_valid:
                    st.error(error_msg)
                    return

                with st.spinner('Processing Face Embedding...'):
                    encodings = get_face_embeddings(img)
                    if not encodings:
                        st.error('Could not capture facial features. Please ensure your face is clearly visible and retake the photo.')
                        return
                    face_emb = encodings[0].tolist()

                # Duplicate face registration check
                with st.spinner('Checking for duplicate face registration...'):
                    all_students = get_all_students()
                    for student in all_students:
                        stored_emb = student.get('face_embedding')
                        if stored_emb:
                            dist = np.linalg.norm(np.array(stored_emb) - np.array(face_emb))
                            if dist < 0.6:  # Same resemblance threshold
                                st.error(f"Registration rejected. This face is already registered under student '{student['name']}' (ID: {student['student_id']}).")
                                return

                voice_emb = None
                if audio_data:
                    with st.spinner('Processing Voice Embedding...'):
                        try:
                            voice_emb = get_voice_embedding(audio_data.read())
                        except Exception as e:
                            st.warning(f"Voice embedding generation failed: {str(e)}")

                with st.spinner('Registering student...'):
                    try:
                        response_data = create_student(
                            student_id=student_id,
                            password=password,
                            name=new_name,
                            section=section,
                            branch=branch,
                            year=year,
                            face_embedding=face_emb,
                            voice_embedding=voice_emb
                        )
                        if response_data:
                            st.session_state.is_logged_in = True
                            st.session_state.user_role = 'student'
                            st.session_state.student_data = response_data[0]
                            st.toast(f'Profile Created! Welcome {new_name}!')
                            time.sleep(1.5)
                            st.rerun()
                    except Exception as e:
                        st.error(f"Registration failed: {str(e)}")

        with btn_col2:
            if st.button('Login Instead', type='secondary', width='stretch', icon=':material/login:'):
                st.session_state.student_login_mode = "login"
                st.rerun()