import streamlit as st

from src.ui.base_layout import style_background_dashboard, style_base_layout

from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from src.components.subject_card import subject_card
from src.database.db import check_teacher_exists, create_teacher, teacher_login, get_teacher_subjects, get_attendance_for_teacher, update_attendance_log, delete_subject
from src.components.dialog_create_subject import create_subject_dialog
from src.components.dialog_share_subject import share_subject_dialog
from src.components.dialog_add_photo import add_photos_dialog

from src.pipelines.face_pipeline import predict_attendance, annotate_image_with_detections
from src.components.dialog_attendance_results import attendance_result_dialog
from src.components.dialog_voice_attendance import voice_attendance_dialog

import numpy as np

from datetime import datetime

import pandas as pd

from src.database.config import supabase

def teacher_screen():

    style_background_dashboard()
    style_base_layout()

    if "teacher_data" in st.session_state:
        teacher_dashboard()
    elif 'teacher_login_type' not in st.session_state or st.session_state.teacher_login_type=="login":
        teacher_screen_login()
    elif st.session_state.teacher_login_type == "register":
        teacher_screen_register()


def teacher_dashboard():
    teacher_data = st.session_state.teacher_data
    col_nav_1, col_nav_2 = st.columns([2, 1], vertical_alignment='center')
    with col_nav_1:
        header_dashboard()
    with col_nav_2:
        sub_c1, sub_c2 = st.columns([2, 1], vertical_alignment='center')
        with sub_c1:
            st.markdown(f"<div style='text-align: right; font-size: 0.85rem; font-weight: 500; color: #4b5563;'>{teacher_data['name']} (Teacher)</div>", unsafe_allow_html=True)
        with sub_c2:
            if st.button("Logout", type='secondary', key='loginbackbtn', width='stretch'):
                st.session_state['is_logged_in'] = False
                del st.session_state.teacher_data 
                st.rerun()


    st.space()

    if "current_teacher_tab" not in st.session_state:
        st.session_state.current_teacher_tab = 'take_attendance'
    tab1, tab2, tab3 = st.columns(3)


    with tab1:
        type1 = "primary" if st.session_state.current_teacher_tab == 'take_attendance' else "tertiary"
        if st.button('Take Attendance',type=type1, width='stretch', icon=':material/ar_on_you:'):
            st.session_state.current_teacher_tab = 'take_attendance'
            st.rerun()

    with tab2:
        type2 = "primary" if st.session_state.current_teacher_tab == 'manage_subjects' else "tertiary"
        if st.button('Manage Subjects', type=type2, width='stretch', icon=':material/book_ribbon:'):
            st.session_state.current_teacher_tab = 'manage_subjects'
            st.rerun()

    with tab3:
        type3 = "primary" if st.session_state.current_teacher_tab == 'attendance_records' else "tertiary"
        if st.button('Attendance Records',type=type3, width='stretch', icon=':material/cards_stack:'):
            st.session_state.current_teacher_tab = 'attendance_records'
            st.rerun()


    st.divider()

    if st.session_state.current_teacher_tab == "take_attendance":
        teacher_tab_take_attendance()
    if st.session_state.current_teacher_tab == "manage_subjects":
        teacher_tab_manage_subjects()
    if st.session_state.current_teacher_tab == "attendance_records":
        teacher_tab_attendance_records()

    


    footer_dashboard()

