# To run this code you need to install the following dependencies:
# pip install google-genai

import base64
import os
from google import genai
from google.genai import types


def generate():
    client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )

    files = [
        # Please ensure that the file is available in local system working direrctory or change the file path.
        client.files.upload(file="image_croissant.jpeg"),
    ]
    model = "gemini-1.5-flash"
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
        types.Content(
            role="model",
            parts=[
                types.Part.from_text(text="""Here is a description of the image and a possible recipe for croissants.

**Image Description:**

The image shows a close-up view of a pile of freshly baked croissants in a light beige fabric-lined basket. The croissants are golden brown, flaky, and appear warm and inviting.  They are stacked somewhat haphazardly, showing their layers and textures. The background is blurred but shows more pastries, suggesting a bakery setting. The overall impression is one of delicious, freshly baked bread.


**Recipe for Croissants (Approximate): This recipe is complex and requires time and skill.  It is an approximation, and achieving the perfect croissant requires practice.**

It's difficult to give exact quantities without knowing the specific size of the croissants in the image.  Croissant recipes generally yield many individual pieces.  This recipe is scaled down for a smaller batch.

| Item             | Quantity                  | Notes                                                                   |
|-----------------|---------------------------|------------------------------------------------------------------------|
| **Dough:**       |                           |                                                                        |
| Strong Bread Flour | 250g (approx. 2 cups)      | High protein content is crucial for gluten development.                   |
| Water            | 150ml (approx. 2/3 cup)    | Temperature is key; lukewarm is ideal.                               |
| Dry Yeast        | 7g (approx. 2 ¼ tsp)      | Or 21g fresh yeast (approx. ¾ oz)                                     |
| Sugar            | 20g (approx. 1 tbsp + 1 tsp) |                                                                        |
| Salt             | 5g (approx. 1 tsp)        |                                                                        |
| Butter (cold, cubed) | 125g (approx. 1 cup)      | Unsalted; must be very cold for lamination.                          |
| **Lamination Butter:**|                           |                                                                        |
| Unsalted Butter   | 100g (approx ¾ cup)       | Very cold and firm; should be almost frozen                             |


**Instructions (highly simplified):**

1. **Sponge:** Mix yeast, sugar, and a portion of the flour and water. Let rise for 30-60 minutes.
2. **Dough:** Add remaining ingredients to the sponge, knead until smooth and elastic (this will take time and potentially a stand mixer).
3. **Bulk Fermentation:** Let the dough rise in a warm place until doubled in size (about 1-2 hours).
4. **Lamination:** Roll out the dough into a rectangle, place the cold butter block in the center, fold it in like a letter, and roll it out again, then fold. Repeat several times. Chill between folds.
5. **Shaping:** Roll out the dough into a large rectangle and cut it into triangles. Roll each triangle into a croissant shape.
6. **Proofing:** Place croissants on a baking sheet and let proof (final rise) in a warm place until almost doubled (1-2 hours).
7. **Baking:** Bake in a preheated oven at 200°C (400°F) for 15-20 minutes, or until golden brown.


**Important Considerations:**

* This is a simplified version of a complex recipe. Many detailed tutorials are available online for the best results.
* The success of croissants depends heavily on the precise handling of the dough and butter.  Cold butter is vital.
* The exact fermentation times will depend on the temperature and the yeast used.


This recipe provides a starting point; thorough research and practice are recommended before attempting to bake croissants.
"""),
            ],
        ),
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""INSERT_INPUT_HERE"""),
            ],
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
        top_k=64,
        response_mime_type="text/plain",
    )

    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        print(chunk.text, end="")

if __name__ == "__main__":
    generate()
