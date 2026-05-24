import streamlit as st
from citation_checker import check_citations

st.set_page_config(
    page_title="FactGuard AI",
    page_icon="🛡️",
    layout="centered"
)

st.markdown("""
            # 🛡️ FactGuard AI
            ### Detect fake or hallucinated citations in AI-generated content
            
            Paste AI-generated text below and verify whether the cited sources actually exist.
            """)

user_text = st.text_area(
    "📄 Paste AI-generated text here",
    height=220,
    placeholder=(
        "Example:\n"
        "According to Smith et al., 2023, AI models hallucinate facts.\n"
        "More details can be found at https://example.com/fake-paper"
    )
)

st.markdown("<br>", unsafe_allow_html=True)

col1,col2,col3 = st.columns([1,2,1])
with col2:
    verify = st.button("🔍 Verify Citations", use_container_width=True)
    if verify:
        with st.spinner("Verifying citations..."):
            results = check_citations(user_text)
    
        
    if user_text.strip() == "":
            st.warning("Please paste some text before clicking the button.")
    else:
        results = check_citations(user_text)
        if results:
            valid = len([r for r in results if r["status"] == "Valid"])
            fake = len([r for r in results if r["status"] == "Fake"])
            suspicious = len([r for r in results if r["status"] == "Suspicious"])
            
            c1,c2,c3 = st.columns(3)
            c1.metric("Valid", valid)
            c2.metric("Fake", fake)
            c3.metric("Suspicious", suspicious)
            
            st.markdown("---")
        
        st.subheader("Citation Verification Results")
        
        if len(results) == 0:
            st.info("No citations found in the provided text.")
        
        else:
            for item in results:
                st.markdown(f"### Citation")
                st.code(item["citation"])
                
                if item["status"] == "Valid":
                    st.success(f"Valid - {item['reason']}")
                elif item["status"] == "Suspicious":
                    st.warning(f"Suspicious - {item['reason']}")
                else:
                    st.error(f"Fake - {item['reason']}")
                
                st.markdown("---")
                
            st.caption(
                "Disclaimer: This tool checks the existence and accessibility of citations. It does not guarantee factual correctness of the content."
            )