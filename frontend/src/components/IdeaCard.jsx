import React from 'react';

const FALLBACK_IMAGE = "https://dummyimage.com/400x250/cccccc/000000&text=No+Image";

export const getImageUrl = (url) => {
    if (!url || typeof url !== "string" || url.trim() === "") return FALLBACK_IMAGE;
    if (url.startsWith("https://images.unsplash.com/") && !url.includes("auto=format")) {
        return url + "?auto=format&fit=crop&w=400&q=80";
    }
    return url;
};

const IdeaCard = React.memo(({ idea }) => {
    // Debug: log the entire idea object to inspect its keys
    console.log("Idea object:", idea);

    // Defensive: try both image_url and imageUrl (in case of backend/DB naming mismatch)
    const imgSrc = getImageUrl(idea?.image_url || idea?.imageUrl);

    return (
        <div className="idea-card">
            <img
                src={imgSrc}
                alt={idea.title || "Idea"}
                style={{ width: "100%", height: 200, objectFit: "cover", borderRadius: 8 }}
                onError={e => { e.target.onerror = null; e.target.src = FALLBACK_IMAGE; }}
                loading="lazy"
            />
            <h3>{idea.title}</h3>
            <p>{idea.description}</p>
        </div>
    );
});

export default IdeaCard;