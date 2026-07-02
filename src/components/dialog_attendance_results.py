import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase
import time
from src.database.db import create_attendance

def show_attendance_result(df, logs):
    st.write('Please review and correct attendance before confirming.')
    
    # Display annotated images if available in the session state
    if st.session_state.get('annotated_attendance_images'):
        st.subheader("Annotated Detections")
        for idx, img in enumerate(st.session_state.annotated_attendance_images):
            st.image(img, caption=f"Analyzed Photo {idx+1}", width='stretch')
            
    st.subheader("Attendance Records")
    
    # Enable editing of the "Present" column in the dataframe
    edited_df = st.data_editor(
        df,
        column_config={
            "Present": st.column_config.CheckboxColumn(
                "Present Status",
                help="Toggle attendance status",
                default=False
            )
        },
        disabled=["Name", "ID", "Source"],
        hide_index=True,
        width='stretch',
        key="attendance_review_editor"
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button('Discard', width='stretch'):
            st.session_state.voice_attendance_results = None
            st.session_state.attendance_images = []
            st.session_state.annotated_attendance_images = []
            st.rerun()

    with col2:
        if st.button('Confirm & Save', width='stretch', type='primary'):
            try:
                # Update the logs list with edited values from the data editor
                updated_logs = []
                for idx, row in edited_df.iterrows():
                    orig_log = logs[idx]
                    orig_log['is_present'] = bool(row['Present'])
                    updated_logs.append(orig_log)
                
                create_attendance(updated_logs)
                st.toast("Attendance taken successfully!")
                st.session_state.attendance_images = []
                st.session_state.annotated_attendance_images = []
                st.session_state.voice_attendance_results = None
                st.rerun()
            except Exception as e:
                st.error(f'Sync failed: {str(e)}')

@st.dialog("Attendance Reports")
def attendance_result_dialog(df, logs):
    show_attendance_result(df, logs)

