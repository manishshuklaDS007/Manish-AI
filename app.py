import streamlit as st
import requests

st.title("Manish AI Assistant 🤖")

prompt = st.text_input("Ask something:")

if prompt:
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "phi",
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        # Check HTTP status
        if response.status_code != 200:
            st.error(f"HTTP Error {response.status_code}: {response.text}")
        else:
            data = response.json()

            if "response" in data:
                st.write(data["response"])
            else:
                st.warning("⚠️ Unexpected API response:")
                st.json(data)

    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to Ollama. Make sure Ollama is running.")
    except Exception as e:
        st.error(f"Error: {e}")