def teacher_tab_take_attendance():
    teacher_id = st.session_state.teacher_data['teacher_id']
    st.header('Take AI Attendance')


    if 'attendance_images' not in st.session_state:
        st.session_state.attendance_images = []
    if 'annotated_attendance_images' not in st.session_state:
        st.session_state.annotated_attendance_images = []

    subjects = get_teacher_subjects(teacher_id)

    if not subjects:
        st.warning('You havent created any subjects yet! Please create one to begin!')
        return
    
    subject_options = {f"{s['name']} - {s['subject_code']}": s['subject_id'] for s in subjects}

    col_sub, col_date, col_time = st.columns([2, 1, 1], vertical_alignment='bottom')

    with col_sub:
        selected_subject_label = st.selectbox('Select Subject', options=list(subject_options.keys()))

    with col_date:
        session_date = st.date_input("Session Date", value=datetime.today())

    with col_time:
        session_time = st.time_input("Session Time", value=datetime.now().time())

    # Combine date and time to create session timestamp
    session_datetime = datetime.combine(session_date, session_time)
    st.session_state.attendance_timestamp = session_datetime.strftime("%Y-%m-%dT%H:%M:%S")

    st.space()

    if st.button('Add Photos', type='primary', icon=':material/photo_prints:', width='stretch'):
        add_photos_dialog()

    selected_subject_id = subject_options[selected_subject_label]

    st.divider()

    if st.session_state.attendance_images:
        st.header('Added Photos')
        gallery_cols = st.columns(4)

        for idx, img in enumerate(st.session_state.attendance_images):
            with gallery_cols[idx % 4 ]:
                st.image(img, width='stretch', caption=f'Photo {idx+1}')
    has_photos = bool(st.session_state.attendance_images)
    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button('Clear all photos', width='stretch', type='tertiary', icon=':material/delete:', disabled=not has_photos):
            st.session_state.attendance_images = []
            st.session_state.annotated_attendance_images = []
            st.rerun()


    with c2:
        
        if st.button('Run Face Analysis', width='stretch', type='secondary', icon=':material/analytics:', disabled=not has_photos):
            with st.spinner('Deep scanning classroom photos...'):
                enrolled_res = supabase.table('subject_students').select("*, students(*)").eq('subject_id',selected_subject_id ).execute()
                enrolled_students = enrolled_res.data

                if not enrolled_students:
                    st.warning('No students enrolled in this course')
                    return
                else:
                    student_name_map = {
                        int(node['students']['student_id']): node['students']['name']
                        for node in enrolled_students if node.get('students')
                    }

                    all_detected_ids = {}
                    annotated_images = []

                    for idx, img in enumerate(st.session_state.attendance_images):
                        img_np = np.array(img.convert('RGB'))
                        detected, _, _, face_analyses = predict_attendance(img_np, enrolled_students)

                        # Draw bounding boxes on the image
                        annotated_img = annotate_image_with_detections(img, face_analyses, student_name_map)
                        annotated_images.append(annotated_img)

                        if detected:
                            for sid in detected.keys():
                                student_id = int(sid)
                                all_detected_ids.setdefault(student_id, []).append(f"Photo {idx+1}")

                    st.session_state.annotated_attendance_images = annotated_images

                    results, attendance_to_log  = [], []
                    current_timestamp = st.session_state.get('attendance_timestamp', datetime.now().strftime("%Y-%m-%dT%H:%M:%S"))

                    for node in enrolled_students:
                        student = node['students']
                        sources = all_detected_ids.get(int(student['student_id']), [])
                        is_present= len(sources) > 0

                        results.append({
                            "Name": student['name'],
                            "ID": student['student_id'],
                            "Source": ", ".join(sources) if is_present else "-",
                            "Present": bool(is_present)
                        })

                        attendance_to_log.append({
                            'student_id': student['student_id'],
                            'subject_id': selected_subject_id,
                            'timestamp': current_timestamp,
                            'is_present': bool(is_present)
                        })

                attendance_result_dialog(pd.DataFrame(results), attendance_to_log)

    with c3:
        if st.button('Use Voice Attendance', type='primary', width='stretch', icon=':material/mic:'):
            voice_attendance_dialog(selected_subject_id)











