// import React, { useEffect, useState } from "react";
// import { useParams } from "react-router-dom";

// import { fetchIdeaByName } from "../services/api";
// import { getImageUrl } from "../components/IdeaCard";
// import Layout from "../components/SearchBar";

// const KitchenIdeaDetails = () => {

//     const { name } = useParams();

//     const [idea, setIdea] = useState(null);
//     const [loading, setLoading] = useState(true);
//     const [error, setError] = useState(null);
//     const [filteredIdeas, setFilteredIdeas] = useState([]);
//     const [searchText, setSearchText] = useState('');

//     useEffect(() => {

//         const getIdea = async () => {

//             try {

//                 setLoading(true);

//                 const data = await fetchIdeaByName(name);
//                 console.log("Fetched idea data:", data);

//                 setIdea(data);
//                 setFilteredIdeas(data); // Initialize filteredIdeas with fetched data

//             } catch (err) {

//                 setError(err.message || "Something went wrong");

//             } finally {

//                 setLoading(false);
//             }
//         };

//         if (name) {
//             getIdea();
//         }

//     }, [name]);

//     if (loading) {
//         return <div>Loading...</div>;
//     }

//     if (error) {
//         return <div>Error: {error}</div>;
//     }

//     if (!idea) {
//         return <div>No idea found</div>;
//     }

//     const imgSrc = getImageUrl(
//         idea.image_url || idea.imageUrl
//     );

//     return (
//         <div className="idea-detail">
//             {/* <Layout ideas={filteredIdeas} setFilteredIdeas={setFilteredIdeas} /> */}
//             {idea.map((item) => (
//                 <div key={item.id}>
//                     <h1>{item.title}</h1>
//                     <img src={imgSrc} alt={item.title} />
//                     <p>{item.description}</p>
//                 </div>
//             ))}
//             <Layout ideas={idea} setFilteredIdeas={setFilteredIdeas} />
//         </div>
//     );
// };

// export default KitchenIdeaDetails;




import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { fetchIdeaByName } from "../services/api";
import { getImageUrl } from "../components/IdeaCard";
import SearchBar from "../components/SearchBar";

const KitchenIdeaDetails = () => {
    const { name } = useParams();

    const [ideas, setIdeas] = useState([]);
    const [filteredIdeas, setFilteredIdeas] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const getIdea = async () => {
            try {
                setLoading(true);

                const data = await fetchIdeaByName(name);

                const ideaList = Array.isArray(data) ? data : [data];

                setIdeas(ideaList);
                setFilteredIdeas(ideaList);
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

    if (loading) return <div>Loading...</div>;
    if (error) return <div>Error: {error}</div>;

    return (
        <div className="idea-detail">

            <h1>{name
            ? `${name.charAt(0).toUpperCase() + name.slice(1)} Design Ideas`
            : "Interior Design Ideas"}</h1>

            <div className="search-container">
                <SearchBar
                    ideas={ideas}
                    setFilteredIdeas={setFilteredIdeas}
                />
            </div>
            <div className="idea-grid">
                {filteredIdeas.length > 0 ? (
                    filteredIdeas.map((item) => (
                        <div key={item.id}>
                            <h2>{item.title}</h2>

                            <img
                                src={getImageUrl(
                                    item.image_url || item.imageUrl
                                )}
                                alt={item.title}
                            />

                            <p>{item.description}</p>
                        </div>
                    ))
                ) : (
                    <div>No ideas found</div>
                )}
            </div>
        </div>
    );
};

export default KitchenIdeaDetails;