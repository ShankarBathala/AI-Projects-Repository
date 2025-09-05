import streamlit as st
import datetime

# Page config
st.set_page_config(page_title="Simple Portfolio Website Builder", page_icon="🌐", layout="centered")

st.title("🌐 Simple Portfolio Website Builder")
st.write("Fill in your details below to generate a portfolio website instantly!")

# ---- Input Form ----
with st.form("portfolio_form"):
    name = st.text_input("Full Name")
    title = st.text_input("Professional Title", "e.g., Web Developer, Data Analyst")
    bio = st.text_area("Short Bio", "Write a short summary about yourself.")
    email = st.text_input("Email Address")
    linkedin = st.text_input("LinkedIn URL")
    github = st.text_input("GitHub URL")
    skills = st.text_area("Skills (comma separated)", "Python, Streamlit, SQL")
    projects = st.text_area("Projects (format: Project Name - Link)", 
                            "Portfolio Builder - https://example.com\nData Dashboard - https://example.com")
    submitted = st.form_submit_button("Generate Portfolio")

# ---- Generate Portfolio HTML ----
if submitted:
    portfolio_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{name}'s Portfolio</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 20px;
                background-color: #f5f5f5;
                color: #333;
            }}
            .container {{
                max-width: 700px;
                margin: auto;
                background: white;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
            }}
            h1, h2 {{
                text-align: center;
                color: #007acc;
            }}
            .section {{
                margin: 20px 0;
            }}
            a {{
                color: #007acc;
                text-decoration: none;
            }}
            .footer {{
                text-align: center;
                margin-top: 20px;
                font-size: 0.9em;
                color: gray;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>{name}</h1>
            <h2>{title}</h2>
            <p>{bio}</p>

            <div class="section">
                <h3>Skills</h3>
                <p>{skills}</p>
            </div>

            <div class="section">
                <h3>Projects</h3>
                <ul>
                    {''.join([f"<li><a href='{proj.split('-')[-1].strip()}'>{proj.split('-')[0].strip()}</a></li>" for proj in projects.splitlines() if '-' in proj])}
                </ul>
            </div>

            <div class="section">
                <h3>Contact</h3>
                <p>Email: <a href="mailto:{email}">{email}</a></p>
                <p>LinkedIn: <a href="{linkedin}">{linkedin}</a></p>
                <p>GitHub: <a href="{github}">{github}</a></p>
            </div>

            <div class="footer">
                <p>Generated on {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
        </div>
    </body>
    </html>
    """

    # Show portfolio preview
    st.success("Portfolio Generated Successfully!")
    st.components.v1.html(portfolio_html, height=600, scrolling=True)

    # Download button
    st.download_button("Download Portfolio HTML", portfolio_html, file_name="portfolio.html", mime="text/html")