def teacher_tab_manage_subjects():
    teacher_id = st.session_state.teacher_data['teacher_id']
    col1, col2 = st.columns(2)
    with col1:
        st.header('Manage Subjects', width='stretch')

    with col2:
        if st.button('Create New Subject', width='stretch'):
            create_subject_dialog(teacher_id)


    # LIST all SUBJECTS
    subjects = get_teacher_subjects(teacher_id)
    if subjects:
        cols = st.columns(2)
        for i, sub in enumerate(subjects):
            stats = [
                ("", "Students", sub['total_students']),
                ("", "Classes", sub['total_classes']),
            ]
            
            # Use a helper function or closure variable to bind sub cleanly
            def make_footer_callback(s=sub):
                def footer_btn():
                    col_share, col_delete = st.columns(2)
                    with col_share:
                        if st.button("Share Code", key=f"share_{s['subject_code']}", icon=":material/share:", width='stretch'):
                            share_subject_dialog(s['name'], s['subject_code'])
                    with col_delete:
                        if st.button("Delete", key=f"del_btn_{s['subject_id']}", icon=":material/delete_forever:", type="secondary", width='stretch'):
                            st.session_state[f"confirm_delete_{s['subject_id']}"] = True
                            st.rerun()

                    if st.session_state.get(f"confirm_delete_{s['subject_id']}"):
                        st.write("---")
                        st.error(f"Permanently delete **{s['name']}** and all its logs?")
                        c_yes, c_no = st.columns(2)
                        with c_yes:
                            if st.button("Yes, delete it", key=f"confirm_del_yes_{s['subject_id']}", type="primary", width='stretch'):
                                delete_subject(s['subject_id'])
                                st.toast("Subject deleted successfully!", icon="🗑️")
                                st.session_state.pop(f"confirm_delete_{s['subject_id']}", None)
                                import time
                                time.sleep(1.5)
                                st.rerun()
                        with c_no:
                            if st.button("Cancel", key=f"confirm_del_no_{s['subject_id']}", width='stretch'):
                                st.session_state.pop(f"confirm_delete_{s['subject_id']}", None)
                                st.rerun()
                return footer_btn

            with cols[i % 2]:
                subject_card(
                    name = sub['name'],
                    code = sub['subject_code'],
                    section = f"{sub.get('section', 'N/A')} | Branch: {sub.get('branch', 'N/A')} | Year: {sub.get('year', 'N/A')}",
                    stats=stats,
                    footer_callback=make_footer_callback(sub)
                )
    else:
        st.info("NO SUBJECTS FOUND. CREATE ONE ABOVE")


