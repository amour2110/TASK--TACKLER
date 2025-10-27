import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime, timedelta
import time
import calendar as cal
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS to match the original design
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Segoe+UI:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .main .block-container {
        padding: 0;
        max-width: 100%;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display:none;}
    div[data-testid="stToolbar"] {display:none;}
    
    /* Background */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
    }
    
    /* Sidebar Styles */
    .css-1d391kg {
        background: white;
        box-shadow: 0 0 25px rgba(0,0,0,0.1);
        padding: 25px 20px;
    }
    
    /* Main Content Area */
    .main .block-container {
        padding: 25px;
        background: transparent;
    }
    
    /* Header Styles */
    .header-container {
        background: white;
        padding: 15px 30px;
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 25px;
    }
    
    .page-title {
        font-size: 28px;
        font-weight: 700;
        color: #333;
        margin: 0;
    }
    
    .user-profile {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 8px 15px;
        background: #f8f9fa;
        border-radius: 25px;
        cursor: pointer;
    }
    
    .user-avatar {
        width: 35px;
        height: 35px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-size: 14px;
    }
    
    .user-name {
        font-weight: 600;
        color: #333;
    }
    
    /* Card Styles */
    .card {
        background: white;
        border-radius: 15px;
        padding: 25px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        margin-bottom: 25px;
    }
    
    .card-title {
        font-size: 20px;
        font-weight: 600;
        color: #333;
        margin-bottom: 20px;
        padding-bottom: 10px;
        border-bottom: 2px solid #f8f9fa;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    /* Dashboard Grid */
    .dashboard-grid {
        display: grid;
        grid-template-columns: 2fr 1fr;
        gap: 25px;
    }
    
    .left-column, .right-column {
        display: flex;
        flex-direction: column;
        gap: 25px;
    }
    
    /* Deadline Items */
    .deadline-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 15px 0;
        border-bottom: 1px solid #e9ecef;
    }
    
    .deadline-item:last-child {
        border-bottom: none;
    }
    
    .deadline-info {
        display: flex;
        flex-direction: column;
        gap: 5px;
    }
    
    .deadline-subject {
        font-weight: 600;
        color: #333;
    }
    
    .deadline-date {
        font-size: 14px;
        color: #6c757d;
    }
    
    .deadline-badge {
        background: #ff6b6b;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    /* Study History Table */
    .study-table {
        width: 100%;
        border-collapse: collapse;
    }
    
    .study-table th, .study-table td {
        padding: 12px 15px;
        text-align: left;
        border-bottom: 1px solid #e9ecef;
    }
    
    .study-table th {
        background: #f8f9fa;
        font-weight: 600;
        color: #495057;
    }
    
    .study-table tr:hover {
        background: #f8f9fa;
    }
    
    .hours-badge {
        background: #667eea;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    /* Weekly Study Hours */
    .week-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 10px;
        margin-top: 15px;
    }
    
    .day-cell {
        background: #f8f9fa;
        padding: 15px 10px;
        border-radius: 10px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .day-cell:hover {
        background: #667eea;
        color: white;
    }
    
    .day-label {
        font-size: 12px;
        color: #6c757d;
        margin-bottom: 5px;
    }
    
    .hours {
        font-size: 16px;
        font-weight: 600;
        color: #333;
    }
    
    /* Calendar Styles */
    .calendar-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 15px;
    }
    
    .calendar-month {
        font-weight: 600;
        color: #333;
        font-size: 18px;
    }
    
    .calendar-nav {
        display: flex;
        gap: 10px;
    }
    
    .calendar-nav button {
        background: #f8f9fa;
        border: none;
        padding: 8px 12px;
        border-radius: 8px;
        cursor: pointer;
        transition: all 0.3s ease;
        font-weight: bold;
    }
    
    .calendar-nav button:hover {
        background: #667eea;
        color: white;
    }
    
    .calendar-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 8px;
        margin-bottom: 20px;
    }
    
    .calendar-day {
        padding: 15px 5px;
        text-align: center;
        border-radius: 8px;
        font-size: 14px;
        transition: all 0.3s ease;
        min-height: 60px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
    }
    
    .calendar-day.header {
        font-weight: 600;
        background: #f8f9fa;
        font-size: 12px;
        color: #6c757d;
        min-height: auto;
        padding: 10px 5px;
    }
    
    .calendar-day.today {
        background: #667eea;
        color: white;
        font-weight: bold;
    }
    
    .calendar-day.other-month {
        color: #ccc;
    }
    
    .calendar-day:not(.header):not(.other-month):hover {
        background: #e9ecef;
        cursor: pointer;
    }
    
    /* Timer Styles */
    .timer-container {
        text-align: center;
        padding: 40px 0;
    }
    
    .timer-display {
        font-size: 72px;
        font-weight: 700;
        color: #333;
        margin: 30px 0;
        font-family: 'Courier New', monospace;
    }
    
    .timer-motto {
        font-size: 18px;
        color: #6c757d;
        margin-bottom: 30px;
        font-style: italic;
    }
    
    .timer-controls {
        display: flex;
        gap: 15px;
        justify-content: center;
    }
    
    .timer-btn {
        padding: 15px 30px;
        border: none;
        border-radius: 25px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        font-size: 16px;
        min-width: 120px;
    }
    
    .timer-btn.start {
        background: #51cf66;
        color: white;
    }
    
    .timer-btn.pause {
        background: #ffd43b;
        color: white;
    }
    
    .timer-btn.reset {
        background: #ff6b6b;
        color: white;
    }
    
    .timer-btn:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(0,0,0,0.2);
    }
    
    /* Motivation Zone */
    .motivation-content {
        text-align: center;
    }
    
    .daily-quote {
        background: #f8f9fa;
        padding: 30px;
        border-radius: 15px;
        margin-bottom: 30px;
        border-left: 5px solid #667eea;
    }
    
    .quote-text {
        font-size: 20px;
        font-style: italic;
        color: #495057;
        line-height: 1.6;
        margin-bottom: 15px;
    }
    
    .streak-motivation {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 30px;
    }
    
    .streak-motivation-text {
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 10px;
    }
    
    .stats-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 20px;
        margin-top: 20px;
    }
    
    .stat-card {
        background: #f8f9fa;
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .stat-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    }
    
    .stat-value {
        font-size: 32px;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 10px;
    }
    
    .stat-label {
        font-size: 14px;
        color: #6c757d;
        font-weight: 600;
    }
    
    /* Responsive Design */
    @media (max-width: 1024px) {
        .dashboard-grid {
            grid-template-columns: 1fr;
        }
    }
    
    @media (max-width: 768px) {
        .main .block-container {
            padding: 15px;
        }
        
        .card {
            padding: 20px;
        }
        
        .timer-display {
            font-size: 48px;
        }
        
        .timer-controls {
            flex-direction: column;
            align-items: center;
        }
        
        .timer-btn {
            width: 100%;
            max-width: 200px;
        }
        
        .week-grid {
            grid-template-columns: repeat(4, 1fr);
        }
        
        .calendar-day {
            padding: 10px 3px;
            min-height: 50px;
            font-size: 12px;
        }
    }
    
    @media (max-width: 480px) {
        .main .block-container {
            padding: 10px;
        }
        
        .week-grid {
            grid-template-columns: repeat(2, 1fr);
        }
        
        .stats-grid {
            grid-template-columns: 1fr;
        }
        
        .timer-display {
            font-size: 36px;
        }
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'Dashboard'
if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False
if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds
if 'current_date' not in st.session_state:
    st.session_state.current_date = datetime.now()

def render_sidebar():
    """Render the sidebar with navigation and streak card"""
    with st.sidebar:
        # Logo section
        st.markdown("""
        <div style="display: flex; align-items: center; gap: 15px; margin-bottom: 40px; padding: 0 10px;">
            <div style="width: 40px; height: 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold; font-size: 18px;">TT</div>
            <h1 style="font-size: 24px; font-weight: 700; color: #333; margin: 0;">Task Tackler</h1>
        </div>
        """, unsafe_allow_html=True)
        
        # Streak card
        st.markdown("""
        <div style="background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%); color: white; padding: 20px; border-radius: 15px; text-align: center; margin-bottom: 30px;">
            <div style="font-size: 14px; opacity: 0.9; margin-bottom: 5px;">Current Streak</div>
            <div style="font-size: 32px; font-weight: 700; margin-bottom: 10px;">3 Days</div>
            <div style="font-size: 24px;">🔥</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Navigation
        st.markdown('<div style="font-size: 12px; color: #6c757d; text-transform: uppercase; font-weight: 600; margin-bottom: 15px; padding: 0 10px;">Main Menu</div>', unsafe_allow_html=True)
        
        pages = [
            ("📊", "Dashboard"),
            ("📅", "AI Smart Calendar"),
            ("⏱️", "Focus Timer"),
            ("💪", "Motivation Zone")
        ]
        
        for icon, page_name in pages:
            is_active = st.session_state.current_page == page_name
            active_style = "background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);" if is_active else ""
            hover_style = "background: #f8f9fa;" if not is_active else ""
            
            if st.button(f"{icon} {page_name}", key=f"nav_{page_name}", use_container_width=True):
                st.session_state.current_page = page_name
                st.rerun()
            
            # Apply custom styling to the button
            st.markdown(f"""
            <style>
            .stButton > button[kind="secondary"][data-testid="baseButton-secondary"]:nth-of-type({pages.index((icon, page_name)) + 1}) {{
                {active_style}
                border: none;
                border-radius: 12px;
                padding: 15px 20px;
                margin-bottom: 5px;
                font-weight: 600;
                font-size: 16px;
                text-align: left;
                transition: all 0.3s ease;
            }}
            .stButton > button[kind="secondary"][data-testid="baseButton-secondary"]:nth-of-type({pages.index((icon, page_name)) + 1}):hover {{
                {hover_style}
            }}
            </style>
            """, unsafe_allow_html=True)

def render_header():
    """Render the main header with page title and user profile"""
    st.markdown(f"""
    <div class="header-container">
        <h1 class="page-title">{st.session_state.current_page}</h1>
        <div class="user-profile">
            <div class="user-avatar">JS</div>
            <span class="user-name">Jastine Mae Siega</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_dashboard():
    """Render the dashboard page"""
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📅 Upcoming Deadlines</h2>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">System Fundamentals</div>
                    <div class="deadline-date">Due: Oct 5, 2025</div>
                </div>
                <span class="deadline-badge">Tomorrow</span>
            </div>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">Application Devt.</div>
                    <div class="deadline-date">Due: Oct 6, 2025</div>
                </div>
                <span class="deadline-badge">2 days</span>
            </div>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">Rizal</div>
                    <div class="deadline-date">Due: Oct 4, 2025</div>
                </div>
                <span class="deadline-badge">Today</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Study History
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📚 Study History</h2>
            <table class="study-table">
                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Subject</th>
                        <th>Hours</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Sept 29</td>
                        <td>System Fundamentals</td>
                        <td><span class="hours-badge">4h</span></td>
                    </tr>
                    <tr>
                        <td>Oct 2</td>
                        <td>Application Devt.</td>
                        <td><span class="hours-badge">7h</span></td>
                    </tr>
                    <tr>
                        <td>Oct 1</td>
                        <td>Rizal</td>
                        <td><span class="hours-badge">2h</span></td>
                    </tr>
                </tbody>
            </table>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Weekly Study Hours
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📊 Weekly Study Hours</h2>
            <div class="week-grid">
                <div class="day-cell">
                    <div class="day-label">Mon</div>
                    <div class="hours">4h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Tue</div>
                    <div class="hours">5h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Wed</div>
                    <div class="hours">6h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Thu</div>
                    <div class="hours">7h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Fri</div>
                    <div class="hours">8h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Sat</div>
                    <div class="hours">9h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Sun</div>
                    <div class="hours">10h</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # AI Smart Calendar (mini version)
        render_calendar_mini()

def render_calendar_mini():
    """Render a mini calendar for the dashboard"""
    current_date = st.session_state.current_date
    year = current_date.year
    month = current_date.month
    
    # Get calendar data
    cal_data = cal.monthcalendar(year, month)
    month_name = current_date.strftime('%B %Y')
    
    # Create calendar HTML
    calendar_html = f"""
    <div class="card">
        <h2 class="card-title">🤖 AI Smart Calendar</h2>
        <div class="calendar-header">
            <div class="calendar-month">{month_name}</div>
            <div class="calendar-nav">
                <button onclick="changeMonth(-1)">‹</button>
                <button onclick="changeMonth(1)">›</button>
            </div>
        </div>
        <div class="calendar-grid">
    """
    
    # Add day headers
    days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
    for day in days:
        calendar_html += f'<div class="calendar-day header">{day}</div>'
    
    # Add calendar days
    today = datetime.now()
    for week in cal_data:
        for day in week:
            if day == 0:
                calendar_html += '<div class="calendar-day other-month"></div>'
            else:
                is_today = (year == today.year and month == today.month and day == today.day)
                today_class = "today" if is_today else ""
                calendar_html += f'<div class="calendar-day {today_class}">{day}</div>'
    
    calendar_html += """
        </div>
    </div>
    """
    
    st.markdown(calendar_html, unsafe_allow_html=True)

def render_calendar_page():
    """Render the full calendar page"""
    col1, col2 = st.columns([2, 1])
    
    with col1:
        render_full_calendar()
    
    with col2:
        # Today's Schedule
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📋 Today's Schedule</h2>
            <div class="today-schedule">
                <div class="schedule-item">
                    <div class="schedule-time">10:00 AM</div>
                    <div class="schedule-task">System Fundamentals</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">01:00 PM</div>
                    <div class="schedule-task">Application Making</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">07:00 PM</div>
                    <div class="schedule-task">Rizal History</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">09:00 PM</div>
                    <div class="schedule-task">Review & Planning</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

def render_full_calendar():
    """Render the full calendar"""
    current_date = st.session_state.current_date
    year = current_date.year
    month = current_date.month
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("‹ Previous", use_container_width=True):
            st.session_state.current_date = current_date.replace(month=month-1) if month > 1 else current_date.replace(year=year-1, month=12)
            st.rerun()
    
    with col2:
        month_name = current_date.strftime('%B %Y')
        st.markdown(f'<div class="calendar-month" style="text-align: center; font-size: 18px; font-weight: 600; color: #333;">{month_name}</div>', unsafe_allow_html=True)
    
    with col3:
        if st.button("Next ›", use_container_width=True):
            st.session_state.current_date = current_date.replace(month=month+1) if month < 12 else current_date.replace(year=year+1, month=1)
            st.rerun()
    
    # Calendar grid
    cal_data = cal.monthcalendar(year, month)
    today = datetime.now()
    
    # Create calendar HTML
    calendar_html = """
    <div class="card">
        <h2 class="card-title">📅 AI Smart Calendar</h2>
        <div class="calendar-grid">
    """
    
    # Add day headers
    days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
    for day in days:
        calendar_html += f'<div class="calendar-day header">{day}</div>'
    
    # Add calendar days
    for week in cal_data:
        for day in week:
            if day == 0:
                calendar_html += '<div class="calendar-day other-month"></div>'
            else:
                is_today = (year == today.year and month == today.month and day == today.day)
                today_class = "today" if is_today else ""
                calendar_html += f'<div class="calendar-day {today_class}">{day}</div>'
    
    calendar_html += """
        </div>
    </div>
    """
    
    st.markdown(calendar_html, unsafe_allow_html=True)

def render_timer_page():
    """Render the focus timer page"""
    st.markdown("""
    <div class="card">
        <div class="timer-container">
            <h2 class="card-title">⏱️ Focus Timer</h2>
            <div class="timer-motto">Focus now, succeed later!</div>
    """, unsafe_allow_html=True)
    
    # Timer display
    minutes = st.session_state.timer_time // 60
    seconds = st.session_state.timer_time % 60
    timer_display = f"{minutes:02d}:{seconds:02d}"
    
    st.markdown(f'<div class="timer-display">{timer_display}</div>', unsafe_allow_html=True)
    
    # Timer controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Start", use_container_width=True, key="start_timer"):
            st.session_state.timer_running = True
            st.rerun()
    
    with col2:
        if st.button("Pause", use_container_width=True, key="pause_timer"):
            st.session_state.timer_running = False
            st.rerun()
    
    with col3:
        if st.button("Reset", use_container_width=True, key="reset_timer"):
            st.session_state.timer_running = False
            st.session_state.timer_time = 25 * 60
            st.rerun()
    
    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Timer logic
    if st.session_state.timer_running and st.session_state.timer_time > 0:
        time.sleep(1)
        st.session_state.timer_time -= 1
        st.rerun()
    elif st.session_state.timer_running and st.session_state.timer_time == 0:
        st.session_state.timer_running = False
        st.success("Focus session completed! 🎉")
        st.rerun()

def render_motivation_page():
    """Render the motivation zone page"""
    st.markdown("""
    <div class="card">
        <div class="motivation-content">
            <h2 class="card-title">💪 Motivation Zone</h2>
            
            <div class="daily-quote">
                <div class="quote-text">
                    "Believe in yourself! You are capable of amazing things when you put your mind to it. Every small step forward is progress worth celebrating."
                </div>
                <div style="font-weight: 600; color: #667eea;">Daily Quote of the Day</div>
            </div>

            <div class="streak-motivation">
                <div class="streak-motivation-text">Day 3 Streak - Keep going! 🔥</div>
                <div>You're building amazing habits!</div>
            </div>

            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-value">2</div>
                    <div class="stat-label">Tasks Completed</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">9</div>
                    <div class="stat-label">Total Study Time</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">87%</div>
                    <div class="stat-label">Focus Rate</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">12</div>
                    <div class="stat-label">Goals Achieved</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def main():
    """Main application function"""
    # Render sidebar
    render_sidebar()
    
    # Render header
    render_header()
    
    # Render current page content
    if st.session_state.current_page == 'Dashboard':
        render_dashboard()
    elif st.session_state.current_page == 'AI Smart Calendar':
        render_calendar_page()
    elif st.session_state.current_page == 'Focus Timer':
        render_timer_page()
    elif st.session_state.current_page == 'Motivation Zone':
        render_motivation_page()

if __name__ == "__main__":
    main()
