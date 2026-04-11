# 🎬 RASA Movie Chatbot with Dynamic Query Handling

## 📌 Overview

This project is an end-to-end **AI-powered Movie Chatbot** built using RASA that can understand natural language queries and return relevant movie information from a dataset. The chatbot supports dynamic queries such as filtering movies by rating, genre, and retrieving specific details.

---

## 🚀 Features

* Natural Language Understanding using RASA NLU
* Dynamic query handling (not hardcoded responses)
* Supports filters like:

  * IMDb rating (e.g., > 8)
  * Genre (e.g., Romance, Action)
  * Movie-specific queries
* Custom action server for real-time data processing
* Scalable design for any structured dataset

---

## 🛠️ Tech Stack

* **RASA** – NLU and dialogue management
* **Python** – Backend logic
* **Pandas** – Data processing
* **RASA SDK** – Custom actions
* **CSV Dataset** – Movie data

---

## 📂 Project Structure

```
├── data/
│   ├── nlu.yml
│   ├── stories.yml
│   └── rules.yml
├── domain.yml
├── config.yml
├── actions.py
├── merged_df.csv
└── README.md
```

---

## ⚙️ How It Works

### 1. Data Processing

* Dataset (`merged_df.csv`) contains:

  * Movie Name
  * Genre
  * IMDb Rating
  * Description
  * Duration
* Cleaned and processed using Pandas

### 2. NLU Pipeline

* Defined intents like:

  * `ask_movie_by_rating`
  * `ask_movie_by_genre`
  * `ask_movie_details`
* Extracted entities:

  * `rating`
  * `genre`
  * `movie_name`

### 3. Dialogue Management

* Used stories and rules to control conversation flow
* Handles multi-turn interactions and fallbacks

### 4. Custom Actions

* Implemented in `actions.py`
* Dynamically:

  * Filters dataset
  * Processes user queries
  * Returns relevant responses

---

## 💬 Example Queries

* “Show me movies with IMDb rating above 8”
* “Give me romance movies”
* “Tell me about Inception”
* “Movies under 2 hours duration”

---

## ⚡ Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-repo-link>
cd rasa-movie-chatbot
```

### 2. Install Dependencies

```bash
pip install rasa rasa-sdk pandas
```

### 3. Train the Model

```bash
rasa train
```

### 4. Run Action Server

```bash
rasa run actions
```

### 5. Run Chatbot

```bash
rasa shell
```

---

## 📊 Challenges Faced

* Handling inconsistent entity extraction
* Mapping user input to dataset schema
* Avoiding empty or incorrect responses

### ✅ Solutions

* Added entity validation and type conversion
* Implemented fallback logic
* Improved training data for better intent detection

---

## 📈 Future Improvements

* Integrate LLMs for better response generation
* Add voice-based interaction
* Deploy using cloud (AWS/Azure)
* Convert into a web application

---

## 🤝 Contribution

Feel free to fork the repo and contribute!

---

## 📬 Contact

**Krishnakanth**

* Email: [pkrishnakanth08@gmail.com](mailto:pkrishnakanth08@gmail.com)
* LinkedIn: *(Add your link)*
* GitHub: *(Add your link)*

---

⭐ If you like this project, give it a star!