def teacher_tab_attendance_records():
    st.header('Attendance Records')

    teacher_id = st.session_state.teacher_data['teacher_id']

    records = get_attendance_for_teacher(teacher_id)

    if not records:
        return
    
    data = []

    for r in records:
        ts = r.get('timestamp')

        data.append({
            "ts_group": ts.split(".")[0] if ts else None,
            "Time": datetime.fromisoformat(ts).strftime("%Y-%m-%d %I:%M %p") if ts else "N'A",
            "Subject": r['subjects']['name'],
            "Subject Code":r['subjects']['subject_code'],
            "is_present": bool(r.get('is_present', False))
        })


    df = pd.DataFrame(data)



    summary = (
        df.groupby(['ts_group', 'Time', 'Subject', 'Subject Code'])
        .agg(
            Present_Count = ('is_present', 'sum'),
            Total_Count =('is_present', 'count')
        ).reset_index()

    )

    summary['Attendance Stats'] = (
        summary['Present_Count'].astype(str) + " /"
        + summary['Total_Count'].astype(str) + ' Students'
    )

    display_df = ( summary.sort_values(by='ts_group' ,ascending=False)
                  [['Time', 'Subject', 'Subject Code', 'Attendance Stats']]
                  )
    
    st.dataframe(display_df, width='stretch', hide_index=True)

    # --- Analytics & Visual Charts ---
    st.divider()
    st.subheader("Subject Analytics & Trends")

    # Let teacher choose which subject to analyze
    unique_subjects = df['Subject'].unique()
    selected_analytics_subject = st.selectbox("Select Subject to Analyze Trends", options=unique_subjects)

    if selected_analytics_subject:
        # Filter dataframe for selected subject
        subject_df = df[df['Subject'] == selected_analytics_subject]
        
        # 1. Attendance trend over time
        # Group by ts_group to get session percentages
        trend_summary = (
            subject_df.groupby(['ts_group', 'Time'])
            .agg(
                Present_Count=('is_present', 'sum'),
                Total_Count=('is_present', 'count')
            ).reset_index()
        )
        trend_summary['Attendance Rate (%)'] = (trend_summary['Present_Count'] / trend_summary['Total_Count']) * 100
        trend_summary_sorted = trend_summary.sort_values(by='ts_group')

        # Plot trend chart
        if not trend_summary_sorted.empty:
            st.write(f"Attendance Rate Trend for **{selected_analytics_subject}**:")
            # Format time slightly for the line chart X axis
            chart_data = trend_summary_sorted[['Time', 'Attendance Rate (%)']].copy()
            chart_data.columns = ['Session Time', 'Attendance Rate (%)']
            st.line_chart(chart_data, x='Session Time', y='Attendance Rate (%)')
        else:
            st.info("No session data available to plot trends.")

        # 2. At-risk / Low Attendance Students list (< 75%)
        # Group by student to see their individual attendance in this subject
        student_logs = []
        for r in records:
            if r['subjects']['name'] == selected_analytics_subject and r.get('students'):
                student_logs.append({
                    "Student ID": r['student_id'],
                    "Name": r['students']['name'],
                    "is_present": bool(r.get('is_present', False))
                })
        
        if student_logs:
            student_df = pd.DataFrame(student_logs)
            student_summary = (
                student_df.groupby(['Student ID', 'Name'])
                .agg(
                    Attended=('is_present', 'sum'),
                    Total=('is_present', 'count')
                ).reset_index()
            )
            student_summary['Attendance Rate (%)'] = (student_summary['Attended'] / student_summary['Total']) * 100
            
            # Filter low attendance
            at_risk = student_summary[student_summary['Attendance Rate (%)'] < 75.0]
            
            st.subheader("At-Risk Students (< 75% Attendance)")
            if not at_risk.empty:
                # Format percentages as strings for display
                display_at_risk = at_risk.copy()
                display_at_risk['Attendance Rate (%)'] = display_at_risk['Attendance Rate (%)'].map(lambda x: f"{x:.1f}%")
                st.dataframe(display_at_risk, hide_index=True, width='stretch')
                st.warning(f"There are {len(at_risk)} student(s) below the 75% attendance threshold.")
            else:
                st.success("All students in this subject have 75% or higher attendance!")

    st.divider()
    st.subheader("Manual Attendance Override")
    
    # Sort summary to match chronological order (most recent first)
    summary_sorted = summary.sort_values(by='ts_group', ascending=False)
    
    # Create selector options
    session_options = []
    session_data_map = {}
    
    for idx, row in summary_sorted.iterrows():
        label = f"{row['Subject']} ({row['Subject Code']}) - {row['Time']}"
        session_options.append(label)
        session_data_map[label] = {
            "ts_group": row['ts_group'],
            "subject_name": row['Subject'],
            "subject_code": row['Subject Code']
        }
        
    if session_options:
        selected_session = st.selectbox("Select Class Session to Edit", options=session_options)
        
        if selected_session:
            details = session_data_map[selected_session]
            target_ts_group = details["ts_group"]
            
            # Filter logs matching this session
            session_logs = [
                r for r in records 
                if r.get('timestamp') and r['timestamp'].split(".")[0] == target_ts_group
                and r['subjects']['subject_code'] == details["subject_code"]
            ]
            
            if session_logs:
                override_data = []
                for r in session_logs:
                    override_data.append({
                        "Student ID": r['student_id'],
                        "Student Name": r['students']['name'] if r.get('students') else f"ID: {r['student_id']}",
                        "Present": bool(r.get('is_present', False)),
                        "_raw_timestamp": r['timestamp'],
                        "_raw_subject_id": r['subject_id']
                    })
                
                override_df = pd.DataFrame(override_data)
                
                edited_df = st.data_editor(
                    override_df,
                    column_config={
                        "Present": st.column_config.CheckboxColumn(
                            "Present Status",
                            help="Check to mark student as present, uncheck to mark as absent",
                            default=False
                        )
                    },
                    disabled=["Student ID", "Student Name"],
                    hide_index=True,
                    width="stretch",
                    key="attendance_override_editor"
                )
                
                if st.button("Save Changes", type="primary", key="save_overrides_btn"):
                    import time
                    with st.spinner("Saving changes..."):
                        success_count = 0
                        for idx, row in edited_df.iterrows():
                            orig_row = override_df.iloc[idx]
                            if row["Present"] != orig_row["Present"]:
                                update_attendance_log(
                                    student_id=int(row["Student ID"]),
                                    subject_id=int(row["_raw_subject_id"]),
                                    timestamp=row["_raw_timestamp"],
                                    is_present=bool(row["Present"])
                                )
                                success_count += 1
                        
                        if success_count > 0:
                            st.toast(f"Successfully updated {success_count} attendance records!", icon="✅")
                            time.sleep(1.5)
                            st.rerun()
                        else:
                            st.info("No changes were made to save.")
            else:
                st.info("No student logs found for the selected session.")
    else:
        st.info("No past sessions available for override.")

    st.divider()
    st.subheader("Export Subject Attendance Report")
    
    # Retrieve subjects for the teacher
    teacher_subjects = get_teacher_subjects(teacher_id)
    if teacher_subjects:
        subj_options = {f"{s['name']} ({s['subject_code']})": s for s in teacher_subjects}
        selected_subj_label = st.selectbox("Select Subject to Generate CSV Report", options=list(subj_options.keys()), key="select_subj_report")
        
        if selected_subj_label:
            target_sub = subj_options[selected_subj_label]
            target_sub_id = target_sub['subject_id']
            
            with st.spinner("Generating class report..."):
                # 1. Fetch all enrolled students for this subject
                enrolled_res = supabase.table('subject_students').select("*, students(*)").eq('subject_id', target_sub_id).execute()
                students_list = [node['students'] for node in enrolled_res.data if node.get('students')]
                
                # 2. Fetch all logs for this subject
                logs_res = supabase.table('attendance_logs').select("*").eq('subject_id', target_sub_id).execute()
                subject_logs = logs_res.data
                
                # 3. Calculate unique class session count
                unique_sessions = set(log['timestamp'] for log in subject_logs)
                total_classes = len(unique_sessions)
                
                # Create stats map for each student
                student_attendance = {}
                for log in subject_logs:
                    s_id = log['student_id']
                    student_attendance.setdefault(s_id, []).append(log)
                    
                report_data = []
                for student in students_list:
                    s_id = student['student_id']
                    s_logs = student_attendance.get(s_id, [])
                    
                    # Number of classes student was marked present
                    attended_count = sum(1 for log in s_logs if log.get('is_present'))
                    
                    pct = (attended_count / total_classes * 100) if total_classes > 0 else 0.0
                    
                    report_data.append({
                        "Student ID": s_id,
                        "Name": student['name'],
                        "Section": student.get('section', 'N/A'),
                        "Branch": student.get('branch', 'N/A'),
                        "Year": student.get('year', 'N/A'),
                        "Total Classes": total_classes,
                        "Attended Classes": attended_count,
                        "Attendance %": f"{pct:.1f}%"
                    })
                    
                report_df = pd.DataFrame(report_data)
                
                # Display the preview
                st.write(f"Class Attendance Preview for **{target_sub['name']}** (Total Classes: {total_classes}):")
                st.dataframe(report_df, hide_index=True, width='stretch')
                
                # Provide CSV download link
                csv_data = report_df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label=f"Download Attendance Report (CSV)",
                    data=csv_data,
                    file_name=f"attendance_report_{target_sub['subject_code']}.csv",
                    mime="text/csv",
                    key=f"download_csv_{target_sub_id}"
                )
    else:
        st.info("No subjects found to generate reports.")


