import streamlit as st
import base64

st.set_page_config(
    page_title="Mulyaksh",
    page_icon="✨",
    layout="centered"
)

# Read Logo
with open("logo.png", "rb") as img:
    logo = base64.b64encode(img.read()).decode()

st.markdown(f"""
<style>

html, body, [data-testid="stAppViewContainer"] {{
    margin:0;
    padding:0;
    height:100%;
    overflow:hidden;
    background:linear-gradient(135deg,#ffffff,#f7f8fb,#eef2f7);
}}

.main {{
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
}}

.container {{
    text-align:center;
}}

.logo {{
    width:380px;
    opacity:0;
    animation:
        fadeIn 2s ease forwards,
        float 5s ease-in-out infinite 2s;
    filter: drop-shadow(0 15px 25px rgba(0,0,0,0.12));
}}

.coming {{
    margin-top:25px;
    font-size:34px;
    font-weight:600;
    letter-spacing:6px;
    color:#c79a42;
    opacity:0;
    animation:
        fadeUp 2s ease forwards 1s,
        pulse 2.5s ease-in-out infinite 3s;
}

.line {{
    width:180px;
    height:2px;
    margin:22px auto;
    background:linear-gradient(to right,transparent,#c79a42,transparent);
    opacity:0;
    animation:fadeUp 2s ease forwards 0.8s;
}}

@keyframes fadeIn {{
    from {{
        opacity:0;
        transform:translateY(40px) scale(.92);
    }}
    to {{
        opacity:1;
        transform:translateY(0) scale(1);
    }}
}}

@keyframes fadeUp {{
    from {{
        opacity:0;
        transform:translateY(25px);
    }}
    to {{
        opacity:1;
        transform:translateY(0);
    }}
}}

@keyframes float {{
    0% {{
        transform:translateY(0px);
    }}
    50% {{
        transform:translateY(-12px);
    }}
    100% {{
        transform:translateY(0px);
    }}
}}

@keyframes pulse {{
    0% {{
        opacity:.5;
        letter-spacing:6px;
    }}
    50% {{
        opacity:1;
        letter-spacing:9px;
    }}
    100% {{
        opacity:.5;
        letter-spacing:6px;
    }}
}}

</style>

<div class="main">
    <div class="container">

        <img class="logo"
        src="data:image/png;base64,{logo}">

        <div class="line"></div>

        <div class="coming">
            COMING SOON
        </div>

    </div>
</div>

""", unsafe_allow_html=True)
