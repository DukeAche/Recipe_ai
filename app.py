# To run this code you need to install the following dependencies:
# pip install google-genai streamlit

import base64
import os
import streamlit as st
from google import genai
from google.genai import types

def generate_recipe(image_file):
    # Get API key from Streamlit secrets
    api_key = st.secrets["GEMINI_API_KEY"]
    
    if not api_key:
        st.error("Please set up your Gemini API key in Streamlit secrets!")
        return "Error: API key not configured"
    
    try:
        client = genai.Client(api_key=api_key)
        
        # Upload the image file
        files = [
            client.files.upload(file=image_file),
        ]
        
        model = "gemini-2.0-flash"
        contents = [
            types.Content(
                role="user",
                parts=[
                    types.Part.from_uri(
                        file_uri=files[0].uri,
                        mime_type=files[0].mime_type,
                    ),
                    types.Part.from_text(text="""Given this image:

1. First, describe the image
2. Then, detail the recipe to bake this item in table format. Include item names and quantities for the recipe"""),
                ],
            ),
        ]
        
        generate_content_config = types.GenerateContentConfig(
            top_k=64,
            response_mime_type="text/plain",
        )

        # Generate content
        recipe_output = ""
        for chunk in client.models.generate_content_stream(
            model=model,
            contents=contents,
            config=generate_content_config,
        ):
            recipe_output += chunk.text

        return recipe_output
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        return f"Error: {str(e)}"

# Streamlit frontend
def main():
    st.title("Recipe AI from Image")
    st.write("Upload an image of food to get the recipe.")

    # File uploader for image
    image_file = st.file_uploader("Choose an image...", type=["jpeg", "jpg", "png"])

    if image_file is not None:
        # Display the uploaded image
        st.image(image_file, caption='Uploaded Image', use_container_width=True)

        # Button to generate recipe
        if st.button("Generate Recipe"):
            with st.spinner("Generating recipe..."):
                recipe = generate_recipe(image_file)
                if not recipe.startswith("Error:"):
                    st.success("Recipe generated!")
                st.text_area("Recipe Output", recipe, height=300)

if __name__ == "__main__":
    main()