def login_teacher(username, password):
    if not username or not password:
        return False
    
    teacher = teacher_login(username, password)

    if teacher:
        st.session_state.user_role ='teacher'
        st.session_state.teacher_data = teacher
        st.session_state.is_logged_in = True
        return True 
    return False

def teacher_screen_login():
    col_nav_1, col_nav_2 = st.columns([2, 1], vertical_alignment='center')
    with col_nav_1:
        header_dashboard()
    with col_nav_2:
        if st.button("Go back to Home", type='secondary', key='loginbackbtn', width='stretch'):
            st.session_state['login_type'] = None
            st.rerun()

    st.space()
    
    with st.container(border=True):
        st.header('Teacher Login')
        st.markdown("<p style='font-size: 0.85rem; color: #6b7280; margin-top: -8px; margin-bottom: 24px;'>Access your course registries and AI scanning dashboards</p>", unsafe_allow_html=True)
        
        teacher_username = st.text_input("Username", placeholder='ananyaroy')
        teacher_pass = st.text_input("Password", type='password', placeholder="Enter your password")

        st.space()
        
        btnc1, btnc2 = st.columns(2)
        with btnc1:
            if st.button('Login', icon=':material/login:', width='stretch', type='primary'):
                if login_teacher(teacher_username, teacher_pass):
                    st.toast("Welcome back!", icon="👋")
                    import time
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error("Invalid username and password combo")
        with btnc2:
            if st.button('Register Instead', type="secondary", icon=':material/person_add:', width='stretch'):
                st.session_state.teacher_login_type = 'register'
                st.rerun()

    footer_dashboard()


