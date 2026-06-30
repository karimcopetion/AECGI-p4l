import streamlit as st
import requests
import time

# --- 1. DESIGN N'ISHUSHO YA WEBSITE (UI CONFIG) ---
st.set_page_config(
    page_title="AECGI Hollywood Studio", 
    page_icon="🎬", 
    layout="wide"
)

# Isura ya Kinyamwuga ya AECGI Studio
st.title("🎬 AECGI SUPER AI VIDEO ENGINE v30.0")
st.subheader("Hollywood-Grade Animation Studio (Direct Secure Node)")
st.write("Urubuga rwuzuye rwo Gukora Video na CGI Ukoresheje AI")

st.markdown("---")

# --- 2. SIDEBAR CONFIGURATIONS (ENTER KEY IN BROWSER) ---
st.sidebar.header("⚙️ AECGI Core Settings")
st.sidebar.write("Umutekano n'Imiyoborere ya System")

# Hano muser ahita yandikamo ya Key ye iyo urubuga rufungutse muli Browser
replicate_key = st.sidebar.text_input("Shyiramo Replicate API Key yawe:", type="password")

st.sidebar.markdown("---")
if replicate_key:
    st.sidebar.success("✅ Umuyoboro ufunguye! Engine yiteguye gukanya.")
else:
    st.sidebar.warning("⚠️ Banza ushyiremo API Key mu gasanduku ko haruguru ngo ufungure umuyoboro.")

# --- 3. THE MAIN VIDEO ENGINE ---
st.header("🎞️ Generator & Prompt Studio")
st.write("Andika Prompt (Ibisobanuro mu Cyongereza), uheze ukande buto ngo AI iguhe video.")

# Umwanya wo kwandika prompt
ai_editing_prompt = st.text_area(
    "Andika Prompt ya Video hano (Urugero rw'imodoka n'intwaro):",
    placeholder="A high-speed tactical Jeep Trackhawk racing through Kigali streets, cars with guns attached shooting, massive Hollywood explosions, cinematic lighting, 4k resolution, photorealistic CGI..."
)

st.markdown("###")

# --- 4. TANGIRA GUKORA VIDEO ---
if st.button("🚀 Tangira Gukora Video / Render CGI") and ai_editing_prompt:
    if not replicate_key:
        st.error("⚠️ Umwubatsi Mukuru, banza ushyiremo Replicate API Key yawe mu gasanduku kari mu ruhande (Sidebar)!")
    else:
        with st.spinner("AECGI AI Core iri gukorana na Server za Replicate... Tegereza gato..."):
            try:
                headers = {
                    "Authorization": f"Token {replicate_key}",
                    "Content-Type": "application/json"
                }
                
                # Modeli y'ubuntu idasaba credit cyangwa kwandika amakarita muli Replicate
                data = {
                    "version": "392f6699127431114346340426d7b21efc163a1211bc99734a1d831b26551b74", 
                    "input": {
                        "prompt": ai_editing_prompt,
                        "num_frames": 14,
                        "fps": 6
                    }
                }
                
                # Kohereza Itegeko kuri Replicate
                response = requests.post("https://api.replicate.com/v1/predictions", headers=headers, json=data)
                res_json = response.json()
                
                prediction_id = res_json.get("id")
                
                if prediction_id:
                    status = "starting"
                    ai_video_url = ""
                    
                    # Gukurikiranira hafi niba video yuzuye (Polling loop)
                    while status not in ["succeeded", "failed"]:
                        time.sleep(4)
                        check_res = requests.get(f"https://api.replicate.com/v1/predictions/{prediction_id}", headers=headers)
                        status = check_res.json().get("status")
                        
                        if status == "succeeded":
                            ai_video_url = check_res.json().get("output")
                            break
                        elif status == "failed":
                            break
                    
                    if ai_video_url:
                        st.success("✅ Video yawe ya CGI iruzuye neza kandi irarangiye!")
                        
                        # Kwerekana Video yuzuye kuri Website yawe bicyaka
                        if isinstance(ai_video_url, list):
                            st.video(ai_video_url[0])
                        else:
                            st.video(ai_video_url)
                            
                        st.balloons()
                    else:
                        st.error("⚠️ Server ya Replicate yanze gupfunda video muli uyu munota. Ongera ugerageze.")
                else:
                    st.error("⚠️ API Key washyize mu gasanduku ntabwo ari nziza, cyangwa ntiwayikopiye yose. Genzura kuri Replicate Dashboard.")
            except Exception as e:
                st.error(f"⚠️ Haza ikosa mu mivugururire ya System: {e}")
