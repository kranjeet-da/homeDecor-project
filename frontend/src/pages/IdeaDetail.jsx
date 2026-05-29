import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { fetchIdeaById } from '../services/api';
import { getImageUrl } from '../components/IdeaCard';

const IdeaDetail = () => {
    const { id } = useParams();
    const [idea, setIdea] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const imgSrc = getImageUrl(idea?.image_url || idea?.imageUrl);

    useEffect(() => {
        const getIdea = async () => {
            try {
                const data = await fetchIdeaById(id);
                setIdea(data);
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        };

        getIdea();
    }, [id]);

    if (loading) return <div>Loading...</div>;
    if (error) return <div>Error: {error}</div>;

    return (
        <div>
            <h1>{idea.title}</h1>
            <img src={imgSrc} alt={idea.title} />
            <p>{idea.description}</p>
        </div>
    );
};

export default IdeaDetail;