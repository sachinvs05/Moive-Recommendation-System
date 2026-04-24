# Movie Recommendation System

A web-based movie recommendation system with a sleek dark-themed interface that provides personalized movie suggestions based on user queries.

## 📋 Project Overview

This project implements a movie recommendation system with a modern, user-friendly web interface. Users can enter movie-related queries or preferences, and the system returns tailored movie recommendations with titles and descriptions.

## ✨ Features

- **Dark Mode Interface**: Eye-friendly dark theme with cyan accents
- **Real-time Recommendations**: Instant movie suggestions based on user input
- **Clean UI/UX**: Minimalist design with smooth interactions
- **RESTful API**: Backend API for movie recommendation logic
- **Responsive Design**: Works across different screen sizes

## 🎨 User Interface

The frontend features:
- Large text input area for detailed queries
- Stylish recommendation cards with movie titles and descriptions
- Loading states for better user experience
- Color-coded elements (cyan for headers, yellow for movie titles)
- Smooth hover effects on interactive elements

## 🏗️ Architecture

### Frontend (`index.html`)
- Pure HTML/CSS/JavaScript (no frameworks required)
- Vanilla JavaScript for API calls
- Responsive layout with custom styling

### Backend (`main.py`)
- API endpoint: `POST /recommend`
- Expected to run on `http://127.0.0.1:8000`
- Returns JSON with movie recommendations

## 🔌 API Specification

### Endpoint
```
POST http://127.0.0.1:8000/recommend
```

### Request Format
```json
{
  "query": "string - user's movie query or preferences"
}
```

### Response Format
```json
{
  "recommendations": [
    {
      "title": "Movie Title",
      "description": "Movie description or why it's recommended"
    }
  ]
}
```

## 🛠️ Technologies

### Frontend
- HTML5
- CSS3 (Custom styling)
- Vanilla JavaScript (Fetch API)

### Backend (To Be Implemented)
Recommended stack:
- **Python 3.x**
- **FastAPI** or **Flask** (for REST API)
- **uvicorn** (ASGI server)
- **Recommendation Algorithm** (Content-based, Collaborative filtering, or Hybrid)

### Potential Libraries
- `pandas` - Data manipulation
- `scikit-learn` - Machine learning algorithms
- `numpy` - Numerical computations
- `requests` - HTTP requests (if using external APIs)

## 📦 Installation

### Prerequisites
```bash
# Python 3.7+
python --version

# Install backend dependencies (example for FastAPI)
pip install fastapi uvicorn pandas scikit-learn numpy
```

### Setup Steps

1. **Clone the repository**
```bash
git clone <repository-url>
cd movie-recommendation-system
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Prepare movie dataset**
   - Download or prepare your movie dataset (CSV, JSON, or database)
   - Place it in the appropriate directory

4. **Implement the backend** (`main.py`)
   - Add recommendation logic
   - Set up API endpoints
   - Configure CORS for local development

## 🚀 Usage

### Running the Application

1. **Start the backend server**
```bash
python main.py
# or with uvicorn (if using FastAPI)
uvicorn main:app --reload --port 8000
```

2. **Open the frontend**
   - Simply open `index.html` in a web browser
   - Or serve it with a local server:
```bash
python -m http.server 3000
```

3. **Use the application**
   - Enter movie preferences (e.g., "action movies like The Matrix")
   - Click "Search" to get recommendations
   - View personalized movie suggestions

## 💡 Example Queries

Users can enter queries like:
- "Sci-fi movies with time travel"
- "Romantic comedies from the 90s"
- "Movies similar to Inception"
- "Feel-good family movies"
- "Thriller movies with plot twists"

## 🔧 Backend Implementation Guide

### Sample FastAPI Implementation
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    query: str

@app.post("/recommend")
async def get_recommendations(query: Query):
    # TODO: Implement recommendation logic
    recommendations = [
        {
            "title": "Sample Movie",
            "description": "This is a sample recommendation"
        }
    ]
    return {"recommendations": recommendations}
```

## 📊 Recommendation Algorithms

Potential approaches to implement:

### 1. Content-Based Filtering
- Analyzes movie features (genre, director, actors, plot)
- Recommends similar movies based on content attributes
- Uses TF-IDF or word embeddings

### 2. Collaborative Filtering
- User-based: Finds similar users and their preferences
- Item-based: Finds similar movies based on user ratings
- Requires user rating data

### 3. Hybrid Approach
- Combines content-based and collaborative filtering
- Leverages strengths of both methods
- Provides more robust recommendations

### 4. NLP-Based
- Uses natural language processing on plot summaries
- Semantic similarity matching
- Can understand complex user queries

## 📁 Project Structure

```
movie-recommendation-system/
├── index.html              # Frontend interface
├── main.py                 # Backend API server
├── requirements.txt        # Python dependencies
├── data/
│   └── movies.csv         # Movie dataset
├── models/
│   └── recommendation_model.pkl  # Trained model (if applicable)
└── README.md              # Project documentation
```

## 🎯 Future Enhancements

- [ ] User authentication and personalized profiles
- [ ] Movie poster images in recommendations
- [ ] Rating system for feedback
- [ ] Filter options (genre, year, rating)
- [ ] Watchlist functionality
- [ ] Integration with external APIs (TMDB, OMDB)
- [ ] Advanced search with multiple criteria
- [ ] Social features (share recommendations)
- [ ] Mobile app version

## 🗃️ Dataset Recommendations

Popular movie datasets:
- **MovieLens**: Community-maintained dataset with ratings
- **TMDB (The Movie Database)**: Comprehensive movie information
- **IMDB Datasets**: Official IMDB data subsets
- **Netflix Prize Dataset**: Historical but extensive
- **Kaggle Datasets**: Various movie-related datasets

## ⚙️ Configuration

### CORS Settings
If running frontend and backend on different ports, ensure CORS is properly configured in `main.py`.

### Port Configuration
- Backend: Default `8000` (configurable)
- Frontend: Can run on any port or directly from file system

## 🐛 Troubleshooting

### Common Issues

**CORS Error**
- Ensure CORS middleware is enabled in backend
- Check that origins are properly configured

**Connection Refused**
- Verify backend server is running
- Check port 8000 is not in use
- Confirm URL matches in HTML and backend

**No Recommendations**
- Verify dataset is loaded correctly
- Check recommendation algorithm logic
- Review API request/response format

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Movie database providers
- Open source community
- Contributors and testers

## 📧 Contact

For questions, suggestions, or issues, please open an issue on GitHub.

---

**Note**: The backend implementation in `main.py` needs to be completed with your chosen recommendation algorithm and movie dataset integration.
