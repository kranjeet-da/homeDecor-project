# Decor Ideas Website

This project is a simple decor website that provides users with interior design ideas. It consists of a React.js frontend and a FastAPI backend.

## Project Structure

```
decor-ideas
├── frontend          # React.js frontend application
│   ├── public
│   │   └── index.html
│   ├── src
│   │   ├── index.jsx
│   │   ├── App.jsx
│   │   ├── components
│   │   │   ├── Header.jsx
│   │   │   ├── Footer.jsx
│   │   │   └── IdeaCard.jsx
│   │   ├── pages
│   │   │   ├── Home.jsx
│   │   │   └── IdeaDetail.jsx
│   │   ├── services
│   │   │   └── api.js
│   │   └── styles
│   │       └── app.css
│   ├── package.json
│   └── vite.config.js
├── backend           # FastAPI backend application
│   ├── app
│   │   ├── main.py
│   │   ├── api
│   │   │   └── v1
│   │   │       ├── routes.py
│   │   │       └── schemas.py
│   │   ├── core
│   │   │   └── config.py
│   │   ├── models
│   │   │   └── idea.py
│   │   └── db
│   │       └── session.py
│   ├── requirements.txt
│   └── Dockerfile
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Node.js and npm for the frontend
- Python and pip for the backend

### Frontend Setup

1. Navigate to the `frontend` directory:
   ```
   cd frontend
   ```

2. Install the dependencies:
   ```
   npm install
   ```

3. Start the development server:
   ```
   npm run dev
   ```

### Backend Setup

1. Navigate to the `backend` directory:
   ```
   cd backend
   ```

2. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the FastAPI application:
   ```
   uvicorn app.main:app --reload
   ```

### Usage

- Access the frontend at `http://localhost:3000` (or the port specified by Vite).
- The backend API can be accessed at `http://localhost:8000` (or the port specified by Uvicorn).

## Contributing

Feel free to submit issues or pull requests for improvements or bug fixes.

## License

This project is licensed under the MIT License.