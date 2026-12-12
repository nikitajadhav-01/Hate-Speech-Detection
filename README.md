# Hate Speech Detection on Twitter Platform

An NLP-based Machine Learning and Deep Learning project that detects hate speech and non-hate speech in Twitter text using multiple classification algorithms, with a Convolutional Neural Network (CNN) as the finalized Deep Learning model.

## Project Overview

Social media platforms generate enormous amounts of user-generated content every day. Although these platforms encourage communication, they can also contain hate speech and offensive language that negatively impact individuals and communities.

This project aims to build an automated text classification system that identifies hate speech and distinguishes it from non-hate speech in Twitter posts.

The project explores multiple Machine Learning and Deep Learning techniques and uses a CNN model for the final classification system.

## Problem Statement

Manually monitoring large volumes of social media content is time-consuming and difficult to scale.

The objective is to develop an automated and efficient system that can classify Twitter text into two categories:

- **Hate Speech / Offensive Language (Class 0)**
- **Non-Hate Speech (Class 1)**

## Solution

The project follows an end-to-end Natural Language Processing (NLP) pipeline:

1. Dataset collection and labeling
2. Text preprocessing and cleaning
3. Tokenization and feature extraction
4. Machine Learning and Deep Learning model development
5. Model evaluation and comparison
6. Final CNN model selection
7. Interactive prediction using Streamlit

## Dataset

The project uses the Davidson Hate Speech and Offensive Language dataset, containing approximately 24,000 labeled tweets.

**Dataset Categories:**

| Category | Records |
|---|---:|
| Hate Speech / Offensive Language | 20,609 |
| Non-Hate Speech | 4,159 |
| **Total** | **24,768** |

**Original Dataset:** [Google Drive Dataset](https://drive.google.com/drive/folders/1sCNO7onQ-kzQJUYitV-PtZzQtGrnD7jh?usp=sharing)

## Data Preprocessing

Text preprocessing was performed to improve data quality and prepare tweets for model training.

The following techniques were applied:

- **Label Recategorization:** Hate speech and offensive language were mapped to Class 0, while non-hate speech was mapped to Class 1.
- **Missing Value Handling:** Missing text values were replaced with empty strings.
- **Duplicate Removal:** Duplicate records were removed.
- **Abbreviation Handling:** Common abbreviations and slang were expanded.
- **HTML Entity Decoding:** HTML entities were converted into readable text.
- **Contraction Expansion:** Shortened words were converted into their full forms.
- **Text Normalization:** Text was cleaned and normalized for consistent processing.

## Tokenization and Feature Extraction

### Word Tokenization

Tweets were divided into individual words to prepare text for further processing.

### TF-IDF Vectorization

Term Frequency–Inverse Document Frequency (TF-IDF) was used to convert text into numerical feature vectors.

TF-IDF helps identify words that are important within a document while reducing the importance of commonly occurring words across the dataset.

## Models Implemented

Multiple classification algorithms were explored.

### Machine Learning Models

1. Random Forest Classifier
2. Naive Bayes Classifier
3. Logistic Regression

### Deep Learning Models

1. Artificial Neural Network (ANN)
2. Convolutional Neural Network (CNN)

## Final Model: Convolutional Neural Network (CNN)

The CNN model was selected as the final Deep Learning approach for hate speech classification.

CNNs can learn useful patterns and local relationships in text representations, making them suitable for text classification tasks.

### Why CNN?

- Learns meaningful patterns from text data.
- Captures local relationships between words.
- Supports efficient text classification.
- Can be trained and adapted for different NLP tasks.

## Model Evaluation

The F1-score was used as an important evaluation metric because it balances Precision and Recall.

### CNN Classification Results

| Class | Category | F1-Score |
|---|---|---:|
| Class 0 | Hate Speech / Offensive Language | 0.96 |
| Class 1 | Non-Hate Speech | 0.80 |

These results indicate that the CNN model performs well in identifying hate speech while also classifying non-hate speech.

## Streamlit Application

An interactive Streamlit application was developed to allow users to enter text and receive a prediction.

**Application Features:**

- Enter a tweet or text message.
- Detect hate speech or non-hate speech.
- Display the predicted category.
- Show prediction confidence.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TensorFlow / Keras
- Natural Language Processing (NLP)
- TF-IDF
- Matplotlib
- Seaborn
- Streamlit
- Git and GitHub
- Git LFS

## Project Structure

```text
Hate-Speech-Detection/
│
├── Data Modeling/
├── Data_preprocessing/
├── Encoding/
│
├── app.py
├── Demo_Notebook.ipynb
├── Final_Notebook_using_ML_Model.ipynb
├── Final_Notebook_using_DL_Model.ipynb
│
├── cleaned_dataset_updated.csv
├── labeled_dataset.csv
│
├── hate_speech_cnn_model.keras
├── random_forest_model.pkl
├── tfidf_vectorizer.pkl
├── label_encoder.pkl
│
├── .gitattributes
├── .gitignore
├── LICENSE.md
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/nikitajadhav-01/Hate-Speech-Detection.git
```

### 2. Navigate to the Project Directory

```bash
cd Hate-Speech-Detection
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Future Improvements

- Expand the dataset with more diverse and recent social media content.
- Improve classification performance on different types of offensive language.
- Explore transformer-based NLP models such as BERT.
- Deploy the application as a publicly accessible web service.
- Improve real-time content moderation capabilities.

## Disclaimer

This project is developed for educational and research purposes. Automated hate speech detection may produce incorrect predictions and should not be used as the sole basis for content moderation decisions.

## Author

**Nikita Jadhav**

GitHub: [nikitajadhav-01](https://github.com/nikitajadhav-01)

---

**If you find this project useful, consider giving the repository a star!**


