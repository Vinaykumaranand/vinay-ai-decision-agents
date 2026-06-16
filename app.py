import streamlit as st
import os
import time
import pandas as pd
from dotenv import load_dotenv

# Import agent crews
from agents.revenue_agent import create_revenue_crew
from agents.investor_agent import create_investor_crew
from agents.telesales_agent import create_telesales_crew

load_dotenv()

st.set_page_config(page_title="Vinay AI Decision Agents", layout="wide", page_icon="🚀")

st.title("🚀 Vinay's AI Decision Intelligence Platform")
st.markdown("**GM – Corporate Planning & Business Analytics** | Building Agentic AI Solutions")

st.info("""
**🔑 Using Google Gemini 2.5 Flash (Free Tier)**  
Make sure you have added your `GEMINI_API_KEY` in the `.env` file.
""")

st.caption("Upload your business data → Get executive-ready insights powered by Agentic AI")

# ====================== FILE CLEANUP ======================
def cleanup_file(file_path):
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
    except Exception:
        pass

# ====================== PROGRESS + ETA FUNCTION ======================
def run_with_progress(crew_func, file_path, tab_name, base_estimate=50):
    progress_container = st.empty()
    status_text = st.empty()
    eta_text = st.empty()
    start_time = time.time()
    smoothed_eta = base_estimate

    try:
        with progress_container:
            progress_bar = st.progress(0, text=f"🚀 Starting {tab_name}...")

        status_text.info("🔄 Initializing agents and loading data...")
        for i in range(1, 31):
            elapsed = time.time() - start_time
            progress = i
            progress_bar.progress(progress, text=f"📥 Loading & parsing data... ({progress}%)")
            if elapsed > 1.5:
                smoothed_eta = 0.65 * smoothed_eta + 0.35 * (elapsed / (progress / 100))
            eta_text.info(f"⏳ ETA: {max(5, int(smoothed_eta - elapsed))}s")
            time.sleep(0.13)

        status_text.info("🤖 Multi-agent collaboration in progress...")
        crew = crew_func()
        crew_output = crew.kickoff(inputs={"file_path": file_path})

        if hasattr(crew_output, "raw"):
            result = crew_output.raw
        else:
            result = str(crew_output)

        for i in range(31, 101, 5):
            elapsed = time.time() - start_time
            progress_bar.progress(i, text=f"✍️ Generating Executive Report... ({i}%)")
            remaining = max(0, int(smoothed_eta - elapsed))
            eta_text.info(f"⏳ Almost done... {remaining}s")
            time.sleep(0.22)

        total_time = int(time.time() - start_time)
        st.success(f"✅ Completed successfully in {total_time} seconds!")
        return result

    except Exception as e:
        st.error(f"❌ Error during {tab_name}: {str(e)}")
        return f"**Error occurred:** {str(e)}"
    finally:
        progress_container.empty()
        status_text.empty()
        eta_text.empty()


# ====================== TABS ======================
tab1, tab2, tab3 = st.tabs(["📊 Revenue Analytics Agent", 
                           "📈 Investor Reporting Agent", 
                           "📞 Telesales Performance Agent"])

# TAB 1: REVENUE
with tab1:
    st.subheader("AI Revenue Analytics Agent")
    st.write("**LTV • CAC • Take-rate • Cohort • CEO Insights**")
    
    uploaded = st.file_uploader("Upload Revenue / Marketing / Sales Data", 
                              type=["xlsx", "csv"], key="rev")
    
    if st.button("🚀 Run Revenue Analysis", type="primary", use_container_width=True):
        if uploaded:
            temp_path = "temp_revenue_data.csv"
            try:
                # Let Pandas handle the file type and save it cleanly as a text CSV
                if uploaded.name.endswith('.xlsx'):
                    df = pd.read_excel(uploaded)
                else:
                    df = pd.read_csv(uploaded)
                # Save as CSV to ensure it's in a text format for the agent
                df.to_csv(temp_path, index=False)
                
                result = run_with_progress(create_revenue_crew, temp_path, "Revenue Analysis", 55)
                
                st.markdown("### Executive Report")
                st.markdown(result)
                
                st.download_button("📥 Download Revenue Report", 
                                 result, 
                                 file_name="Revenue_Analysis_Report.md",
                                 use_container_width=True)
            except Exception as e:
                st.error(f"❌ Unexpected error: {str(e)}")
            finally:
                cleanup_file(temp_path)
        else:
            st.warning("⚠️ Please upload a file first.")

# TAB 2: INVESTOR
with tab2:
    st.subheader("AI Investor Reporting Agent")
    st.write("**Variance Analysis • AOP vs Actuals • Investor Narratives**")
    
    uploaded = st.file_uploader("Upload P&L / KPI / AOP / Financial Data", 
                              type=["xlsx", "csv"], key="inv")
    
    if st.button("🚀 Generate Investor Report", type="primary", use_container_width=True):
        if uploaded:
            temp_path = "temp_investor_data.csv"
            try:
                # Let Pandas handle the file type and save it cleanly as a text CSV
                if uploaded.name.endswith('.xlsx'):
                    df = pd.read_excel(uploaded)
                else:
                    df = pd.read_csv(uploaded)
                # Save as CSV to ensure it's in a text format for the agent
                df.to_csv(temp_path, index=False)

                result = run_with_progress(create_investor_crew, temp_path, "Investor Reporting", 45)
                
                st.markdown("### Investor / Board Update")
                st.markdown(result)
                
                st.download_button("📥 Download Investor Report", 
                                 result, 
                                 file_name="Investor_Update_Report.md",
                                 use_container_width=True)
            except Exception as e:
                st.error(f"❌ Unexpected error: {str(e)}")
            finally:
                cleanup_file(temp_path)
        else:
            st.warning("⚠️ Please upload a file first.")

# TAB 3: TELESALES
with tab3:
    st.subheader("AI Telesales Performance Agent")
    st.write("**Scorecards • Funnel Analysis • Coaching Recommendations**")
    
    uploaded = st.file_uploader("Upload Telesales / Call Logs Data", 
                              type=["xlsx", "csv"], key="tel")
    
    if st.button("🚀 Analyze Telesales Performance", type="primary", use_container_width=True):
        if uploaded:
            temp_path = "temp_telesales_data.csv"
            try:
                # Let Pandas handle the file type and save it cleanly as a text CSV
                if uploaded.name.endswith('.xlsx'):
                    df = pd.read_excel(uploaded)
                else:
                    df = pd.read_csv(uploaded)
                # Save as CSV to ensure it's in a text format for the agent
                df.to_csv(temp_path, index=False)

                result = run_with_progress(create_telesales_crew, temp_path, "Telesales Analysis", 40)
                
                st.markdown("### Performance & Coaching Report")
                st.markdown(result)
                
                st.download_button("📥 Download Coaching Report", 
                                 result, 
                                 file_name="Telesales_Coaching_Report.md",
                                 use_container_width=True)
            except Exception as e:
                st.error(f"❌ Unexpected error: {str(e)}")
            finally:
                cleanup_file(temp_path)
        else:
            st.warning("⚠️ Please upload a file first.")

# ====================== SIDEBAR ======================
st.sidebar.success("✅ Gemini 2.5 Flash (Free Tier)")
st.sidebar.info("This Agentic AI platform showcases practical applications in Revenue Intelligence, Corporate Planning, and Sales Optimization.")
st.sidebar.caption("**Portfolio Project by Vinay Kumar Anand**")