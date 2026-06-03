// Local dev instructions:
// 1) cd "/Users/ranjeetkumar/Documents/Projects - 2026/Decor/decor-ideas/frontend"
// 2) npm install
// 3) npm start    <-- for Create React App
//    OR npm run dev <-- for Vite
// 4) Open http://localhost:3000 (or the port shown by the dev server)

import React, { useEffect, useState } from 'react';
import IdeaCard from '../components/IdeaCard';
import { fetchIdeas } from '../services/api';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import KitchenIdeaDetails from './KitchenIdeaDetails';
import Layout from '../components/SearchBar';




const Home = () => {
    const [ideas, setIdeas] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [filteredIdeas, setFilteredIdeas] = useState([]);
    const [searchText, setSearchText] = useState('');

    const { isAuthenticated } = useAuth();

    const getIdeas = async () => {
        // Only set loading to true if not already loading
        setLoading((prev) => prev !== true ? true : prev);
        setError(null);
        try {
            const data = await fetchIdeas();
            // Defensive: ensure data is an array
            setIdeas(Array.isArray(data) ? data : []);
            setFilteredIdeas(Array.isArray(data) ? data : []);
        } catch (err) {
            const msg = err?.message || String(err);
            setError(msg.includes('Failed to fetch') ? 'Failed to fetch — is the backend running at http://localhost:8000 ?' : msg);
        } finally {
            setLoading(false);
        }
    };


    const IdeaCardFetchData = (props) => {
    const { objList } = props;
    return (
        <div className="idea-list">
            {Array.isArray(objList) && objList.length > 0 ? (
                objList.map((idea) => (
                    <Link
                        key={idea.id}
                        to={`/idea/${idea.id}`}
                        style={{ textDecoration: 'none', color: 'inherit' }}
                    >
                        <IdeaCard idea={idea} />
                    </Link>
                ))
            ) : (
                <div className='no-ideas'>No ideas found.</div>
            )}
        </div>
    );
    };

    useEffect(() => {
        getIdeas();
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, []);

    const handleRetry = () => {
        if (!loading) getIdeas();
    };

    if (loading) return <div>Loading...</div>;
    if (error) {
        return (
            <div>
                <h1>Interior Design Ideas</h1>
                <div style={{ color: 'crimson', marginBottom: 12 }}>Error: {error}</div>
                <div style={{ display: 'flex', gap: 8 }}>
                  <button onClick={handleRetry} disabled={loading}>Retry</button>
                </div>
                <div style={{ marginTop: 12, color: '#555' }}>
                  Tip: ensure your backend API is running and accessible at the configured API_URL (e.g. http://localhost:8000). Check CORS and network settings if needed.
                </div>
            </div>
        );
    }

    return (
        <div>
            <h1>Interior Design Ideas</h1>
            <Layout ideas={ideas} setFilteredIdeas={setFilteredIdeas} />
            {isAuthenticated && (
            <div className='add'>
                <Link to="/profile">
                    View Profile
                </Link>
                
            </div>
            )}
            <IdeaCardFetchData objList={filteredIdeas} />

           
        </div>
    );
};

export default Home;