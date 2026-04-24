# 🌱 Eco AI Analyzer

An AI-powered application that analyzes an image of a product or waste item, predicts its material (plastic, glass, metal, etc.), and estimates its carbon footprint.

## Features

* Image classification using ResNet (PyTorch)
* Material detection (plastic, glass, metal, etc.)
* CO2 estimation based on material and weight
* Environmental impact level (Low / Medium / High)
* Eco-friendly recommendations

## How to run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Example

Upload an image → enter weight → get:

* Material
* CO2 impact
* Recommendation

## Tech Stack

* Python
* PyTorch
* Streamlit
* Computer Vision (ResNet50)
