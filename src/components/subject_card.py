import streamlit as st

def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <style>
        .subject-card-item {{
            background: #ffffff; 
            border-left: 4px solid #2563eb; 
            padding: 20px; 
            border-radius: 12px; 
            border: 1px solid #e2e8f0; 
            box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05), 0 1px 2px -1px rgba(0, 0, 0, 0.05); 
            margin-bottom: 20px; 
            font-family: 'Inter', sans-serif;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }}
        .subject-card-item:hover {{
            transform: translateY(-2px);
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05), 0 4px 6px -4px rgba(0, 0, 0, 0.05);
        }}
        </style>
        <div class="subject-card-item">
            <h3 style="margin: 0 0 8px 0; color: #0f172a; font-family: 'Inter', sans-serif; font-size: 1.25rem; font-weight: 700;">{name}</h3>
            <p style="color: #64748b; margin: 0 0 12px 0; font-size: 0.9rem; font-family: 'Inter', sans-serif;">
                Code: <span style="background: #f1f5f9; color: #334155; padding: 2px 8px; border-radius: 6px; font-weight: 500; font-size: 0.85rem; font-family: 'Inter', sans-serif;">{code}</span> | Section: {section}
            </p>
        """
    
    if stats:
        html += """
        <div style="display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 4px;">
        """
        for icon, label, value in stats:
            # Check if there is an icon to draw
            icon_content = f"{icon} " if icon else ""
            html += f'<div style="background: #f8fafc; color: #475569; padding: 4px 10px; border-radius: 6px; border: 1px solid #e2e8f0; font-size: 0.8rem; font-weight: 500; font-family: \'Inter\', sans-serif;">{icon_content}<b style="color: #0f172a">{value}</b> {label}</div>'
        
        html += "</div>"

    html += "</div>"

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
