import streamlit as st
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home, style_premium_landing_page

def home_screen():
    # Load base layouts and specific SaaS landing styles
    style_base_layout()
    style_background_home()
    style_premium_landing_page()

    # 1. Sticky Navigation Bar
    st.html("""
        <div class="saas-navbar">
            <div class="navbar-logo-container">
                <span class="material-symbols-outlined" style="color: #2563eb; font-size: 1.5rem; font-weight: 700;">auto_awesome</span>
                <div class="navbar-logo-text">SNAP<span>CLASS</span></div>
            </div>
            <div class="navbar-links">
                <a href="#features">Features</a>
                <a href="#how-it-works">How It Works</a>
                <a href="#why">Why SnapClass</a>
                <a href="#portals">Portals</a>
            </div>
            <a href="#portals" class="navbar-cta">Get Started</a>
        </div>
        <div class="main-content-offset"></div>
    """)

    # 2. Hero Section
    st.html("""
        <div class="hero-grid">
            <div class="hero-pitch-side">
                <h1 class="hero-title-large">AI-Powered Classroom <span>Attendance</span> in Seconds</h1>
                <p class="hero-subtitle-large">
                    Eliminate manual roll calls with AI-powered Face Recognition, Voice Verification, 
                    Attendance Analytics, and Smart Reports—all unified in one modern SaaS platform.
                </p>
                <div class="hero-ctas">
                    <a href="#portals" class="navbar-cta" style="padding: 0.75rem 1.5rem; font-size: 0.95rem;">Get Started</a>
                    <a href="#features" class="navbar-cta" style="padding: 0.75rem 1.5rem; font-size: 0.95rem; background: #ffffff; color: #4b5563 !important; border: 1px solid #e2e8f0; box-shadow: none;">Explore Features</a>
                </div>
            </div>
            <div class="hero-mockup-side">
                <div class="dashboard-mockup">
                    <div class="mockup-header">
                        <div class="mockup-dot red"></div>
                        <div class="mockup-dot yellow"></div>
                        <div class="mockup-dot green"></div>
                        <span style="font-size: 0.75rem; color: #94a3b8; font-weight: 600; margin-left: 8px; font-family: 'Inter', sans-serif;">SnapClass Scanner Engine</span>
                    </div>
                    <div class="mockup-content">
                        <div class="mockup-card-ui" style="grid-column: span 2;">
                            <div style="font-size: 0.75rem; font-weight: 700; color: #0f172a; margin-bottom: 8px;">Computer Vision Frame Detections</div>
                            <div class="mockup-scan-overlay">
                                <div class="mockup-scan-line"></div>
                                <div style="width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; gap: 16px; padding: 12px; box-sizing: border-box;">
                                    <div style="width: 80px; height: 110px; background: #cbd5e1; border-radius: 8px; position: relative; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);">
                                        <div class="mockup-box-outline" style="top: 15px; left: 15px; width: 50px; height: 50px;"></div>
                                        <span style="position: absolute; bottom: 4px; left: 4px; font-size: 0.6rem; color: #ffffff; background: #22c55e; padding: 1px 4px; border-radius: 2px; font-weight: 700;">98.2% Match</span>
                                    </div>
                                    <div style="width: 80px; height: 110px; background: #cbd5e1; border-radius: 8px; position: relative; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);">
                                        <div class="mockup-box-outline" style="top: 20px; left: 10px; width: 60px; height: 50px; border-color: #ef4444; background: rgba(239, 68, 68, 0.1);"></div>
                                        <span style="position: absolute; bottom: 4px; left: 4px; font-size: 0.6rem; color: #ffffff; background: #ef4444; padding: 1px 4px; border-radius: 2px; font-weight: 700;">Unrecognized</span>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="mockup-card-ui">
                            <div style="font-size: 0.7rem; font-weight: 600; color: #64748b;">Scan Rate Accuracy</div>
                            <div style="font-size: 1.5rem; font-weight: 800; color: #22c55e; margin-top: 2px;">99.4%</div>
                        </div>
                        <div class="mockup-card-ui">
                            <div style="font-size: 0.7rem; font-weight: 600; color: #64748b;">Processing Speed</div>
                            <div style="font-size: 1.5rem; font-weight: 800; color: #2563eb; margin-top: 2px;">0.4s / img</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    """)

    st.space()
    st.divider()

    # 3. Feature Section
    st.html("""
        <div id="features" style="padding-top: 2rem;">
            <p style="text-transform: uppercase; font-size: 0.75rem; font-weight: 700; color: #2563eb; text-align: center; letter-spacing: 0.05em; margin-bottom: 0.5rem;">Robust Architecture</p>
            <h2 style="text-align: center; font-size: 2.25rem; font-weight: 800; color: #0f172a; margin-bottom: 3rem;">SaaS Features Configured for Scale</h2>
        </div>
    """)

    col_f1, col_f2, col_f3 = st.columns(3)
    with col_f1:
        st.html("""
            <div class="saas-feature-card">
                <div class="feature-gradient-icon">
                    <span class="material-symbols-outlined" style="font-size: 1.5rem;">photo_camera</span>
                </div>
                <h3 style="font-size: 1.1rem; font-weight: 700; color: #0f172a; margin: 0 0 0.5rem 0;">AI Face Recognition</h3>
                <p style="font-size: 0.85rem; color: #64748b; line-height: 1.5; margin: 0;">Detect multiple student faces in group classroom photos using distance-matching face encodings.</p>
            </div>
        """)
        st.space()
        st.html("""
            <div class="saas-feature-card">
                <div class="feature-gradient-icon" style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(52, 211, 153, 0.05) 100%); color: #10b981;">
                    <span class="material-symbols-outlined" style="font-size: 1.5rem;">menu_book</span>
                </div>
                <h3 style="font-size: 1.1rem; font-weight: 700; color: #0f172a; margin: 0 0 0.5rem 0;">Subject Management</h3>
                <p style="font-size: 0.85rem; color: #64748b; line-height: 1.5; margin: 0;">Create individual subjects, configure directories, and share student join codes.</p>
            </div>
        """)

    with col_f2:
        st.html("""
            <div class="saas-feature-card">
                <div class="feature-gradient-icon" style="background: linear-gradient(135deg, rgba(245, 158, 11, 0.1) 0%, rgba(251, 191, 36, 0.05) 100%); color: #f59e0b;">
                    <span class="material-symbols-outlined" style="font-size: 1.5rem;">mic</span>
                </div>
                <h3 style="font-size: 1.1rem; font-weight: 700; color: #0f172a; margin: 0 0 0.5rem 0;">Voice Verification</h3>
                <p style="font-size: 0.85rem; color: #64748b; line-height: 1.5; margin: 0;">Perform speaker identity checks using voice enrollment records to prevent proxies.</p>
            </div>
        """)
        st.space()
        st.html("""
            <div class="saas-feature-card">
                <div class="feature-gradient-icon" style="background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(129, 140, 248, 0.05) 100%); color: #6366f1;">
                    <span class="material-symbols-outlined" style="font-size: 1.5rem;">database</span>
                </div>
                <h3 style="font-size: 1.1rem; font-weight: 700; color: #0f172a; margin: 0 0 0.5rem 0;">Interactive Review</h3>
                <p style="font-size: 0.85rem; color: #64748b; line-height: 1.5; margin: 0;">Confirm and manually check/uncheck results inside tables before database commits.</p>
            </div>
        """)

    with col_f3:
        st.html("""
            <div class="saas-feature-card">
                <div class="feature-gradient-icon" style="background: linear-gradient(135deg, rgba(239, 68, 68, 0.1) 0%, rgba(248, 113, 113, 0.05) 100%); color: #ef4444;">
                    <span class="material-symbols-outlined" style="font-size: 1.5rem;">analytics</span>
                </div>
                <h3 style="font-size: 1.1rem; font-weight: 700; color: #0f172a; margin: 0 0 0.5rem 0;">Analytics Dashboards</h3>
                <p style="font-size: 0.85rem; color: #64748b; line-height: 1.5; margin: 0;">Plot historical compliance trends and display warning metrics for low compliance.</p>
            </div>
        """)
        st.space()
        st.html("""
            <div class="saas-feature-card">
                <div class="feature-gradient-icon" style="background: linear-gradient(135deg, rgba(107, 114, 128, 0.1) 0%, rgba(156, 163, 175, 0.05) 100%); color: #6b7280;">
                    <span class="material-symbols-outlined" style="font-size: 1.5rem;">download</span>
                </div>
                <h3 style="font-size: 1.1rem; font-weight: 700; color: #0f172a; margin: 0 0 0.5rem 0;">Smart CSV Reports</h3>
                <p style="font-size: 0.85rem; color: #64748b; line-height: 1.5; margin: 0;">Export structured classroom attendance registers into formatted spreadsheets.</p>
            </div>
        """)

    st.space()
    st.divider()

    # 4. How It Works Section
    st.html("""
        <div style="padding-top: 2rem;">
            <p style="text-transform: uppercase; font-size: 0.75rem; font-weight: 700; color: #2563eb; text-align: center; letter-spacing: 0.05em; margin-bottom: 0.5rem;">How It Works</p>
            <h2 style="text-align: center; font-size: 2.25rem; font-weight: 800; color: #0f172a; margin-bottom: 1rem;">Simple Steps to Seamless Roll Call</h2>
            
            <div class="timeline-container" id="how-it-works">
                <div class="timeline-step">
                    <div class="timeline-circle">1</div>
                    <div class="timeline-line"></div>
                    <p class="timeline-step-title">Create Subject</p>
                    <p class="timeline-step-desc">Teachers set up subjects and generate join codes.</p>
                </div>
                <div class="timeline-step">
                    <div class="timeline-circle">2</div>
                    <div class="timeline-line"></div>
                    <p class="timeline-step-title">Students Join</p>
                    <p class="timeline-step-desc">Students enroll via shared code directories.</p>
                </div>
                <div class="timeline-step">
                    <div class="timeline-circle">3</div>
                    <div class="timeline-line"></div>
                    <p class="timeline-step-title">Enroll Profiles</p>
                    <p class="timeline-step-desc">Students upload face/voice biometrics.</p>
                </div>
                <div class="timeline-step">
                    <div class="timeline-circle">4</div>
                    <div class="timeline-line"></div>
                    <p class="timeline-step-title">Snap Class Photo</p>
                    <p class="timeline-step-desc">Teachers capture photo of the classroom.</p>
                </div>
                <div class="timeline-step">
                    <div class="timeline-circle">5</div>
                    <div class="timeline-line"></div>
                    <p class="timeline-step-title">AI Detects</p>
                    <p class="timeline-step-desc">Matching algorithms log students in 0.4s.</p>
                </div>
                <div class="timeline-step">
                    <div class="timeline-circle">6</div>
                    <p class="timeline-step-title">Database Sync</p>
                    <p class="timeline-step-desc">Confirm edits and log attendance safely.</p>
                </div>
            </div>
        </div>
    """)

    st.space()
    st.divider()

    # 5. Why SnapClass Section
    st.html("""
        <div class="hero-grid" id="why" style="padding-top: 2rem; margin-bottom: 2rem;">
            <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 16px; padding: 24px; box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05); display: flex; flex-direction: column; justify-content: center;">
                <div style="font-size: 0.85rem; font-weight: 700; color: #0f172a; margin-bottom: 16px; font-family: 'Inter', sans-serif;">Classroom Roll Call Efficiency Comparison</div>
                <div style="height: 180px; display: flex; align-items: flex-end; gap: 24px; padding: 10px 20px; border-bottom: 2px solid #e2e8f0;">
                    <div style="flex: 1; height: 35%; background: #94a3b8; border-radius: 6px 6px 0 0; text-align: center; color: #ffffff; font-size: 0.75rem; font-weight: 600; padding-top: 8px;">15 Min (Manual)</div>
                    <div style="flex: 1; height: 95%; background: linear-gradient(180deg, #2563eb, #3b82f6); border-radius: 6px 6px 0 0; text-align: center; color: #ffffff; font-size: 0.75rem; font-weight: 600; padding-top: 8px;">3 Sec (AI)</div>
                </div>
            </div>
            <div>
                <h2 style="font-size: 2.25rem; font-weight: 800; color: #0f172a; margin-bottom: 1.5rem; font-family: 'Inter', sans-serif;">Why Choose SnapClass?</h2>
                <div class="benefits-item">
                    <div class="benefit-check-circle">✓</div>
                    <div>
                        <p class="benefit-text-title">AI-Powered Efficiency</p>
                        <p class="benefit-text-desc">Saves precious minutes of lecture time so you can focus entirely on teaching.</p>
                    </div>
                </div>
                <div class="benefits-item">
                    <div class="benefit-check-circle">✓</div>
                    <div>
                        <p class="benefit-text-title">Biometric Fraud Prevention</p>
                        <p class="benefit-text-desc">Unique voice prints and facial recognition checks prevent attendance spoofing.</p>
                    </div>
                </div>
                <div class="benefits-item">
                    <div class="benefit-check-circle">✓</div>
                    <div>
                        <p class="benefit-text-title">Detailed Compliance Reports</p>
                        <p class="benefit-text-desc">Automated alerts point out students falling under the required 75% thresholds.</p>
                    </div>
                </div>
            </div>
        </div>
    """)

    st.space()
    st.divider()

    # 6. Portal Selection Section
    st.html("""
        <div id="portals" style="padding-top: 2rem;">
            <p style="text-transform: uppercase; font-size: 0.75rem; font-weight: 700; color: #2563eb; text-align: center; letter-spacing: 0.05em; margin-bottom: 0.5rem;">Access Portals</p>
            <h2 style="text-align: center; font-size: 2.25rem; font-weight: 800; color: #0f172a; margin-bottom: 3rem;">Ready to Enter SnapClass?</h2>
        </div>
    """)

    col_p1, col_p2 = st.columns(2, gap="large")

    with col_p1:
        st.html("""
            <div class="premium-portal-card">
                <div class="portal-card-gradient-top"></div>
                <div class="portal-icon-box">
                    <span class="material-symbols-outlined" style="font-size: 2rem;">school</span>
                </div>
                <h3 style="margin: 0 0 8px 0; color: #0f172a; font-family: 'Inter', sans-serif; font-size: 1.5rem; font-weight: 700;">Student Portal</h3>
                <p style="color: #6b7280; font-size: 0.9rem; margin: 0 0 20px 0; line-height: 1.5;">Register your biometric details, enroll in new courses using subject join codes, and view your compliance progress dashboards.</p>
                <div style="flex-grow: 1;">
                    <ul class="portal-list" style="margin-bottom: 24px; list-style: none; padding: 0;">
                        <li style="padding: 6px 0; border-top: 1px solid #f1f5f9; font-size: 0.85rem; color: #4b5563;">• Register account with face photo & voice prints</li>
                        <li style="padding: 6px 0; border-top: 1px solid #f1f5f9; font-size: 0.85rem; color: #4b5563;">• Join class subjects via quick share codes</li>
                        <li style="padding: 6px 0; border-top: 1px solid #f1f5f9; font-size: 0.85rem; color: #4b5563;">• Check attendance history and warning alerts</li>
                    </ul>
                </div>
            </div>
        """)
        st.space()
        if st.button("Enter Student Portal", type="primary", width="stretch", key="home_student_btn"):
            st.session_state["login_type"] = "student"
            st.rerun()

    with col_p2:
        st.html("""
            <div class="premium-portal-card">
                <div class="portal-card-gradient-top" style="background: linear-gradient(90deg, #10b981, #34d399);"></div>
                <div class="portal-icon-box" style="color: #10b981;">
                    <span class="material-symbols-outlined" style="font-size: 2rem;">co_present</span>
                </div>
                <h3 style="margin: 0 0 8px 0; color: #0f172a; font-family: 'Inter', sans-serif; font-size: 1.5rem; font-weight: 700;">Teacher Portal</h3>
                <p style="color: #6b7280; font-size: 0.9rem; margin: 0 0 20px 0; line-height: 1.5;">Manage course enrollments, execute bulk AI facial recognition or voice analysis attendance scans, and review database logs.</p>
                <div style="flex-grow: 1;">
                    <ul class="portal-list" style="margin-bottom: 24px; list-style: none; padding: 0;">
                        <li style="padding: 6px 0; border-top: 1px solid #f1f5f9; font-size: 0.85rem; color: #4b5563;">• Take bulk attendance using face scan uploads</li>
                        <li style="padding: 6px 0; border-top: 1px solid #f1f5f9; font-size: 0.85rem; color: #4b5563;">• Run voice matches using classroom recording files</li>
                        <li style="padding: 6px 0; border-top: 1px solid #f1f5f9; font-size: 0.85rem; color: #4b5563;">• Export records directly as Excel/CSV sheets</li>
                    </ul>
                </div>
            </div>
        """)
        st.space()
        if st.button("Enter Teacher Portal", type="primary", width="stretch", key="home_teacher_btn"):
            st.session_state["login_type"] = "teacher"
            st.rerun()

    st.space()
    footer_home()