def register_teacher(teacher_username, teacher_name, teacher_pass, teacher_pass_confirm):
    if not teacher_username or not teacher_name or not teacher_pass:
        return False, "All Fields are required!"
    if check_teacher_exists(teacher_username):
        return False, "Username already taken"
    if teacher_pass != teacher_pass_confirm:
        return False, "Password doesn't match"
    
    try:
        create_teacher(teacher_username, teacher_pass, teacher_name)
        return True, "Sucessfully Created! Login Now"
    except Exception as e:
        return False, "Unexpected Error!"
    

def teacher_screen_register():
    col_nav_1, col_nav_2 = st.columns([2, 1], vertical_alignment='center')
    with col_nav_1:
        header_dashboard()
    with col_nav_2:
        if st.button("Go back to Home", type='secondary', key='loginbackbtn', width='stretch'):
            st.session_state['login_type'] = None
            st.rerun()

    st.space()
    
    with st.container(border=True):
        st.header('Register Teacher Profile')
        st.markdown("<p style='font-size: 0.85rem; color: #6b7280; margin-top: -8px; margin-bottom: 24px;'>Create an account to manage course subjects and run AI class scans</p>", unsafe_allow_html=True)
        
        teacher_username = st.text_input("Username", placeholder='ananyaroy')
        teacher_name = st.text_input("Name", placeholder='Ananya Roy')
        teacher_pass = st.text_input("Password", type='password', placeholder="Enter password")
        teacher_pass_confirm = st.text_input("Confirm Password", type='password', placeholder="Confirm password")

        st.space()
        
        btnc1, btnc2 = st.columns(2)
        with btnc1:
            if st.button('Register Profile', icon=':material/person_add:', width='stretch', type='primary'):
                success, message = register_teacher(teacher_username, teacher_name, teacher_pass, teacher_pass_confirm)
                if success:
                    st.success(message)
                    import time
                    time.sleep(2)
                    st.session_state.teacher_login_type = "login"
                    st.rerun()
                else:
                    st.error(message)
        with btnc2:
            if st.button('Login Instead', type="secondary", icon=':material/login:', width='stretch'):
                st.session_state.teacher_login_type = 'login'
                st.rerun()

    footer_dashboard()
