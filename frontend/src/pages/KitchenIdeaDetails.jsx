import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";

import { fetchIdeaByName } from "../services/api";
import { getImageUrl } from "../components/IdeaCard";

const KitchenIdeaDetails = () => {

    const { name } = useParams();

    const [idea, setIdea] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {

        const getIdea = async () => {

            try {

                setLoading(true);

                const data = await fetchIdeaByName(name);
                console.log("Fetched idea data:", data);

                setIdea(data);

            } catch (err) {

                setError(err.message || "Something went wrong");

            } finally {

                setLoading(false);
            }
        };

        if (name) {
            getIdea();
        }

    }, [name]);

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>Error: {error}</div>;
    }

    if (!idea) {
        return <div>No idea found</div>;
    }

    const imgSrc = getImageUrl(
        idea.image_url || idea.imageUrl
    );

    return (
        <div className="idea-detail">
            {idea.map((item) => (
                <div key={item.id}>
                    <h1>{item.title}</h1>
                    <img src={imgSrc} alt={item.title} />
                    <p>{item.description}</p>
                </div>
            ))}
        </div>
    );
};

export default KitchenIdeaDetails;