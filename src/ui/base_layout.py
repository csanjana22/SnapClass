import streamlit as st
import textwrap

# Monkey-patch st.space to provide a clean visual spacer fallback
if not hasattr(st, "space"):
    st.space = lambda: st.markdown("<div style='margin: 1rem 0;'></div>", unsafe_allow_html=True)

def style_background_home():
    st.markdown(textwrap.dedent("""
        <style>
            .stApp {
                background: #f8fafc !important; /* Slate-50 background */
            }
        </style>
        """), unsafe_allow_html=True)


def style_landing_page():
    st.markdown(textwrap.dedent("""
        <style>
            .block-container {
                max-width: 1100px !important;
            }

            .hero-section {
                text-align: center;
                padding: 4rem 1rem 3rem;
            }

            .hero-title {
                font-family: 'Inter', system-ui, -apple-system, sans-serif;
                font-size: 2.75rem;
                font-weight: 800;
                color: #0f172a;
                margin: 0;
                letter-spacing: -0.04em;
                line-height: 1.1;
            }

            .hero-tagline {
                font-family: 'Inter', system-ui, -apple-system, sans-serif;
                font-size: 1.1rem;
                color: #4b5563;
                margin: 1rem auto 0;
                max-width: 600px;
                line-height: 1.6;
            }

            .portal-card {
                background: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 12px;
                padding: 2rem;
                height: 100%;
                box-sizing: border-box;
                box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05), 0 1px 2px -1px rgba(0, 0, 0, 0.05);
                transition: transform 0.2s ease, box-shadow 0.2s ease;
            }
            
            .portal-card:hover {
                transform: translateY(-2px);
                box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05), 0 4px 6px -4px rgba(0, 0, 0, 0.05);
            }

            .portal-title {
                font-family: 'Inter', system-ui, sans-serif;
                font-size: 1.25rem;
                font-weight: 700;
                color: #0f172a;
                margin: 0 0 0.5rem 0;
            }

            .portal-desc {
                font-family: 'Inter', system-ui, sans-serif;
                font-size: 0.875rem;
                color: #6b7280;
                margin: 0 0 1.25rem 0;
                line-height: 1.5;
            }

            .portal-list {
                margin: 0;
                padding: 0;
                list-style: none;
            }

            .portal-list li {
                font-family: 'Inter', system-ui, sans-serif;
                font-size: 0.875rem;
                color: #4b5563;
                padding: 0.4rem 0;
                border-top: 1px solid #f1f5f9;
            }

            .portal-list li:first-child {
                border-top: none;
            }
        </style>
        """), unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown(textwrap.dedent("""
        <style>
            .stApp {
                background: #f8fafc !important; /* Slate-50 background */
            }
        </style>
        """), unsafe_allow_html=True)


def style_base_layout():
    st.markdown(textwrap.dedent("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

            #MainMenu, footer, header {
                visibility: hidden;
            }

            .block-container {
                padding-top: 2rem !important;
                max-width: 1200px !important;
            }

            h1 {
                font-family: 'Inter', system-ui, -apple-system, sans-serif !important;
                font-size: 2.25rem !important;
                font-weight: 800 !important;
                color: #0f172a !important;
                letter-spacing: -0.03em !important;
                line-height: 1.2 !important;
                margin-bottom: 0.5rem !important;
            }

            h2 {
                font-family: 'Inter', system-ui, -apple-system, sans-serif !important;
                font-size: 1.5rem !important;
                font-weight: 700 !important;
                color: #0f172a !important;
                letter-spacing: -0.02em !important;
                line-height: 1.3 !important;
                margin-bottom: 0.5rem !important;
            }

            h3, h4, p, label, li, td, th {
                font-family: 'Inter', system-ui, -apple-system, sans-serif !important;
                color: #4b5563 !important;
            }

            span[data-testid="stIcon"],
            .notranslate,
            [class*="material-"] {
                font-family: 'Material Symbols Outlined', 'Material Symbols Rounded', 'Material Symbols Sharp', 'Material Icons' !important;
                color: inherit !important;
            }

            h3 {
                font-weight: 600 !important;
                font-size: 1.15rem !important;
                color: #0f172a !important;
            }

            /* Buttons Redesign */
            button {
                border-radius: 8px !important;
                background-color: #2563eb !important; /* Primary Blue */
                color: #ffffff !important;
                font-family: 'Inter', system-ui, -apple-system, sans-serif !important;
                font-weight: 500 !important;
                font-size: 0.875rem !important;
                padding: 0.5rem 1rem !important;
                border: 1px solid #2563eb !important;
                box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05) !important;
                transition: all 0.2s ease-in-out !important;
            }

            button:hover {
                background-color: #1d4ed8 !important;
                border-color: #1d4ed8 !important;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.08), 0 2px 4px -2px rgba(0, 0, 0, 0.08) !important;
                transform: translateY(-1px) !important;
            }
            
            button:active {
                transform: translateY(0px) !important;
            }

            button[kind="secondary"] {
                background-color: #ffffff !important;
                color: #4b5563 !important;
                border: 1px solid #e2e8f0 !important;
            }

            button[kind="secondary"]:hover {
                background-color: #f8fafc !important;
                color: #0f172a !important;
                border-color: #cbd5e1 !important;
                transform: translateY(-1px) !important;
            }

            button[kind="tertiary"] {
                background-color: transparent !important;
                color: #6b7280 !important;
                border: 1px solid transparent !important;
                box-shadow: none !important;
            }

            button[kind="tertiary"]:hover {
                background-color: #f1f5f9 !important;
                color: #1f2937 !important;
                transform: translateY(-1px) !important;
            }

            /* Inputs & Forms Redesign */
            .stTextInput>div>div>input, .stSelectbox select, .stDateInput>div>div>input, .stTimeInput>div>div>input {
                border-radius: 8px !important;
                border: 1px solid #e2e8f0 !important;
                background-color: #ffffff !important;
                color: #0f172a !important;
                font-family: 'Inter', sans-serif !important;
                font-size: 0.875rem !important;
                padding: 0.5rem 0.75rem !important;
                box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05) !important;
                transition: border-color 0.2s ease-in-out, box-shadow 0.2s ease-in-out !important;
            }
            
            .stTextInput>div>div>input:focus, .stSelectbox select:focus {
                border-color: #3b82f6 !important;
                box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15) !important;
            }

            hr {
                border-color: #e2e8f0 !important;
                margin: 2rem 0 !important;
            }

            /* Metrics Cards Redesign */
            [data-testid="stMetric"] {
                background: #ffffff;
                padding: 1.25rem;
                border: 1px solid #e2e8f0;
                border-radius: 12px;
                box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05), 0 1px 2px -1px rgba(0, 0, 0, 0.05);
            }
            
            [data-testid="stMetricLabel"] {
                font-family: 'Inter', sans-serif !important;
                font-size: 0.875rem !important;
                font-weight: 500 !important;
                color: #6b7280 !important;
            }
            
            [data-testid="stMetricValue"] {
                font-family: 'Inter', sans-serif !important;
                font-size: 1.75rem !important;
                font-weight: 700 !important;
                color: #0f172a !important;
            }
        </style>
        """), unsafe_allow_html=True)


def style_premium_landing_page():
    st.markdown(textwrap.dedent("""
        <style>
            /* Sticky Navigation Bar Styling */
            .saas-navbar {
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                z-index: 9999;
                background: rgba(248, 250, 252, 0.8) !important;
                backdrop-filter: blur(12px) !important;
                -webkit-backdrop-filter: blur(12px) !important;
                border-bottom: 1px solid #e5e7eb;
                padding: 0.75rem 2rem;
                display: flex;
                align-items: center;
                justify-content: space-between;
                box-sizing: border-box;
                font-family: 'Inter', sans-serif;
            }
            .navbar-logo-container {
                display: flex;
                align-items: center;
                gap: 8px;
            }
            .navbar-logo-text {
                font-weight: 800;
                font-size: 1.25rem;
                color: #0f172a;
                letter-spacing: -0.03em;
            }
            .navbar-logo-text span {
                color: #2563eb;
            }
            .navbar-links {
                display: flex;
                gap: 24px;
            }
            .navbar-links a {
                color: #4b5563 !important;
                text-decoration: none !important;
                font-size: 0.875rem;
                font-weight: 500;
                transition: color 0.15s ease;
            }
            .navbar-links a:hover {
                color: #2563eb !important;
            }
            .navbar-cta {
                background: #2563eb;
                color: #ffffff !important;
                padding: 0.5rem 1rem;
                border-radius: 8px;
                font-size: 0.875rem;
                font-weight: 500;
                text-decoration: none !important;
                box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
                transition: background 0.15s ease, transform 0.1s ease;
            }
            .navbar-cta:hover {
                background: #1d4ed8;
                transform: translateY(-1px);
            }

            /* Adjust container spacing since navbar is fixed */
            .main-content-offset {
                margin-top: 4.5rem;
            }

            /* Hero Grid & Dashboard Mockup Styling */
            .hero-grid {
                display: grid;
                grid-template-columns: 1.1fr 0.9fr;
                gap: 2.5rem;
                align-items: center;
                padding: 3rem 0;
            }
            @media (max-width: 992px) {
                .hero-grid {
                    grid-template-columns: 1fr;
                    text-align: center;
                }
            }
            .hero-title-large {
                font-family: 'Inter', sans-serif;
                font-size: 3.5rem;
                font-weight: 800;
                color: #0f172a;
                line-height: 1.1;
                letter-spacing: -0.04em;
                margin-bottom: 1.25rem;
            }
            .hero-title-large span {
                background: linear-gradient(135deg, #2563eb 0%, #3b82f6 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            .hero-subtitle-large {
                font-size: 1.15rem;
                color: #4b5563;
                line-height: 1.6;
                margin-bottom: 2rem;
            }
            .hero-ctas {
                display: flex;
                gap: 12px;
            }
            @media (max-width: 992px) {
                .hero-ctas {
                    justify-content: center;
                }
            }

            /* Dashboard Mockup Graphics */
            .dashboard-mockup {
                position: relative;
                width: 100%;
                height: 380px;
                background: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 16px;
                box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.05), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
                overflow: hidden;
                font-family: 'Inter', sans-serif;
                animation: mockupFloat 6s ease-in-out infinite;
            }
            @keyframes mockupFloat {
                0%, 100% { transform: translateY(0); }
                50% { transform: translateY(-8px); }
            }
            .mockup-header {
                height: 48px;
                border-bottom: 1px solid #f1f5f9;
                display: flex;
                align-items: center;
                padding: 0 16px;
                gap: 8px;
            }
            .mockup-dot {
                width: 10px;
                height: 10px;
                border-radius: 50%;
                background: #cbd5e1;
            }
            .mockup-dot.red { background: #ef4444; }
            .mockup-dot.yellow { background: #f59e0b; }
            .mockup-dot.green { background: #22c55e; }
            
            .mockup-content {
                padding: 16px;
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 12px;
            }
            .mockup-card-ui {
                background: #ffffff;
                border: 1px solid #f1f5f9;
                border-radius: 12px;
                padding: 12px;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.02), 0 2px 4px -1px rgba(0, 0, 0, 0.01);
            }
            .mockup-scan-overlay {
                position: relative;
                width: 100%;
                height: 180px;
                background: #f8fafc;
                border-radius: 8px;
                overflow: hidden;
                display: flex;
                align-items: center;
                justify-content: center;
                border: 1px dashed #cbd5e1;
            }
            .mockup-box-outline {
                position: absolute;
                border: 2px solid #22c55e;
                border-radius: 4px;
                background: rgba(34, 197, 94, 0.1);
            }
            .mockup-scan-line {
                position: absolute;
                width: 100%;
                height: 2px;
                background: linear-gradient(90deg, transparent, #2563eb, transparent);
                top: 0;
                animation: scanMove 3s linear infinite;
            }
            @keyframes scanMove {
                0% { top: 0%; }
                50% { top: 100%; }
                100% { top: 0%; }
            }

            /* Responsive SaaS Feature Cards */
            .saas-feature-card {
                background: #ffffff;
                border: 1px solid #e5e7eb;
                border-radius: 16px;
                padding: 2rem;
                box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05);
                transition: transform 0.2s ease, box-shadow 0.2s ease;
                height: 100%;
            }
            .saas-feature-card:hover {
                transform: translateY(-4px);
                box-shadow: 0 12px 20px -3px rgba(0, 0, 0, 0.05), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
            }
            .feature-gradient-icon {
                width: 44px;
                height: 44px;
                border-radius: 10px;
                background: linear-gradient(135deg, rgba(37, 99, 235, 0.1) 0%, rgba(59, 130, 246, 0.05) 100%);
                display: flex;
                align-items: center;
                justify-content: center;
                margin-bottom: 1.25rem;
                color: #2563eb;
            }

            /* Timeline process alignment */
            .timeline-container {
                display: flex;
                align-items: center;
                justify-content: space-between;
                position: relative;
                margin: 4rem 0;
                flex-wrap: wrap;
                gap: 1.5rem;
            }
            @media (max-width: 768px) {
                .timeline-container {
                    flex-direction: column;
                    gap: 2rem;
                }
            }
            .timeline-step {
                flex: 1;
                min-width: 160px;
                text-align: center;
                position: relative;
                display: flex;
                flex-direction: column;
                align-items: center;
            }
            .timeline-circle {
                width: 48px;
                height: 48px;
                border-radius: 50%;
                background: #ffffff;
                border: 2px solid #2563eb;
                display: flex;
                align-items: center;
                justify-content: center;
                font-weight: 700;
                color: #2563eb;
                box-shadow: 0 4px 6px -1px rgba(37, 99, 235, 0.1);
                transition: transform 0.2s ease;
                z-index: 2;
            }
            .timeline-step:hover .timeline-circle {
                transform: scale(1.1);
            }
            .timeline-line {
                position: absolute;
                top: 24px;
                left: 50%;
                width: 100%;
                height: 2px;
                background: #e5e7eb;
                z-index: 1;
            }
            @media (max-width: 768px) {
                .timeline-line {
                    display: none;
                }
            }
            .timeline-step:last-child .timeline-line {
                display: none;
            }
            .timeline-step-title {
                font-size: 0.875rem;
                font-weight: 600;
                color: #0f172a;
                margin-top: 1rem;
            }
            .timeline-step-desc {
                font-size: 0.75rem;
                color: #6b7280;
                margin-top: 4px;
                max-width: 130px;
            }

            /* Portal Premium Cards Styling */
            .premium-portal-card {
                background: #ffffff;
                border: 1px solid #e5e7eb;
                border-radius: 16px;
                padding: 2.5rem;
                position: relative;
                overflow: hidden;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.04);
                transition: transform 0.25s ease, box-shadow 0.25s ease;
                display: flex;
                flex-direction: column;
                height: 100%;
            }
            .premium-portal-card:hover {
                transform: translateY(-4px) scale(1.01);
                box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.05), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
            }
            .portal-card-gradient-top {
                position: absolute;
                top: 0;
                left: 0;
                width: 100%;
                height: 4px;
                background: linear-gradient(90deg, #2563eb, #3b82f6);
            }
            .portal-icon-box {
                width: 56px;
                height: 56px;
                border-radius: 12px;
                background: #f8fafc;
                border: 1px solid #e2e8f0;
                display: flex;
                align-items: center;
                justify-content: center;
                margin-bottom: 1.5rem;
                color: #2563eb;
            }

            /* Checklist benefits list */
            .benefits-item {
                display: flex;
                align-items: flex-start;
                gap: 12px;
                margin-bottom: 1rem;
            }
            .benefit-check-circle {
                width: 20px;
                height: 20px;
                border-radius: 50%;
                background: rgba(34, 197, 94, 0.1);
                color: #22c55e;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 0.75rem;
                margin-top: 2px;
            }
            .benefit-text-title {
                font-weight: 600;
                color: #0f172a;
                margin: 0;
            }
            .benefit-text-desc {
                font-size: 0.875rem;
                color: #6b7280;
                margin: 2px 0 0 0;
            }
        </style>
        """), unsafe_allow_html=True)
