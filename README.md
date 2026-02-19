# movie-recommender-with-5200-movies
A vector-based movie recommendation system built with Python, Flask, and scikit-learn. It uses TF-IDF vectorization and Cosine Similarity on a dataset of 5,200+ movies to suggest relevant films based on plot, genres, cast, and director.
## Features
- **Vector-Based Recommendations**: Semantic similarity matching using text features.
- **Large Dataset**: Includes 5,200+ movies (curated classics + synthetic data).
- **Modern UI**: Dark-mode interface with glassmorphism, animated backgrounds, and responsive design.
- **Fast Search**: Instant autocomplete with fuzzy matching.
- **Analysis View**: Visualizes vector similarity (0-100% match) for transparency.
## Tech Stack
- **Backend**: Python, Flask
- **ML Engine**: scikit-learn (TF-IDF, Cosine Similarity), pandas, numpy
- **Frontend**: HTML5, CSS3, Vanilla JS
## Installation
1. **Clone the repository** (or download the files):
   ```bash
   git clone https://github.com/yourusername/cinematch.git
   cd cinematch
   ```
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Generate Data**:
   ```bash
   python generate_data.py
   ```
   *(Creates `data/movies.csv` if not present)*
## Usage
1. **Start the server**:
   ```bash
   python app.py
   ```
2. **Open the app**:
   Navigate to [http://localhost:5000](http://localhost:5000) within your browser.
## Project Structure
- `app.py`: Main application server.
- `recommender.py`: Recommendation engine logic.
- `generate_data.py`: Script to generate the movie dataset.
- `templates/`: HTML templates.
- `static/`: CSS and JavaScript files.
- `data/`: CSV data storage.
## License
MIT License. Feel free to use and modify!
